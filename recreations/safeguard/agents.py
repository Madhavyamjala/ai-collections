"""SafeGuard recreation: Hierarchical Perceptual Solver + Self-Reflective Verifier (arXiv 2607.03069, Sec. 3).

Pipeline per video (8 uniformly sampled frames):
  1. Solver, hypothesis + routing  (Eq. 1-2): scene context C, forgery hypothesis H, grounding query q.
  2. Forensic trace extraction     (Eq. 3):   Grounding DINO boxes for q -> region crops -> 4 cue scores P(real).
  3. Solver, evidence reasoning    (Eq. 4):   verdict + confidence from C, H and the cue scores.
  4. Verifier                      (Eq. 5):   reliability score s + feedback on the whole trace.
  5. Closed-loop refinement        (Eq. 6):   if s < tau, update H with the feedback and repeat, at most K cycles.

Differences from the paper (it uses GPT-4o as solver, Gemini-2.5-Pro as verifier, Grounding DINO + SAM 2 masks):
  * any open VLM served by Transformers (default Qwen2.5-VL-7B-Instruct; the paper's open variant is Qwen3-VL-32B),
  * box crops instead of SAM 2 masks,
  * tau and K are configurable; the paper's exact values were not recoverable from the HTML version (defaults 0.5 / 2).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

import torch
from PIL import Image

from cues import CueScorers, Toolbox, sample_frames

HYPOTHESIS_PROMPT = """You are the perceptual solver of a forensic team that decides whether a video is real or AI-generated.
Look at the {n} frames (in temporal order). Focus on socially salient content (people, interactions, vehicles, crowds).
{feedback}Reply with JSON only:
{{"context": "<one-sentence description of the scene and its dynamics>",
  "hypothesis": "<the most plausible generation artifacts to check, e.g. identity swap, limb distortion, temporal tearing>",
  "grounding_query": "<2-4 short object nouns to inspect, separated by ' . ', e.g. 'person . hand . car'>"}}"""

REASONING_PROMPT = """You are the perceptual solver. Context: {context}
Forgery hypothesis: {hypothesis}
Forensic cue scores for the inspected regions (probability the region is REAL, 0-1; lower = more suspicious):
{cues}
Check whether the physical evidence is causally consistent with the hypothesis, then decide.
Reply with JSON only: {{"reasoning": "<evidence chain>", "verdict": "real" or "fake", "confidence": <0-1>}}"""

VERIFIER_PROMPT = """You are the self-reflective verifier. Audit the solver's trace below; the images are the region crops it inspected.
Check: (1) is the hypothesis plausible for the context, (2) do the crops isolate the right regions,
(3) are the four cue tools appropriate for these scene dynamics, (4) is the verdict logically consistent with the cues.
Trace:
{trace}
Reply with JSON only: {{"reliability": <0-1>, "feedback": "<specific failure modes, or 'none'>",
"final_verdict": "real" or "fake"}}"""


def parse_json(text: str) -> dict:
    """Return the first complete JSON object in a model reply; tolerant of code fences and surrounding text."""
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", text or ""):
        try:
            obj, _ = dec.raw_decode(text[m.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict):
            return obj
    return {}


def norm_verdict(v) -> str | None:
    v = str(v or "").strip().lower()
    return "fake" if v.startswith(("fake", "ai", "synth", "generated")) else "real" if v.startswith(("real", "authentic")) else None


class VLM:
    """Thin chat wrapper around any Transformers image-text-to-text model (Qwen2.5-VL, Qwen3-VL, ...)."""

    def __init__(self, model_id: str = "Qwen/Qwen2.5-VL-7B-Instruct", max_new_tokens: int = 512):
        from transformers import AutoModelForImageTextToText, AutoProcessor
        self.processor = AutoProcessor.from_pretrained(model_id)
        self.model = AutoModelForImageTextToText.from_pretrained(model_id, torch_dtype=torch.bfloat16, device_map="auto").eval()
        self.max_new_tokens = max_new_tokens

    @torch.no_grad()
    def __call__(self, images: list[Image.Image], text: str) -> str:
        content = [{"type": "image", "image": im} for im in images] + [{"type": "text", "text": text}]
        inputs = self.processor.apply_chat_template([{"role": "user", "content": content}], add_generation_prompt=True,
                                                    tokenize=True, return_dict=True, return_tensors="pt").to(self.model.device)
        out = self.model.generate(**inputs, max_new_tokens=self.max_new_tokens, do_sample=False)
        return self.processor.batch_decode(out[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)[0]


class Grounder:
    """Grounding DINO (paper: grounding-dino-base) via Transformers zero-shot object detection."""

    def __init__(self, model_id: str = "IDEA-Research/grounding-dino-base", box_threshold=0.35, text_threshold=0.25):
        from transformers import AutoModelForZeroShotObjectDetection, AutoProcessor
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.processor = AutoProcessor.from_pretrained(model_id)
        self.model = AutoModelForZeroShotObjectDetection.from_pretrained(model_id).eval().to(self.device)
        self.bt, self.tt = box_threshold, text_threshold

    @torch.no_grad()
    def crops(self, frames: list[Image.Image], query: str, pad: float = 0.1) -> list[Image.Image]:
        """One crop per frame around the union of detected boxes; the whole frame when nothing is found."""
        q = query.lower().strip().rstrip(".") + "."
        out = []
        for f in frames:
            inputs = self.processor(images=f, text=q, return_tensors="pt").to(self.device)
            res = self.model(**inputs)
            kw = dict(text_threshold=self.tt, target_sizes=[f.size[::-1]])
            try:
                det = self.processor.post_process_grounded_object_detection(res, inputs.input_ids, threshold=self.bt, **kw)[0]
            except TypeError:                                  # older transformers name the argument box_threshold
                det = self.processor.post_process_grounded_object_detection(res, inputs.input_ids, box_threshold=self.bt, **kw)[0]
            boxes = det["boxes"].cpu()
            if len(boxes) == 0:
                out.append(f)
                continue
            x0, y0 = boxes[:, 0].min().item(), boxes[:, 1].min().item()
            x1, y1 = boxes[:, 2].max().item(), boxes[:, 3].max().item()
            w, h = x1 - x0, y1 - y0
            box = (max(0, x0 - pad * w), max(0, y0 - pad * h), min(f.width, x1 + pad * w), min(f.height, y1 + pad * h))
            out.append(f.crop(tuple(int(v) for v in box)) if box[2] - box[0] > 16 and box[3] - box[1] > 16 else f)
        return out


@dataclass
class Result:
    video: str
    verdict: str | None
    confidence: float | None
    reliability: float | None
    cycles: int
    trace: list = field(default_factory=list)


class SafeGuard:
    def __init__(self, cue_heads: str, solver: str = "Qwen/Qwen2.5-VL-7B-Instruct", verifier: str | None = None,
                 tau: float = 0.5, max_cycles: int = 2):
        self.solver = VLM(solver)
        self.verifier = self.solver if verifier in (None, solver) else VLM(verifier)
        self.grounder = Grounder()
        self.tools = Toolbox()
        self.scorers = CueScorers.load(cue_heads)
        self.tau, self.max_cycles = tau, max_cycles

    def run(self, video: str) -> Result:
        frames = sample_frames(video)
        if len(frames) < 2:
            raise ValueError("could not decode at least 2 frames")
        trace, feedback = [], ""
        for cycle in range(1, self.max_cycles + 1):
            hyp = parse_json(self.solver(frames, HYPOTHESIS_PROMPT.format(
                n=len(frames), feedback=f"Previous verifier feedback to address: {feedback}\n" if feedback else "")))
            context = hyp.get("context", "")
            hypothesis = hyp.get("hypothesis", "")
            query = hyp.get("grounding_query") or "person . object"

            crops = self.grounder.crops(frames, query)
            cue_scores = self.scorers.score(self.tools.features(crops))

            dec = parse_json(self.solver(frames, REASONING_PROMPT.format(
                context=context, hypothesis=hypothesis, cues=json.dumps(cue_scores, indent=1))))
            step = {"cycle": cycle, "context": context, "hypothesis": hypothesis, "grounding_query": query,
                    "cue_scores_p_real": cue_scores, "solver": dec}

            ver = parse_json(self.verifier(crops[:: max(1, len(crops) // 4)], VERIFIER_PROMPT.format(trace=json.dumps(step, indent=1))))
            step["verifier"] = ver
            trace.append(step)

            reliability = float(ver.get("reliability", 0.0) or 0.0)
            verdict = norm_verdict(ver.get("final_verdict")) or norm_verdict(dec.get("verdict"))
            if reliability >= self.tau or cycle == self.max_cycles:
                conf = dec.get("confidence")
                return Result(video, verdict, float(conf) if isinstance(conf, (int, float)) else None, reliability, cycle, trace)
            feedback = ver.get("feedback", "")
        raise AssertionError("unreachable")
