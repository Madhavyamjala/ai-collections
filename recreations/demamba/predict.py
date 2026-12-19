"""Single-video and batch inference for a DeMamba checkpoint.

    # one video
    python predict.py --demamba-repo DeMamba --checkpoint runs/demamba/best_acc.pth --input clip.mp4
    # a folder (recursive) or a .txt list of paths -> CSV
    python predict.py --demamba-repo DeMamba --checkpoint runs/demamba/best_acc.pth --input videos/ --out preds.csv
"""
import argparse
import csv
import os

import torch

from common import frames_to_tensor, load_model, load_state, pick_window, read_video_frames

EXTS = (".mp4", ".avi", ".mov", ".mkv", ".webm", ".gif")


def collect(inp):
    if os.path.isfile(inp) and inp.endswith(".txt"):
        return [l.strip() for l in open(inp, encoding="utf-8") if l.strip()]
    if os.path.isfile(inp):
        return [inp]
    return sorted(os.path.join(d, f) for d, _, fs in os.walk(inp) for f in fs if f.lower().endswith(EXTS))


def clip_tensor(path):
    frames = read_video_frames(path)
    if not frames:
        raise ValueError("could not decode any frame")
    return frames_to_tensor([frames[i] for i in pick_window(len(frames), train=False)], train=False, crop_pct=0.1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demamba-repo", required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--xclip", default="microsoft/xclip-base-patch16")
    ap.add_argument("--out", default=None, help="CSV path (batch mode)")
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--threshold", type=float, default=0.5)
    a = ap.parse_args()

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = load_state(load_model(a.demamba_repo, a.xclip), a.checkpoint).to(device).eval()
    paths = collect(a.input)

    rows, batch, names = [], [], []

    def flush():
        with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16, enabled=device == "cuda"):
            p = model(torch.stack(batch).to(device)).float().sigmoid()[:, 0].cpu().tolist()
        rows.extend((n, round(v, 6), "fake" if v > a.threshold else "real") for n, v in zip(names, p))
        batch.clear(); names.clear()

    for path in paths:
        try:
            batch.append(clip_tensor(path)); names.append(path)
        except Exception as e:                                 # keep going on unreadable files
            rows.append((path, "", f"error: {e}"))
        if len(batch) == a.batch_size:
            flush()
    if batch:
        flush()

    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["video", "p_fake", "prediction"])
            w.writerows(rows)
        print(f"wrote {len(rows)} rows to {a.out}")
    else:
        for r in rows:
            print(f"{r[0]}\tp_fake={r[1]}\t{r[2]}")


if __name__ == "__main__":
    main()
