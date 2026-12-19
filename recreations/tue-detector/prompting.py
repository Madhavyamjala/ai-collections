"""Turn a video into the text prompt TUE-Detector expects.

The public TUE release (github.com/Louis-YW/TUE) ships the tools, the three-round protocol and the GRPO
trainer, but no video decoder: its analyzers take caller-supplied measurements. This module is the
recreated missing piece. It decodes frames, computes the measurement inputs the official initial
analyzers accept (brightness, sharpness, saturation, red/green deltas, chroma peaks), runs those
official analyzers, and writes the results into the official tool card prompt.
"""
from __future__ import annotations

import json
import os

import cv2
import numpy as np

N_FRAMES = 16


def read_frames(path: str, n: int = N_FRAMES) -> list[np.ndarray]:
    cap = cv2.VideoCapture(path)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    want = set(np.linspace(0, max(total - 1, 0), n).round().astype(int).tolist()) if total else None
    frames, i = [], 0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        if want is None or i in want:
            frames.append(bgr)
        i += 1
    cap.release()
    return frames


def measurements(frames: list[np.ndarray]) -> dict:
    """Per-frame signals in the argument names used by tue_detector.initial_forensics.analyzers."""
    gray = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    hsv = [cv2.cvtColor(f, cv2.COLOR_BGR2HSV) for f in frames]
    lab = [cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32) for f in frames]
    chroma = [np.hypot(l[..., 1] - 128, l[..., 2] - 128) for l in lab]
    hue = [h[..., 0].astype(np.float32) * 2 for h in hsv]                     # OpenCV hue is 0-179
    vivid = [(h[..., 1] > 120) & (h[..., 2] > 120) for h in hsv]
    purple = [float(((hh >= 260) & (hh <= 320) & v).mean()) for hh, v in zip(hue, vivid)]
    red = [float((((hh <= 20) | (hh >= 340)) & v).mean()) for hh, v in zip(hue, vivid)]
    rg = [float(f[..., 2].mean() - f[..., 1].mean()) for f in frames]
    return {
        "brightness": [float(g.mean()) for g in gray],
        "sharpness": [float(cv2.Laplacian(g, cv2.CV_64F).var()) for g in gray],
        "saturation": [float(h[..., 1].mean()) for h in hsv],
        "red_green_deltas": list(np.diff(rg).astype(float)) if len(rg) > 1 else [0.0],
        "peak_chroma": float(max(np.percentile(c, 99) for c in chroma)),
        "purple_area": float(np.max(purple)),
        "red_area": float(np.max(red)),
        "hue_areas": {"purple": float(np.mean(purple)), "red": float(np.mean(red))},
    }


def initial_table(m: dict) -> dict:
    """Run the official measurement analyzers on the signals (track-based ones need a tracker backend and are skipped)."""
    from tue_detector.initial_forensics import build_initial_forensic_registry

    reg = build_initial_forensic_registry()
    table = {}
    for name in ("halo_peak_analyzer", "halo_spectrum_analyzer", "color_cast_analyzer",
                 "first_frame_jump_analyzer", "subtle_jump_analyzer"):
        r = reg.get(name)(**m)
        table[name] = getattr(r, "raw_output", r)
    return table


def tool_card(tue_repo: str) -> str:
    with open(os.path.join(tue_repo, "prompts", "tool_card.txt"), encoding="utf-8") as f:
        return f.read().strip()


def build_prompt(video: str, tue_repo: str) -> str:
    frames = read_frames(video)
    if len(frames) < 3:
        raise ValueError("need at least 3 decodable frames")
    table = initial_table(measurements(frames))
    h, w = frames[0].shape[:2]
    return (f"{tool_card(tue_repo)}\n\n"
            f"Video: {len(frames)} sampled frames, {w}x{h}.\n"
            f"Initial forensic table (measurements computed by the caller):\n{json.dumps(table, indent=1, default=str)}\n\n"
            "Start by calling toolbox_guide with your main suspicion as the claim, review the evidence, "
            "and finish with exactly one <answer>Real</answer> or <answer>Fake</answer>.\n")
