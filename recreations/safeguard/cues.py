"""Forensic toolbox of the SafeGuard recreation: four cue scorers (motion, depth, appearance, pixel).

Paper (arXiv 2607.03069, Sec. 3.1 and Implementation Details): RAFT (motion), Depth Anything V2 (depth),
DINOv2 (appearance) and D3 (pixel-level) each output the probability that a region is real; all tools are
optimised on the GenVideo training split.

Recreation: each tool = a frozen backbone that turns 8 frames into a fixed-length feature vector, plus a
logistic-regression head trained on real/fake videos (train_cues.py). The paper fine-tunes D3 and Depth
Anything V2 end to end; here they stay frozen and only the heads are trained.
"""
from __future__ import annotations

import os
from functools import cached_property

import cv2
import numpy as np
import torch
from PIL import Image

CUES = ("motion", "depth", "appearance", "pixel")
N_FRAMES = 8                       # paper: uniformly sample 8 frames


def sample_frames(path: str, n: int = N_FRAMES) -> list[Image.Image]:
    cap = cv2.VideoCapture(path)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    idx = set(np.linspace(0, max(total - 1, 0), n).round().astype(int).tolist()) if total else None
    frames, i = [], 0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        if idx is None or i in idx:
            frames.append(Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)))
        i += 1
    cap.release()
    if idx is None and len(frames) > n:                       # unknown frame count: thin out afterwards
        frames = [frames[j] for j in np.linspace(0, len(frames) - 1, n).round().astype(int)]
    return frames


def _stats(x: np.ndarray) -> np.ndarray:
    """mean/std/min/max over the time axis of a (T, D) array, flattened."""
    return np.concatenate([x.mean(0), x.std(0), x.min(0), x.max(0)])


def temporal_diffs(emb: np.ndarray) -> np.ndarray:
    """D3-style features: statistics of first- and second-order temporal differences of per-frame embeddings."""
    if len(emb) < 3:
        emb = np.concatenate([emb] * 3)[:3]
    d1, d2 = np.diff(emb, 1, 0), np.diff(emb, 2, 0)
    n1, n2 = np.linalg.norm(d1, axis=1), np.linalg.norm(d2, axis=1)
    return np.array([n1.mean(), n1.std(), n2.mean(), n2.std(), n2.std() / (n2.mean() + 1e-6)])


class Toolbox:
    """Lazily loads each backbone; `features(frames)` returns {cue: vector}."""

    def __init__(self, device: str | None = None,
                 dinov2: str = "facebook/dinov2-small",
                 depth: str = "depth-anything/Depth-Anything-V2-Small-hf",
                 clip: str = "openai/clip-vit-base-patch16"):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.ids = {"dinov2": dinov2, "depth": depth, "clip": clip}

    # ---- backbones -------------------------------------------------------------------------
    @cached_property
    def raft(self):
        from torchvision.models.optical_flow import Raft_Small_Weights, raft_small
        w = Raft_Small_Weights.DEFAULT
        return raft_small(weights=w).eval().to(self.device), w.transforms()

    @cached_property
    def depth_model(self):
        from transformers import AutoImageProcessor, AutoModelForDepthEstimation
        return (AutoImageProcessor.from_pretrained(self.ids["depth"]),
                AutoModelForDepthEstimation.from_pretrained(self.ids["depth"]).eval().to(self.device))

    @cached_property
    def dino(self):
        from transformers import AutoImageProcessor, AutoModel
        return (AutoImageProcessor.from_pretrained(self.ids["dinov2"]),
                AutoModel.from_pretrained(self.ids["dinov2"]).eval().to(self.device))

    @cached_property
    def clip_model(self):
        from transformers import CLIPModel, CLIPProcessor
        return (CLIPProcessor.from_pretrained(self.ids["clip"]),
                CLIPModel.from_pretrained(self.ids["clip"]).eval().to(self.device))

    # ---- cue features ----------------------------------------------------------------------
    @torch.no_grad()
    def motion(self, frames):
        model, tf = self.raft
        imgs = torch.stack([torch.from_numpy(np.asarray(f.resize((224, 224)))).permute(2, 0, 1) for f in frames])
        a, b = tf(imgs[:-1], imgs[1:])
        flow = model(a.to(self.device), b.to(self.device))[-1].cpu().numpy()      # (T-1, 2, H, W)
        mag = np.linalg.norm(flow, axis=1)
        per = np.stack([mag.mean((1, 2)), mag.std((1, 2)), np.percentile(mag, 95, axis=(1, 2)),
                        np.abs(np.diff(flow, axis=3)).mean((1, 2, 3)),                 # spatial flow roughness
                        np.abs(np.diff(flow, axis=2)).mean((1, 2, 3))], 1)
        jerk = np.abs(np.diff(mag.mean((1, 2)), 2)) if len(mag) > 2 else np.zeros(1)   # temporal smoothness
        return np.concatenate([_stats(per), [jerk.mean(), jerk.max()]])

    @torch.no_grad()
    def depth(self, frames):
        proc, model = self.depth_model
        d = model(**proc(images=frames, return_tensors="pt").to(self.device)).predicted_depth.float().cpu().numpy()
        d = (d - d.mean((1, 2), keepdims=True)) / (d.std((1, 2), keepdims=True) + 1e-6)
        gy, gx = np.gradient(d, axis=(1, 2))
        per = np.stack([np.abs(gx).mean((1, 2)), np.abs(gy).mean((1, 2)),
                        np.percentile(np.hypot(gx, gy), 95, axis=(1, 2))], 1)
        dt = np.abs(np.diff(d, axis=0)).mean((1, 2)) if len(d) > 1 else np.zeros(1)   # depth flicker
        return np.concatenate([_stats(per), [dt.mean(), dt.std(), dt.max()]])

    @torch.no_grad()
    def appearance(self, frames):
        proc, model = self.dino
        emb = model(**proc(images=frames, return_tensors="pt").to(self.device)).pooler_output.float().cpu().numpy()
        return np.concatenate([emb.mean(0), emb.std(0), temporal_diffs(emb)])

    @torch.no_grad()
    def pixel(self, frames):
        proc, model = self.clip_model
        px = proc(images=frames, return_tensors="pt")["pixel_values"].to(self.device)
        emb = model.get_image_features(pixel_values=px).float().cpu().numpy()
        emb /= np.linalg.norm(emb, axis=1, keepdims=True) + 1e-6
        hf = [np.abs(cv2.Laplacian(cv2.cvtColor(np.asarray(f.resize((224, 224))), cv2.COLOR_RGB2GRAY), cv2.CV_32F)).mean()
              for f in frames]                                                       # high-frequency energy
        return np.concatenate([temporal_diffs(emb), [np.mean(hf), np.std(hf)]])

    def features(self, frames, cues=CUES) -> dict:
        if len(frames) < 2:
            raise ValueError("need at least 2 frames")
        return {c: getattr(self, c)(frames).astype(np.float32) for c in cues}


class CueScorers:
    """Trained heads: P(real) per cue. Saved/loaded as one joblib file by train_cues.py."""

    def __init__(self, heads: dict):
        self.heads = heads

    @classmethod
    def load(cls, path: str):
        import joblib
        if not os.path.exists(path):
            raise FileNotFoundError(f"{path} not found: run train_cues.py first")
        return cls(joblib.load(path))

    def score(self, feats: dict) -> dict:
        out = {}
        for cue, x in feats.items():
            head = self.heads[cue]
            p_fake = head.predict_proba(x[None])[0, list(head.classes_).index(1)]
            out[cue] = round(float(1.0 - p_fake), 4)          # paper: probability that the region is real
        return out
