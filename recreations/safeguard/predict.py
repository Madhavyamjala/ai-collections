"""Single-video and batch inference for the SafeGuard recreation.

    # one video
    python predict.py --cue-heads weights/cue_heads.joblib --input clip.mp4
    # folder (recursive) or .txt list of paths -> JSONL with the full evidence trace per video (resumable)
    python predict.py --cue-heads weights/cue_heads.joblib --input videos/ --out preds.jsonl
"""
import argparse
import json
import os
from dataclasses import asdict

from agents import SafeGuard

EXTS = (".mp4", ".avi", ".mov", ".mkv", ".webm", ".gif")


def collect(inp):
    if os.path.isfile(inp) and inp.endswith(".txt"):
        return [l.strip() for l in open(inp, encoding="utf-8") if l.strip()]
    if os.path.isfile(inp):
        return [inp]
    return sorted(os.path.join(d, f) for d, _, fs in os.walk(inp) for f in fs if f.lower().endswith(EXTS))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--cue-heads", required=True)
    ap.add_argument("--solver", default="Qwen/Qwen2.5-VL-7B-Instruct")
    ap.add_argument("--verifier", default=None, help="defaults to the solver model")
    ap.add_argument("--tau", type=float, default=0.5, help="verifier reliability threshold")
    ap.add_argument("--max-cycles", type=int, default=2, help="refinement cycle bound")
    ap.add_argument("--out", default=None, help="JSONL path (batch mode)")
    a = ap.parse_args()

    sg = SafeGuard(a.cue_heads, a.solver, a.verifier, a.tau, a.max_cycles)
    paths = collect(a.input)

    if not a.out:
        for p in paths:
            r = sg.run(p)
            print(json.dumps(asdict(r), indent=1))
        return

    done = set()
    if os.path.exists(a.out):                                 # resume an interrupted batch
        done = {json.loads(l)["video"] for l in open(a.out, encoding="utf-8") if l.strip()}
    with open(a.out, "a", encoding="utf-8") as f:
        for i, p in enumerate(paths):
            if p in done:
                continue
            try:
                row = asdict(sg.run(p))
            except Exception as e:
                row = {"video": p, "verdict": None, "error": f"{type(e).__name__}: {e}"}
            f.write(json.dumps(row) + "\n")
            f.flush()
            print(f"[{i + 1}/{len(paths)}] {p} -> {row.get('verdict')}", flush=True)


if __name__ == "__main__":
    main()
