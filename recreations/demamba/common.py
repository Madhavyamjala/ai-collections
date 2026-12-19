"""Shared pieces for the DeMamba recreation: frame-rate rule, clip loading, augmentation, model import."""
import math
import os
import random
import sys

import cv2
import numpy as np
import torch

SELECT_FRAMES = 8           # official: select_frame_nums = 8
SIZE = 224                  # official: albumentations.Resize(224, 224)
MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)   # official uses ImageNet stats
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)
OFFICIAL_XCLIP_PATH = "GenVideo/pretrained_weights/xclip"


def extraction_fps(duration_s: float) -> float:
    """Official Preprocess/video2frame.py: 2 fps for videos >= 4 s, else ceil(8 / duration) fps."""
    if duration_s >= 4:
        return 2.0
    return float(math.ceil(8 / max(duration_s, 1e-3)))


def center_crop_pct(img: np.ndarray, pct: float) -> np.ndarray:
    """Official crop_center_by_percentage: trims pct of the longer side on both ends."""
    h, w = img.shape[:2]
    if w > h:
        d = int(w * pct)
        return img[:, d:w - d]
    d = int(h * pct)
    return img[d:h - d, :]


def pick_window(n: int, train: bool) -> list:
    """Indices of 8 consecutive frames (random start when training, centred otherwise)."""
    if n >= SELECT_FRAMES:
        start = random.randint(0, n - SELECT_FRAMES) if train else (n - SELECT_FRAMES) // 2
        return list(range(start, start + SELECT_FRAMES))
    return list(range(n))


class ClipAug:
    """Same augmentation family and probabilities as the official training loader,
    sampled once per clip so every frame gets identical parameters."""

    def __init__(self, train: bool):
        self.flip = train and random.random() < 0.5
        self.jpeg = random.randint(50, 100) if train and random.random() < 0.5 else None
        self.noise = train and random.random() < 0.3
        self.blur = random.choice([3, 5]) if train and random.random() < 0.3 else None
        self.gray = train and random.random() < 0.001

    def __call__(self, rgb: np.ndarray) -> np.ndarray:
        x = cv2.resize(rgb, (SIZE, SIZE), interpolation=cv2.INTER_LINEAR)
        if self.flip:
            x = x[:, ::-1]
        if self.jpeg is not None:
            ok, buf = cv2.imencode(".jpg", x[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, self.jpeg])
            x = cv2.imdecode(buf, cv2.IMREAD_COLOR)[:, :, ::-1]
        if self.noise:
            x = np.clip(x.astype(np.float32) + np.random.normal(0, np.sqrt(random.uniform(10, 50)), x.shape), 0, 255)
        if self.blur is not None:
            x = cv2.GaussianBlur(np.ascontiguousarray(x).astype(np.uint8), (self.blur, self.blur), 0)
        if self.gray:
            g = cv2.cvtColor(np.ascontiguousarray(x).astype(np.uint8), cv2.COLOR_RGB2GRAY)
            x = np.stack([g] * 3, -1)
        x = (np.asarray(x, dtype=np.float32) / 255.0 - MEAN) / STD
        return x.transpose(2, 0, 1)


def frames_to_tensor(frames_rgb: list, train: bool, crop_pct: float) -> torch.Tensor:
    """List of HxWx3 uint8 RGB frames -> (8, 3, 224, 224) float tensor, zero-padded like the official loader."""
    aug = ClipAug(train)
    out = [aug(center_crop_pct(f, crop_pct) if crop_pct else f) for f in frames_rgb]
    while len(out) < SELECT_FRAMES:
        out.append(np.zeros((3, SIZE, SIZE), dtype=np.float32))
    return torch.from_numpy(np.stack(out[:SELECT_FRAMES]))


def read_video_frames(path: str) -> list:
    """Decode a video at the official extraction rate (in memory, no ffmpeg needed). Returns RGB frames."""
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    step = max(1, int(round(fps / extraction_fps(total / fps if total else 0.0))))
    frames, i = [], 0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        if i % step == 0:
            frames.append(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
        i += 1
    cap.release()
    return frames


def load_model(demamba_repo: str, xclip: str, variant: str = "XCLIP_DeMamba"):
    """Import the official model class from a clone of github.com/chenhaoxing/DeMamba.

    The official class hard-codes the X-CLIP path 'GenVideo/pretrained_weights/xclip'; we redirect it to `xclip`
    (default microsoft/xclip-base-patch16, which matches the 768-d / 14x14-patch shapes the code expects).
    """
    import transformers

    models_dir = os.path.join(os.path.abspath(demamba_repo), "models")
    if not os.path.isdir(models_dir):
        raise FileNotFoundError(f"{models_dir} not found: git clone https://github.com/chenhaoxing/DeMamba.git first")
    sys.path.insert(0, models_dir)                       # mamba_base, pscan and clip are imported top-level
    orig = transformers.XCLIPVisionModel.from_pretrained

    def redirect(path, *a, **k):
        return orig(xclip if path == OFFICIAL_XCLIP_PATH else path, *a, **k)

    transformers.XCLIPVisionModel.from_pretrained = redirect
    try:
        import DeMamba as official                       # models/DeMamba.py
        return getattr(official, variant)()
    finally:
        transformers.XCLIPVisionModel.from_pretrained = orig


def load_state(model, ckpt_path: str):
    """Accepts checkpoints from this recreation or the official DataParallel format ('module.' prefix)."""
    sd = torch.load(ckpt_path, map_location="cpu")
    sd = sd.get("model_state_dict", sd)
    sd = {k[7:] if k.startswith("module.") else k: v for k, v in sd.items()}
    model.load_state_dict(sd)
    return model
