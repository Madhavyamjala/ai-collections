<div align="center">

# DeMamba (recreated)

**Unofficial training and inference pipeline for DeMamba, because no official checkpoint is published.**

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=for-the-badge)](../../frameworks/video-forensics/spatio-temporal-classifier/demamba.md)
[![Official code](https://img.shields.io/badge/Official%20code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/chenhaoxing/DeMamba)
[![Paper](https://img.shields.io/badge/arXiv-2405.19707-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2405.19707)

</div>

---

## What is official and what is recreated

| Part | Source |
|---|---|
| Model (`XCLIP_DeMamba`, Mamba block, heads) | **Official**: imported unchanged from a clone of the official repo |
| Hyper-parameters (AdamW lr 1e-6, wd 1e-8, BCE, 30 epochs, MultiStepLR [20, 25], batch 128, 4000 it/epoch) | **Official** (`configs/XCLIP_DeMamba.yaml`, `train.py`) |
| Frame extraction rule (2 fps if >= 4 s, else ceil(8 / duration) fps), 8 frames, 224 px, augmentations | **Official** behaviour, re-implemented for local files |
| Data loading | **Recreated**: the official loader reads from the authors' private storage (`download_oss_file`, undefined in the repo) |
| X-CLIP backbone | **Assumed** `microsoft/xclip-base-patch16`: the official code loads an unnamed local copy; base/16 matches its 768-d, 14x14-patch shapes |
| Single-video and batch prediction | **Recreated**: the repo has no inference script |

## Hardware

| Stage | Min VRAM | Notes |
|---|---|---|
| Training, batch 128, bf16 | ~4 x 40 GB (est.) | lower `--batch-size` for one GPU (e.g. 16 on 24 GB) |
| Inference | ~4 GB (est.) | X-CLIP-B/16 + Mamba block, 8 frames per video |

## 1. Install

```bash
git clone https://github.com/chenhaoxing/DeMamba.git
pip install -r requirements.txt
hf download microsoft/xclip-base-patch16 --local-dir weights/xclip-base-patch16
# ffmpeg + ffprobe must be on PATH for prepare_data.py
```

## 2. Data

GenVideo / GenVideo-100K (the paper's data) is on ModelScope:

```bash
pip install modelscope
modelscope download --dataset cccnju/GenVideo-100K --local_dir data/GenVideo-100K
```

Arrange any real/fake videos as `videos/real/**` and `videos/fake/**`, then extract frames and build the CSVs:

```bash
python prepare_data.py --videos videos --frames frames --out data --val-ratio 0.1
```

## 3. Train

```bash
python train.py --demamba-repo DeMamba --frames frames \
  --train-csv data/train.csv --val-csv data/val.csv \
  --xclip weights/xclip-base-patch16 --out runs/demamba
# writes runs/demamba/last.pth and best_acc.pth (best validation accuracy, as in the official code)
```

## 4. Run on a single video

```bash
python predict.py --demamba-repo DeMamba --checkpoint runs/demamba/best_acc.pth \
  --xclip weights/xclip-base-patch16 --input clip.mp4
```

## 5. Batch (mass) inference

```bash
python predict.py --demamba-repo DeMamba --checkpoint runs/demamba/best_acc.pth \
  --xclip weights/xclip-base-patch16 --input videos_to_check/ --out preds.csv --batch-size 32
```

Output columns: `video, p_fake, prediction`. A `.txt` file with one path per line also works as `--input`.

## Files

| File | Purpose |
|---|---|
| `common.py` | Frame-rate rule, augmentation, clip tensor, official model import |
| `prepare_data.py` | Videos -> frame folders + `train.csv` / `val.csv` |
| `train.py` | Training loop with the official settings |
| `predict.py` | Single-video and batch inference |
| `test_smoke.py` | Offline checks (no downloads, no GPU) |
