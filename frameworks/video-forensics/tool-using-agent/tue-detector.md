<div align="center">

# TUE-Detector

**A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos**

[![Category](https://img.shields.io/badge/Category-AIGV%20detection%20%2F%20Tool--using%20MLLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Paper](https://img.shields.io/badge/Paper-arXiv%202026-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2608.30704) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/Louis-YW/TUE) [![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://github.com/Louis-YW/TUE) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/Louis-YW/TUE-Detector-SFT-ep4p5)

</div>

---

> **Status:** Partial. Only the **merged post-SFT, pre-RL** checkpoint is public. The final RL checkpoint is not released. Heavy vision tool backends need their own weights.

## What it is

A Qwen-class MLLM trained (SFT then RL) to call forensic tools over three rounds: 12 initial forensic analyzers plus a 41-entry runtime library, then reason over the tool evidence.

## Release date

**2026-08-28 (weights) · 2026-08-31 (paper)**

## Released checkpoints, hardware & speed

| Checkpoint | Base model | Stage | Size | Min VRAM | Est. time / video |
|---|---|---|---|---|---|
| `Louis-YW/TUE-Detector-SFT-ep4p5` | Qwen2.5-VL-7B class | Merged SFT (pre-RL) | 8.29 B params | ~20 GB (bf16) / ~10 GB (4-bit) + tool backends | ~30–120 s (3 tool rounds, est.) |

> **Estimates, not benchmarks.** Every released checkpoint here is built on Qwen2.5-VL-7B (8.29 B params). bf16 weights are ~16.6 GB; inference with a 16-frame video needs roughly 20–24 GB VRAM (≈ 9–10 GB in 4-bit). Speed is dominated by video length and number of agents/tool calls, so it is given per video, not per token.

## Recreated pipeline (unofficial)

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=flat-square)](../../../recreations/tue-detector/README.md)

Only the pre-RL checkpoint is public, so this repo includes the missing pieces. That means a video-to-prompt builder (the public code has no video decoder), RL data preparation for the official GRPO trainer, a LoRA merge step, and single-video and batch inference through the official rollout engine.

Training, single-video and batch code, with full steps: [recreations/tue-detector](../../../recreations/tue-detector/README.md).

## Official links

| | Link |
|---|---|
| Code | https://github.com/Louis-YW/TUE |
| Weights | https://huggingface.co/Louis-YW/TUE-Detector-SFT-ep4p5 |
| Runtime tool map | https://github.com/Louis-YW/TUE/blob/main/docs/RUNTIME_LIBRARY.md |
| Paper | https://arxiv.org/abs/2608.30704 |

## Paper & citation

- **TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos** : [arXiv:2608.30704](https://arxiv.org/abs/2608.30704) · [PDF](https://arxiv.org/pdf/2608.30704)

### TUE-Detector

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{wu2026tuedetectortoolusingexpertmllmbased,
      title={TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos}, 
      author={Yichen Wu and Haoxuan Qu and Yongxing Dai and Yan Bai and Yihang Lou and Yuqi Lin and Hossein Rahmani and Jun Liu},
      year={2026},
      eprint={2608.30704},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2608.30704}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Wu, Y., Qu, H., Dai, Y., Bai, Y., Lou, Y., Lin, Y., Rahmani, H., & Liu, J. (2026). *TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos*. arXiv preprint arXiv:2608.30704. https://arxiv.org/abs/2608.30704
</details>

<details><summary><b>MLA</b></summary>

Wu, Yichen, et al. "TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos." *arXiv preprint arXiv:2608.30704*, 2026, https://arxiv.org/abs/2608.30704.
</details>

<details><summary><b>IEEE</b></summary>

Y. Wu et al., "TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos," *arXiv preprint arXiv:2608.30704*, 2026. [Online]. Available: https://arxiv.org/abs/2608.30704
</details>

<details><summary><b>Chicago</b></summary>

Wu, Yichen, Haoxuan Qu, Yongxing Dai, Yan Bai, Yihang Lou, Yuqi Lin, Hossein Rahmani, and Jun Liu. 2026. "TUE-Detector: A Tool-Using Expert MLLM-Based Detector for AI-Generated Videos." *arXiv preprint arXiv:2608.30704*. https://arxiv.org/abs/2608.30704.
</details>


## Quick start

### Install & download weights

```bash
git clone https://github.com/Louis-YW/TUE.git && cd TUE
python3 -m pip install -e .                    # runtime + tools
python3 -m pip install -e '.[training,gpu]'    # optional: training / GPU extras
hf download Louis-YW/TUE-Detector-SFT-ep4p5 --local-dir checkpoints/TUE-SFT
```

### Run on a single video

The repo ships the tool registries rather than a one-command detector. Check the tools load:

```python
from tue_detector.initial_forensics import build_initial_forensic_registry
from tue_detector.runtime import build_public_runtime_registry

initial_tools = build_initial_forensic_registry()   # 12 analyzers
runtime_tools = build_public_runtime_registry()     # 41 runtime tools
print(len(initial_tools), len(runtime_tools))
print(runtime_tools.get("fit_parabola")([[0, 0], [1, 1], [2, 4]]).raw_output)
```

Then load the checkpoint like any Qwen2.5-VL model (see `models/multimodal/vision-language/qwen2.5-vl.md`) with
`MODEL_ID = "checkpoints/TUE-SFT"`; the three-round tool protocol is in `src/tue_detector/runtime/protocol.py`.

## Mass generation (batch inference)

Training entry points (the repo's own scripts) : use the same `MODEL` path for batch inference experiments:

```bash
python3 scripts/train_sft.py --model MODEL --data trajectories.jsonl --output runs/sft
python3 scripts/train_rl.py  --model MODEL --data prompts.jsonl      --output runs/rl
```

> No official batch-inference script is published yet; loop the single-video protocol over a folder.
