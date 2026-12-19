"""Offline checks for the DeMamba recreation (no GPU, no downloads unless --full).

    python test_smoke.py                              # frame rule, clip tensor, augmentation shapes
    python test_smoke.py --full --demamba-repo DeMamba   # + build the official model (downloads X-CLIP) and run a forward/backward pass
"""
import argparse
import os
import tempfile

import cv2
import numpy as np
import torch

from common import extraction_fps, frames_to_tensor, load_model, pick_window, read_video_frames


def make_video(path, n=40, fps=10):
    w = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), fps, (96, 64))
    for i in range(n):
        f = np.zeros((64, 96, 3), np.uint8)
        cv2.circle(f, (10 + 2 * i, 32), 8, (0, 255, 0), -1)
        w.write(f)
    w.release()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--demamba-repo", default="DeMamba")
    ap.add_argument("--xclip", default="microsoft/xclip-base-patch16")
    a = ap.parse_args()

    assert extraction_fps(10) == 2 and extraction_fps(2) == 4 and extraction_fps(0.5) == 16
    assert pick_window(20, train=False) == list(range(6, 14)) and pick_window(3, train=True) == [0, 1, 2]

    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "v.mp4")
        make_video(p)                                    # 4 s at 10 fps -> 2 fps -> 8 frames
        frames = read_video_frames(p)
        assert len(frames) == 8, len(frames)
        for train in (True, False):
            x = frames_to_tensor(frames, train, 0.1)
            assert x.shape == (8, 3, 224, 224) and torch.isfinite(x).all()
        x = frames_to_tensor(frames[:3], False, 0.0)     # short clip -> zero padding
        assert x.shape == (8, 3, 224, 224) and x[3:].abs().sum() == 0
        print("data checks passed")

        if a.full:
            model = load_model(a.demamba_repo, a.xclip)
            batch = torch.stack([frames_to_tensor(frames, True, 0.0)] * 2)
            out = model(batch)
            assert out.shape == (2, 1), out.shape
            torch.nn.functional.binary_cross_entropy_with_logits(out, torch.tensor([[0.0], [1.0]])).backward()
            print("model forward/backward passed, logits", out.detach().flatten().tolist())


if __name__ == "__main__":
    main()
