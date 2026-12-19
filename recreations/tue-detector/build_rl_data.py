"""Build the RL prompt file the official scripts/train_rl.py expects: JSONL rows with `prompt` and `label`.

    python build_rl_data.py --tue-repo TUE --csv videos.csv --out rl_prompts.jsonl
CSV columns: video,label  (label: real/fake or 0/1)
"""
import argparse
import csv
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tue-repo", required=True)
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.tue_repo, "src"))
    from prompting import build_prompt

    n = 0
    with open(a.csv, encoding="utf-8") as f, open(a.out, "w", encoding="utf-8") as out:
        for r in csv.DictReader(f):
            label = {"0": "Real", "1": "Fake", "real": "Real", "fake": "Fake"}.get(str(r["label"]).strip().lower())
            if label is None:
                print(f"skip {r['video']}: unknown label {r['label']!r}")
                continue
            try:
                out.write(json.dumps({"prompt": build_prompt(r["video"], a.tue_repo), "label": label, "video": r["video"]}) + "\n")
                n += 1
            except Exception as e:
                print(f"skip {r['video']}: {e}")
    print(f"wrote {n} rows to {a.out}")


if __name__ == "__main__":
    main()
