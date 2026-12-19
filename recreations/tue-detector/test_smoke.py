"""Offline check: video -> measurements -> official TUE analyzers -> prompt (no GPU, no model).

    python test_smoke.py --tue-repo TUE
"""
import argparse
import os
import sys
import tempfile

import cv2
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tue-repo", default="TUE")
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.tue_repo, "src"))
    from prompting import build_prompt, measurements, read_frames

    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "v.mp4")
        w = cv2.VideoWriter(p, cv2.VideoWriter_fourcc(*"mp4v"), 12, (128, 96))
        for i in range(30):
            f = np.full((96, 128, 3), 30, np.uint8)
            cv2.circle(f, (10 + 3 * i, 48), 10, (200, 40, 160), -1)
            w.write(f)
        w.release()
        m = measurements(read_frames(p))
        assert len(m["brightness"]) == 16 and m["peak_chroma"] > 0
        prompt = build_prompt(p, a.tue_repo)
        for name in ("halo_peak_analyzer", "subtle_jump_analyzer", "<answer>Real</answer>"):
            assert name in prompt, name
        print(f"prompt ok ({len(prompt)} chars)")


if __name__ == "__main__":
    main()
