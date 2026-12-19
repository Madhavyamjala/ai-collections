"""Single-video and batch inference for TUE-Detector, using the official rollout engine
(tue_detector.training.grpo.InteractiveGenerator: vLLM generation + real tool execution).

    # one video
    python infer.py --tue-repo TUE --model runs/rl-merged --input clip.mp4
    # folder (recursive) or .txt list -> JSONL with answer + tool calls (resumable)
    python infer.py --tue-repo TUE --model runs/rl-merged --input videos/ --out preds.jsonl

--model can be the public SFT checkpoint (Louis-YW/TUE-Detector-SFT-ep4p5) or your RL output merged into it.
"""
import argparse
import json
import os
import re
import sys

EXTS = (".mp4", ".avi", ".mov", ".mkv", ".webm", ".gif")
ANSWER = re.compile(r"<answer>\s*(Real|Fake)\s*</answer>", re.I)


def collect(inp):
    if os.path.isfile(inp) and inp.endswith(".txt"):
        return [l.strip() for l in open(inp, encoding="utf-8") if l.strip()]
    if os.path.isfile(inp):
        return [inp]
    return sorted(os.path.join(d, f) for d, _, fs in os.walk(inp) for f in fs if f.lower().endswith(EXTS))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tue-repo", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--max-tool-calls", type=int, default=8)
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.tue_repo, "src"))

    from tue_detector.runtime import build_public_runtime_registry
    from tue_detector.training.grpo import GRPOConfig, InteractiveGenerator
    from prompting import build_prompt

    gen = InteractiveGenerator(a.model, build_public_runtime_registry(),
                               GRPOConfig(temperature=0.0, max_tool_calls=a.max_tool_calls))   # greedy decoding

    def run(video):
        r = gen.generate(build_prompt(video, a.tue_repo), count=1)[0]
        answers = ANSWER.findall(r.response)
        return {"video": video, "prediction": answers[-1].capitalize() if answers else None,
                "tool_calls": r.tool_calls, "response": r.response}

    paths = collect(a.input)
    if not a.out:
        for p in paths:
            row = run(p)
            print(f"{p}\t{row['prediction']}\ttools={row['tool_calls']}")
        return

    done = {json.loads(l)["video"] for l in open(a.out, encoding="utf-8")} if os.path.exists(a.out) else set()
    with open(a.out, "a", encoding="utf-8") as f:
        for i, p in enumerate(paths):
            if p in done:
                continue
            try:
                row = run(p)
            except Exception as e:
                row = {"video": p, "prediction": None, "error": f"{type(e).__name__}: {e}"}
            f.write(json.dumps(row) + "\n")
            f.flush()
            print(f"[{i + 1}/{len(paths)}] {p} -> {row.get('prediction')}", flush=True)


if __name__ == "__main__":
    main()
