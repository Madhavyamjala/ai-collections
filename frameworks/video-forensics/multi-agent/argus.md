<div align="center">

# ARGUS

**Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection**

[![Category](https://img.shields.io/badge/Category-AIGV%20detection%20%2F%20Multi--agent%20MLLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Paper](https://img.shields.io/badge/Paper-arXiv%202026-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2608.06865) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/XavierJiezou/ARGUS) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://github.com/XavierJiezou/ARGUS/blob/main/LICENSE) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/XavierJiezou/argus-models) [![Project](https://img.shields.io/badge/Project-page-blue?style=for-the-badge)](https://xavierjiezou.github.io/ARGUS/)

</div>

---

> **Status:** Available. Code, weights, dataset (FaceVid-Forensics-100K) and a Gradio Space are all public.

## What it is

Four observer agents (texture, lighting, motion, physics) are LoRA adapters on Qwen2.5-VL that each write a forensic report; a judge adapter (SFT then GRPO) reads the reports, optionally with the frames, and gives the verdict.

## Release date

**2026-07-30 (weights on Hugging Face) · 2026-08-07 (paper)**

## Released checkpoints, hardware & speed

| Checkpoint | Base model | What it is | Size | Min VRAM | Est. time / video |
|---|---|---|---|---|---|
| `qwen2_5_vl_7b/main/shared/lora/{texture,lighting,motion,physics}` | Qwen2.5-VL-7B-Instruct | 4 observer LoRAs | part of 8.7 GB repo | ~20 GB (bf16) / ~10 GB (4-bit) | ~20–60 s (5 model passes, 16 frames, est.) |
| `qwen2_5_vl_7b/main/grpo_video/lora/judge` | Qwen2.5-VL-7B-Instruct | Judge, reads reports + frames (main result) | 〃 | 〃 | 〃 |
| `qwen2_5_vl_7b/main/{sft_text,sft_video,grpo_text}/lora/judge` | Qwen2.5-VL-7B-Instruct | Ablation judges | 〃 | 〃 | 〃 |
| `cross_model/internvl_obs_internvl_judge_*` | InternVL3.5-8B | Cross-backbone variants | 〃 | ~22 GB (bf16, est.) | 〃 |

> **Estimates, not benchmarks.** Every released checkpoint here is built on Qwen2.5-VL-7B (8.29 B params). bf16 weights are ~16.6 GB; inference with a 16-frame video needs roughly 20–24 GB VRAM (≈ 9–10 GB in 4-bit). Speed is dominated by video length and number of agents/tool calls, so it is given per video, not per token.

## Official links

| | Link |
|---|---|
| Code | https://github.com/XavierJiezou/ARGUS |
| Weights | https://huggingface.co/XavierJiezou/argus-models |
| Dataset | https://huggingface.co/datasets/XavierJiezou/ARGUS-datasets |
| Demo Space | https://huggingface.co/spaces/XavierJiezou/ARGUS |
| Project page | https://xavierjiezou.github.io/ARGUS/ |
| Paper | https://arxiv.org/abs/2608.06865 |

## Paper & citation

- **ARGUS: Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection** : [arXiv:2608.06865](https://arxiv.org/abs/2608.06865) · [PDF](https://arxiv.org/pdf/2608.06865)

### ARGUS

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{argus,
      title={Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection},
      author={Xuechao Zou and Shun Zhang and Kai Li and Yi Zhou and Xinyu Sun and Yuhui Chen and Zhe Wu and Congyan Lang and Junliang Xing},
      year={2026},
      eprint={2608.06865},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2608.06865},
}
```
</details>

<details><summary><b>APA</b></summary>

Zou, X., Zhang, S., Li, K., Zhou, Y., Sun, X., Chen, Y., Wu, Z., Lang, C., & Xing, J. (2026). *Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection*. arXiv preprint arXiv:2608.06865. https://arxiv.org/abs/2608.06865
</details>

<details><summary><b>MLA</b></summary>

Zou, Xuechao, et al. "Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection." *arXiv preprint arXiv:2608.06865*, 2026, https://arxiv.org/abs/2608.06865.
</details>

<details><summary><b>IEEE</b></summary>

X. Zou et al., "Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection," *arXiv preprint arXiv:2608.06865*, 2026. [Online]. Available: https://arxiv.org/abs/2608.06865
</details>

<details><summary><b>Chicago</b></summary>

Zou, Xuechao, Shun Zhang, Kai Li, Yi Zhou, Xinyu Sun, Yuhui Chen, Zhe Wu, Congyan Lang, and Junliang Xing. 2026. "Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection." *arXiv preprint arXiv:2608.06865*. https://arxiv.org/abs/2608.06865.
</details>


## Quick start

### Install & download weights

```bash
git clone https://github.com/XavierJiezou/ARGUS.git && cd ARGUS
conda create -n argus python=3.12 -y && conda activate argus
bash create_env.sh

# base model + ARGUS LoRA weights
hf download Qwen/Qwen2.5-VL-7B-Instruct --local-dir checkpoints/Qwen2.5-VL-7B-Instruct
hf download XavierJiezou/argus-models --local-dir weights
```

### Run on a single video

```bash
python -m src.argus_infer argus \
  --video samples/example.mp4 \
  --base-model checkpoints/Qwen2.5-VL-7B-Instruct \
  --texture-lora  weights/qwen2_5_vl_7b/main/shared/lora/texture \
  --lighting-lora weights/qwen2_5_vl_7b/main/shared/lora/lighting \
  --motion-lora   weights/qwen2_5_vl_7b/main/shared/lora/motion \
  --physics-lora  weights/qwen2_5_vl_7b/main/shared/lora/physics \
  --judge-lora    weights/qwen2_5_vl_7b/main/grpo_video/lora/judge \
  --with-video
```

## Mass generation (batch inference)

Runs a whole split file (JSON list of videos) and writes one prediction file, then scores it:

```bash
python -m src.argus_infer argus \
  --input data/FaceVid-Forensics-100K/splits/ood.json \
  --dataset-root data/FaceVid-Forensics-100K \
  --base-model checkpoints/Qwen2.5-VL-7B-Instruct \
  --observer-lora-root weights/qwen2_5_vl_7b/main/shared/lora \
  --judge-lora weights/qwen2_5_vl_7b/main/grpo_video/lora/judge \
  --with-video --num-frames 16 \
  --output outputs/argus/argus_video_ood.json

python -m src.evaluate outputs/argus/argus_video_ood.json
```

To run your own videos, build a split JSON in the same format as `splits/ood.json` pointing at them.
