"""Turn a folder of videos into frame folders + train/val CSVs (local replacement for the official
Preprocess/video2frame.py + folder2csv.py, which assume the authors' storage layout).

Input layout (any nesting below real/ and fake/):
    videos/real/**/*.mp4
    videos/fake/**/*.mp4

Usage:
    python prepare_data.py --videos videos --frames frames --out data --val-ratio 0.1
"""
import argparse
import csv
import json
import os
import random
import subprocess
from concurrent.futures import ThreadPoolExecutor

from common import extraction_fps

EXTS = (".mp4", ".avi", ".mov", ".mkv", ".webm", ".gif")


def duration(path: str) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def extract(job):
    src, dst = job
    os.makedirs(dst, exist_ok=True)
    if not any(f.endswith(".jpg") for f in os.listdir(dst)):
        fps = extraction_fps(duration(src))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-r", str(fps), os.path.join(dst, "%d.jpg")], check=False)
    seq = sorted(int(f[:-4]) for f in os.listdir(dst) if f.endswith(".jpg"))
    return dst, seq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", required=True)
    ap.add_argument("--frames", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--val-ratio", type=float, default=0.1)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    jobs, labels = [], {}
    for label_name, label in (("real", 0), ("fake", 1)):
        root = os.path.join(a.videos, label_name)
        for d, _, files in os.walk(root):
            for f in files:
                if f.lower().endswith(EXTS):
                    src = os.path.join(d, f)
                    rel = os.path.splitext(os.path.relpath(src, a.videos))[0]
                    dst = os.path.join(a.frames, rel)
                    jobs.append((src, dst))
                    labels[dst] = label
    if not jobs:
        raise SystemExit(f"no videos found under {a.videos}/real or {a.videos}/fake")

    with ThreadPoolExecutor(a.workers) as pool:
        rows = [(dst, seq) for dst, seq in pool.map(extract, jobs) if seq]

    random.Random(a.seed).shuffle(rows)
    n_val = int(len(rows) * a.val_ratio)
    os.makedirs(a.out, exist_ok=True)
    for name, part in (("val.csv", rows[:n_val]), ("train.csv", rows[n_val:])):
        with open(os.path.join(a.out, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["content_path", "label", "frame_seq"])           # same column names as the official CSVs
            for dst, seq in part:
                w.writerow([os.path.relpath(dst, a.frames).replace(os.sep, "/"), labels[dst], json.dumps(seq)])
        print(f"{name}: {len(part)} videos")


if __name__ == "__main__":
    main()
