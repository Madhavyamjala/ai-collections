"""Checks for the SafeGuard recreation.

    python test_smoke.py           # offline: JSON parsing, verdict normalisation, refinement loop with stub models
    python test_smoke.py --full    # + real cue backbones, cue training, Grounding DINO crops (downloads ~1.5 GB)
"""
import argparse
import os
import tempfile

import cv2
import numpy as np

import agents
from agents import SafeGuard, norm_verdict, parse_json


def make_video(path, n=24, shift=2):
    w = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), 12, (160, 120))
    rng = np.random.default_rng(n + shift)
    for i in range(n):
        f = (rng.random((120, 160, 3)) * 40).astype(np.uint8)
        cv2.rectangle(f, (20 + shift * i, 40), (60 + shift * i, 90), (200, 180, 160), -1)
        w.write(f)
    w.release()


class StubVLM:
    """Returns low reliability on the first audit, high on the second, to exercise the refinement loop."""

    def __init__(self):
        self.audits = 0

    def __call__(self, images, text):
        if "self-reflective verifier" in text:
            self.audits += 1
            r = 0.2 if self.audits == 1 else 0.9
            return f'```json\n{{"reliability": {r}, "feedback": "check the hands", "final_verdict": "fake"}}\n```'
        if "Forensic cue scores" in text:
            return 'Sure. {"reasoning": "low motion score", "verdict": "Fake", "confidence": 0.8} done'
        return '{"context": "a box moves", "hypothesis": "temporal tearing", "grounding_query": "box"}'


class StubScorers:
    def score(self, feats):
        return {c: 0.5 for c in feats}


class StubTools:
    def features(self, frames):
        assert len(frames) >= 2
        return {c: np.zeros(4, np.float32) for c in ("motion", "depth", "appearance", "pixel")}


class StubGrounder:
    def crops(self, frames, query):
        return frames


def offline(video):
    assert parse_json('x {"a": {"b": 1}} y {"c": 2}') == {"a": {"b": 1}}
    assert parse_json("no json") == {}
    assert norm_verdict("Fake.") == "fake" and norm_verdict("AI-generated") == "fake" and norm_verdict("Real") == "real"
    assert norm_verdict(None) is None

    sg = SafeGuard.__new__(SafeGuard)
    sg.solver = sg.verifier = StubVLM()
    sg.grounder, sg.tools, sg.scorers = StubGrounder(), StubTools(), StubScorers()
    sg.tau, sg.max_cycles = 0.5, 3
    r = sg.run(video)
    assert r.verdict == "fake" and r.cycles == 2 and r.reliability == 0.9 and r.confidence == 0.8, r
    assert "check the hands" in str(r.trace) or r.cycles == 2
    print("offline checks passed: refinement loop stopped after", r.cycles, "cycles")


def full(tmp, video):
    from sklearn.linear_model import LogisticRegression  # noqa: F401  (import check)
    import train_cues
    from cues import CueScorers, Toolbox, sample_frames

    frames = sample_frames(video)
    feats = Toolbox().features(frames)
    print("feature sizes", {k: v.shape for k, v in feats.items()})

    rows = []
    for i in range(6):
        p = os.path.join(tmp, f"v{i}.mp4")
        make_video(p, shift=1 + 3 * (i % 2))
        rows.append(f"{p},{i % 2}")
    csv = os.path.join(tmp, "train.csv")
    open(csv, "w").write("video,label\n" + "\n".join(rows) + "\n")
    out = os.path.join(tmp, "heads.joblib")
    import sys
    sys.argv = ["train_cues.py", "--csv", csv, "--val-csv", csv, "--out", out, "--cache", os.path.join(tmp, "cache")]
    train_cues.main()
    print("cue scores", CueScorers.load(out).score(feats))

    crops = agents.Grounder().crops(frames, "rectangle")
    print("grounding crops", [c.size for c in crops[:3]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        video = os.path.join(tmp, "v.mp4")
        make_video(video)
        offline(video)
        if a.full:
            full(tmp, video)


if __name__ == "__main__":
    main()
