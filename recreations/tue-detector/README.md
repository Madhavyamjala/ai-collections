<div align="center">

# TUE-Detector (recreated RL stage + inference)

**Finish the training the public checkpoint is missing, then run single-video and batch inference.**

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=for-the-badge)](../../frameworks/video-forensics/tool-using-agent/tue-detector.md)
[![Official code](https://img.shields.io/badge/Official%20code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/Louis-YW/TUE)
[![SFT weights](https://img.shields.io/badge/SFT%20weights-Hugging%20Face-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/Louis-YW/TUE-Detector-SFT-ep4p5)

</div>

---

## What is official and what is recreated

| Part | Source |
|---|---|
| SFT checkpoint (merged, pre-RL) | **Official**: `Louis-YW/TUE-Detector-SFT-ep4p5` |
| GRPO trainer, reward, tools, tool card prompt, rollout engine | **Official**: `scripts/train_rl.py`, `tue_detector.training`, `tue_detector.runtime`, `prompts/tool_card.txt` |
| RL hyper-parameters (group 8, temperature 0.8, lr 2e-6, KL 0.1, LoRA r 32) | **Official** (`configs/rl.yaml`, `GRPOConfig` defaults) |
| Video -> measurements -> prompt | **Recreated** (`prompting.py`): the public code has no video decoder; we compute the inputs the official initial analyzers accept and run those analyzers |
| RL data builder, LoRA merge, single/batch inference | **Recreated** |

The final RL checkpoint from the paper is not public, so results from this pipeline will differ from the paper.

## Hardware

| Stage | Min VRAM | Notes |
|---|---|---|
| RL (GRPO, LoRA) | ~2 x 40 GB (est.) | policy + frozen reference copy + a vLLM rollout engine for an 8B model |
| Inference | ~20 GB (est.) | vLLM, bf16, 8B model |

## 1. Install

```bash
git clone https://github.com/Louis-YW/TUE.git
pip install -e 'TUE[training,gpu]'
pip install -r requirements.txt
hf download Louis-YW/TUE-Detector-SFT-ep4p5 --local-dir checkpoints/TUE-SFT
```

## 2. Build RL prompts

CSV with `video,label` (label `real`/`fake` or `0`/`1`):

```bash
python build_rl_data.py --tue-repo TUE --csv train_videos.csv --out rl_prompts.jsonl
```

## 3. Train the RL stage (official trainer)

```bash
bash TUE/scripts/train_final.sh --model checkpoints/TUE-SFT --data rl_prompts.jsonl --output runs/rl \
  --group-size 8 --temperature 0.8
python merge_lora.py --base checkpoints/TUE-SFT --adapter runs/rl/final --out runs/rl-merged
```

## 4. Run on a single video

```bash
python infer.py --tue-repo TUE --model runs/rl-merged --input clip.mp4
# or skip RL and use the public SFT checkpoint directly:
python infer.py --tue-repo TUE --model checkpoints/TUE-SFT --input clip.mp4
```

## 5. Batch (mass) inference

```bash
python infer.py --tue-repo TUE --model runs/rl-merged --input videos_to_check/ --out preds.jsonl
```

One JSON line per video with the answer, the tools called and the full response; re-running resumes.

Heavy perception tools (CoTracker, Grounding DINO, SAM 3, RAFT, Depth Anything V2) are optional backends in TUE.
Without them, calls to those tools return a "backend required" result and the model relies on the numerical tools;
see `TUE/docs/HEAVY_BACKENDS.md` to plug them in.

## Files

| File | Purpose |
|---|---|
| `prompting.py` | Video -> measurements -> official analyzers -> prompt |
| `build_rl_data.py` | Prompt file for `train_rl.py` |
| `merge_lora.py` | Merge the RL LoRA adapter into the SFT checkpoint |
| `infer.py` | Single-video and batch inference via the official rollout engine |
| `test_smoke.py` | Offline checks (no downloads, no GPU) |
