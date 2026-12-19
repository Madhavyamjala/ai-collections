<div align="center">

# Wan2.1

**Alibaba Wan · Text/image-to-video diffusion**

[![Category](https://img.shields.io/badge/Category-Video%20%2F%20TTV%20%2B%20ITV-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2025--02--25-blue?style=for-the-badge)](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) [![arXiv](https://img.shields.io/badge/arXiv-2503.20314-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2503.20314)

</div>

---

## Release date

**2025-02-25 (open-sourced) · Diffusers weights 2025-03-01**

## Variants, hardware & speed

| Variant | Params (DiT) | Min VRAM | Min system RAM | Est. speed (5 s, 480P, 50 steps) |
|---|---|---|---|---|
| `Wan2.1-T2V-1.3B-Diffusers` | 1.42 B | ~8.2 GB with CPU offload (official figure) | 32 GB | ~4 min on RTX 4090 (official figure) |
| `Wan2.1-T2V-14B-Diffusers` | 14.29 B | ~24 GB with offload · ~40 GB+ without | 64 GB | tens of minutes on one GPU (est.); multi-GPU recommended |
| `Wan2.1-I2V-14B-480P-Diffusers` | 16.40 B | ~24 GB with offload · ~40 GB+ without | 64 GB | tens of minutes on one GPU (est.) |

> **Estimates, not benchmarks.** Parameter counts and any figure marked *official* come from the model's Hugging Face card or paper; everything else is a rough estimate for fp16 inference on one GPU and will vary with resolution, batch size and software version.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Wan2.1-T2V-1.3B-Diffusers` | [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) |
| `Wan2.1-T2V-14B-Diffusers` | [Wan-AI/Wan2.1-T2V-14B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers) |
| `Wan2.1-I2V-14B-480P-Diffusers` | [Wan-AI/Wan2.1-I2V-14B-480P-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P-Diffusers) |

## Paper & citation

- **Wan: Open and Advanced Large-Scale Video Generative Models** : [arXiv:2503.20314](https://arxiv.org/abs/2503.20314) · [PDF](https://arxiv.org/pdf/2503.20314)

### Wan: Open and Advanced Large-Scale Video Generative Models

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{wan2025wanopenadvancedlargescale,
      title={Wan: Open and Advanced Large-Scale Video Generative Models}, 
      author={Team Wan and Ang Wang and Baole Ai and Bin Wen and Chaojie Mao and Chen-Wei Xie and Di Chen and Feiwu Yu and Haiming Zhao and Jianxiao Yang and Jianyuan Zeng and Jiayu Wang and Jingfeng Zhang and Jingren Zhou and Jinkai Wang and Jixuan Chen and Kai Zhu and Kang Zhao and Keyu Yan and Lianghua Huang and Mengyang Feng and Ningyi Zhang and Pandeng Li and Pingyu Wu and Ruihang Chu and Ruili Feng and Shiwei Zhang and Siyang Sun and Tao Fang and Tianxing Wang and Tianyi Gui and Tingyu Weng and Tong Shen and Wei Lin and Wei Wang and Wei Wang and Wenmeng Zhou and Wente Wang and Wenting Shen and Wenyuan Yu and Xianzhong Shi and Xiaoming Huang and Xin Xu and Yan Kou and Yangyu Lv and Yifei Li and Yijing Liu and Yiming Wang and Yingya Zhang and Yitong Huang and Yong Li and You Wu and Yu Liu and Yulin Pan and Yun Zheng and Yuntao Hong and Yupeng Shi and Yutong Feng and Zeyinzi Jiang and Zhen Han and Zhi-Fan Wu and Ziyu Liu},
      year={2025},
      eprint={2503.20314},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2503.20314}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Team Wan, Wang, A., Ai, B., Wen, B., Mao, C., Xie, C. W., Chen, D., Yu, F., Zhao, H., Yang, J., Zeng, J., Wang, J., Zhang, J., Zhou, J., Wang, J., Chen, J., Zhu, K., Zhao, K., Yan, K., ... Liu, Z. (2025). *Wan: Open and Advanced Large-Scale Video Generative Models*. arXiv preprint arXiv:2503.20314. https://arxiv.org/abs/2503.20314
</details>

<details><summary><b>MLA</b></summary>

Team Wan, et al. "Wan: Open and Advanced Large-Scale Video Generative Models." *arXiv preprint arXiv:2503.20314*, 2025, https://arxiv.org/abs/2503.20314.
</details>

<details><summary><b>IEEE</b></summary>

Team Wan et al., "Wan: Open and Advanced Large-Scale Video Generative Models," *arXiv preprint arXiv:2503.20314*, 2025. [Online]. Available: https://arxiv.org/abs/2503.20314
</details>

<details><summary><b>Chicago</b></summary>

Team Wan et al. 2025. "Wan: Open and Advanced Large-Scale Video Generative Models." *arXiv preprint arXiv:2503.20314*. https://arxiv.org/abs/2503.20314.
</details>

## Quick start

### Install

```bash
pip install -U torch diffusers transformers accelerate ftfy imageio imageio-ffmpeg huggingface_hub
hf download Wan-AI/Wan2.1-T2V-1.3B-Diffusers
```

### Generate one video from a prompt

```python
import torch
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.utils import export_to_video

MODEL_ID = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
vae = AutoencoderKLWan.from_pretrained(MODEL_ID, subfolder="vae", torch_dtype=torch.float32)
pipe = WanPipeline.from_pretrained(MODEL_ID, vae=vae, torch_dtype=torch.bfloat16)
pipe.enable_model_cpu_offload()                 # lets it fit on a single consumer GPU

frames = pipe(
    prompt="A cat walks on the grass, realistic style.",
    negative_prompt="blurry, low quality, distorted",
    height=480, width=832, num_frames=81, guidance_scale=5.0,
).frames[0]
export_to_video(frames, "output.mp4", fps=15)
```

## Mass generation

Input `prompts.jsonl` : `{"id": ..., "prompt": ...}` per line. One MP4 per prompt, fixed seeds for reproducibility.

```python
import json, os, torch
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.utils import export_to_video

MODEL_ID = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
vae = AutoencoderKLWan.from_pretrained(MODEL_ID, subfolder="vae", torch_dtype=torch.float32)
pipe = WanPipeline.from_pretrained(MODEL_ID, vae=vae, torch_dtype=torch.bfloat16).to("cuda")

os.makedirs("videos", exist_ok=True)
for r in map(json.loads, open("prompts.jsonl", encoding="utf-8")):
    out = f"videos/{r['id']}.mp4"
    if os.path.exists(out):
        continue                                   # resumable
    g = torch.Generator("cuda").manual_seed(int(r.get("seed", 0)))
    frames = pipe(prompt=r["prompt"], negative_prompt="blurry, low quality, distorted",
                  height=480, width=832, num_frames=81, guidance_scale=5.0, generator=g).frames[0]
    export_to_video(frames, out, fps=15)
```
