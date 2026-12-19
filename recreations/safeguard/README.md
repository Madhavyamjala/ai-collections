<div align="center">

# SafeGuard (recreated)

**Unofficial, open-model recreation of SafeGuard. The authors have not released code, weights or data yet.**

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=for-the-badge)](../../frameworks/video-forensics/multi-agent/safeguard.md)
[![Paper](https://img.shields.io/badge/arXiv-2607.03069-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2607.03069)

</div>

---

## How it maps to the paper

| Paper (Sec. 3) | This recreation |
|---|---|
| Solver: hypothesis generation and routing (Eq. 1-2), GPT-4o | Open VLM (default `Qwen/Qwen2.5-VL-7B-Instruct`; the paper's open variant uses Qwen3-VL-32B) writes context, hypothesis and a grounding query |
| Forensic trace extraction: Grounding DINO boxes, SAM 2 masks | `IDEA-Research/grounding-dino-base` boxes; **box crops instead of SAM 2 masks** |
| Toolbox (Eq. 3): RAFT, Depth Anything V2, DINOv2, D3, trained on GenVideo | Frozen RAFT-small, Depth-Anything-V2-Small, DINOv2-small and CLIP (D3-style second-order features), each with a **trained logistic-regression head** giving P(real) |
| Evidence-grounded reasoning (Eq. 4) | Solver turns context + hypothesis + cue scores into verdict and confidence |
| Self-reflective verifier (Eq. 5), Gemini-2.5-Pro | Same open VLM (or `--verifier`), audits the trace and the region crops and returns reliability + feedback |
| Closed-loop refinement (Eq. 6), threshold and cycle bound | `--tau` (default 0.5) and `--max-cycles` (default 2); the paper's exact values were not recoverable from its HTML version |
| 8 uniformly sampled frames | Same |

The paper's VLM agents are not trained ("no end-to-end fine-tuning"); only the forensic tools are. So the
**training pipeline here trains the four cue scorers**, and inference runs the full agent loop.

## Hardware

| Stage | Min VRAM | Notes |
|---|---|---|
| Cue training | ~4 GB (est.) | Frozen backbones; feature extraction is cached per video |
| Inference, Qwen2.5-VL-7B | ~20 GB (est.) | + ~2 GB for Grounding DINO and the cue backbones; several VLM calls per video |

## 1. Install

```bash
pip install -r requirements.txt
```

## 2. Train the forensic cue scorers

Make a CSV with `video,label` (0 = real, 1 = fake). The paper trains on the GenVideo training split
(`modelscope download --dataset cccnju/GenVideo-100K --local_dir data/GenVideo-100K`).

```bash
python train_cues.py --csv train.csv --val-csv val.csv --out weights/cue_heads.joblib
```

Prints per-cue validation AUC and saves all four heads in one file.

## 3. Run on a single video

```bash
python predict.py --cue-heads weights/cue_heads.joblib --input clip.mp4
```

Prints the verdict, confidence, verifier reliability, number of refinement cycles and the full evidence trace.

## 4. Batch (mass) inference

```bash
python predict.py --cue-heads weights/cue_heads.joblib --input videos_to_check/ --out preds.jsonl
# bigger solver, separate verifier:
python predict.py --cue-heads weights/cue_heads.joblib --input videos_to_check/ --out preds.jsonl \
  --solver Qwen/Qwen2.5-VL-32B-Instruct --verifier Qwen/Qwen2.5-VL-7B-Instruct
```

One JSON line per video; re-running the same command resumes where it stopped.

## Files

| File | Purpose |
|---|---|
| `cues.py` | Frame sampling, the four cue feature extractors, trained cue scorers |
| `train_cues.py` | Training pipeline for the cue scorers |
| `agents.py` | Solver, grounding, verifier and refinement loop |
| `predict.py` | Single-video and batch inference |
| `test_smoke.py` | Offline checks (no downloads, no GPU) |
