"""Training pipeline for the SafeGuard recreation: fit the four forensic cue scorers.

The paper trains its tools on the GenVideo training split; any real/fake video set works here.

Input: CSV with columns `video,label` (label 0 = real, 1 = fake), e.g. built from GenVideo-100K.
Steps: (1) extract features for every video once (cached to --cache), (2) fit one scaled
logistic-regression head per cue, (3) report held-out AUC/accuracy per cue, (4) save heads.

    python train_cues.py --csv train.csv --val-csv val.csv --out weights/cue_heads.joblib
"""
import argparse
import csv
import hashlib
import os

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from cues import CUES, Toolbox, sample_frames


def load(csv_path):
    with open(csv_path, encoding="utf-8") as f:
        return [(r["video"], int(r["label"])) for r in csv.DictReader(f)]


def extract(rows, tools, cache):
    os.makedirs(cache, exist_ok=True)
    X = {c: [] for c in CUES}
    y, kept = [], 0
    for i, (video, label) in enumerate(rows):
        key = os.path.join(cache, hashlib.sha1(os.path.abspath(video).encode()).hexdigest()[:16] + ".npz")  # stable across runs
        try:
            if os.path.exists(key):
                feats = dict(np.load(key))
            else:
                feats = tools.features(sample_frames(video))
                np.savez(key, **feats)
        except Exception as e:                       # unreadable / too short videos are skipped, not fatal
            print(f"skip {video}: {e}")
            continue
        for c in CUES:
            X[c].append(feats[c])
        y.append(label)
        kept += 1
        if i % 100 == 0:
            print(f"features {i}/{len(rows)}", flush=True)
    print(f"kept {kept}/{len(rows)} videos")
    return {c: np.stack(v) for c, v in X.items()}, np.array(y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--val-csv")
    ap.add_argument("--out", default="weights/cue_heads.joblib")
    ap.add_argument("--cache", default="cache/features")
    ap.add_argument("--C", type=float, default=1.0)
    a = ap.parse_args()

    tools = Toolbox()
    X, y = extract(load(a.csv), tools, a.cache)
    if len(set(y)) < 2:
        raise SystemExit("training data needs both real (0) and fake (1) videos")
    heads = {c: make_pipeline(StandardScaler(), LogisticRegression(C=a.C, max_iter=5000, class_weight="balanced")).fit(X[c], y)
             for c in CUES}

    if a.val_csv:
        Xv, yv = extract(load(a.val_csv), tools, a.cache)
        for c in CUES:
            p = heads[c].predict_proba(Xv[c])[:, 1]
            auc = roc_auc_score(yv, p) if len(set(yv)) == 2 else float("nan")
            print(f"{c:10s} val AUC {auc:.3f}  acc {accuracy_score(yv, p > 0.5):.3f}")

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    joblib.dump(heads, a.out)
    print(f"saved {a.out}")


if __name__ == "__main__":
    main()
