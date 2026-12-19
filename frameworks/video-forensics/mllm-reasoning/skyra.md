<div align="center">

# Skyra

**AI-Generated Video Detection via Grounded Artifact Reasoning**

[![Category](https://img.shields.io/badge/Category-AIGV%20detection%20%2F%20MLLM%20artifact%20reasoning-8A2BE2?style=for-the-badge)](../../../README.md) [![Paper](https://img.shields.io/badge/Paper-arXiv%202025-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2512.15693) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/JoeLeelyf/Skyra) [![License](https://img.shields.io/badge/License-CC%20BY%204.0-green?style=for-the-badge)](https://github.com/JoeLeelyf/Skyra) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/JoeLeelyf/Skyra-RL) [![Project](https://img.shields.io/badge/Project-page-blue?style=for-the-badge)](https://joeleelyf.github.io/Skyra/)

</div>

---

> **Status:** Available. Code, both checkpoints, the ViF-CoT-4K training set and the ViF-Bench benchmark are public.

## What it is

A Qwen2.5-VL-7B detector fine-tuned (SFT on ViF-CoT-4K, then RL) to point at concrete visual artifacts, using a hierarchical artifact taxonomy, before giving a real/fake verdict.

## Release date

**2025-12-15 (weights) · 2025-12-17 (paper)**

## Released checkpoints, hardware & speed

| Checkpoint | Base model | Stage | Size | Min VRAM | Est. time / video |
|---|---|---|---|---|---|
| `JoeLeelyf/Skyra-SFT` | Qwen2.5-VL-7B-Instruct | Supervised fine-tune | 8.29 B params (4 shards) | ~20 GB (bf16) / ~10 GB (4-bit) | ~3-10 s on one A100 with vLLM (est.) |
| `JoeLeelyf/Skyra-RL` | Qwen2.5-VL-7B-Instruct | SFT + RL (main model) | 8.29 B params | ~20 GB (bf16) / ~10 GB (4-bit) | ~3-10 s on one A100 with vLLM (est.) |

> **Estimates, not benchmarks.** Every released checkpoint here is built on Qwen2.5-VL-7B (8.29 B params). bf16 weights are ~16.6 GB; inference with a 16-frame video needs roughly 20–24 GB VRAM (≈ 9–10 GB in 4-bit). Speed is dominated by video length and number of agents/tool calls, so it is given per video, not per token.

## Official links

| | Link |
|---|---|
| Code | https://github.com/JoeLeelyf/Skyra |
| Skyra-RL | https://huggingface.co/JoeLeelyf/Skyra-RL |
| Skyra-SFT | https://huggingface.co/JoeLeelyf/Skyra-SFT |
| Collection | https://huggingface.co/collections/JoeLeelyf/skyra |
| ViF-Bench | https://huggingface.co/datasets/JoeLeelyf/ViF-Bench |
| Project page | https://joeleelyf.github.io/Skyra/ |
| Paper | https://arxiv.org/abs/2512.15693 |

## Paper & citation

- **Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning** : [arXiv:2512.15693](https://arxiv.org/abs/2512.15693) · [PDF](https://arxiv.org/pdf/2512.15693)

### Skyra

<details open><summary><b>BibTeX</b></summary>

```bibtex
@article{li2025skyra,
  title={Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning},
  author={Li, Yifei and Zheng, Wenzhao and Zhang, Yanran and Sun, Runze and Zheng, Yu and Chen, Lei and Zhou, Jie and Lu, Jiwen},
  journal={arXiv preprint arXiv:2512.15693},
  year={2025}
}
```
</details>

<details><summary><b>APA</b></summary>

Li, Y., Zheng, W., Zhang, Y., Sun, R., Zheng, Y., Chen, L., Zhou, J., & Lu, J. (2025). *Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning*. arXiv preprint arXiv:2512.15693. https://arxiv.org/abs/2512.15693
</details>

<details><summary><b>MLA</b></summary>

Li, Yifei, et al. "Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning." *arXiv preprint arXiv:2512.15693*, 2025, https://arxiv.org/abs/2512.15693.
</details>

<details><summary><b>IEEE</b></summary>

Y. Li et al., "Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning," *arXiv preprint arXiv:2512.15693*, 2025. [Online]. Available: https://arxiv.org/abs/2512.15693
</details>

<details><summary><b>Chicago</b></summary>

Li, Yifei, Wenzhao Zheng, Yanran Zhang, Runze Sun, Yu Zheng, Lei Chen, Jie Zhou, and Jiwen Lu. 2025. "Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning." *arXiv preprint arXiv:2512.15693*. https://arxiv.org/abs/2512.15693.
</details>


## Quick start

### Install & download weights

```bash
git clone https://github.com/JoeLeelyf/Skyra.git && cd Skyra
pip install -U vllm transformers qwen-vl-utils[decord]   # inference env (SFT uses LLaMA-Factory, RL uses verl)
hf download JoeLeelyf/Skyra-RL --local-dir checkpoints/Skyra-RL
```

### Run on a single video

```bash
cd eval/inference_end2end
# local mode: loads vLLM directly, no server
python infer.py --local --model_path ../../checkpoints/Skyra-RL --input /path/to/video.mp4
```

## Mass generation (batch inference)

Serve once, then send a whole folder:

```bash
cd eval/inference_end2end
CUDA_VISIBLE_DEVICES=0,1 TP_SIZE=2 PORT=8000 MODEL_PATH=../../checkpoints/Skyra-RL bash serve.sh   # terminal 1

python infer.py --server_url http://localhost:8000 --input /path/to/videos/ --output results.json  # terminal 2
```

Benchmark on ViF-Bench:

```bash
bash run_eval_vifbench.sh all        # both Skyra-SFT and Skyra-RL
```
