<div align="center">

# Depth Anything V2

**HKU / TikTok · Monocular depth estimation**

[![Category](https://img.shields.io/badge/Category-Image%20%2F%20Depth%20estimation-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2024--06--13-blue?style=for-the-badge)](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [![License](https://img.shields.io/badge/License-Small:%20Apache%202.0%20·%20Base%2FLarge:%20CC%20BY--NC%204.0-green?style=for-the-badge)](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [![arXiv](https://img.shields.io/badge/arXiv-2406.09414-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2406.09414)

</div>

---

## Release date

**2024-06-13 (paper) · 2024-06-18 / 2024-06-20 (weights)**

## Variants, hardware & speed

| Variant | Params | Weights (fp32) | Min VRAM (fp16, 518 px) | Min system RAM | Est. throughput RTX 4090 |
|---|---|---|---|---|---|
| `Depth-Anything-V2-Small-hf` | 24.8 M | 0.1 GB | ~1 GB | 4 GB | ~100 images/s |
| `Depth-Anything-V2-Base-hf` | 97.5 M | 0.4 GB | ~1.5 GB | 4 GB | ~50 images/s |
| `Depth-Anything-V2-Large-hf` | 335.3 M | 1.3 GB | ~2.5 GB | 6 GB | ~20 images/s |

> **Estimates, not benchmarks.** Parameter counts and any figure marked *official* come from the model's Hugging Face card or paper; everything else is a rough estimate for fp16 inference on one GPU and will vary with resolution, batch size and software version.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Depth-Anything-V2-Small-hf` | [depth-anything/Depth-Anything-V2-Small-hf](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) |
| `Depth-Anything-V2-Base-hf` | [depth-anything/Depth-Anything-V2-Base-hf](https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf) |
| `Depth-Anything-V2-Large-hf` | [depth-anything/Depth-Anything-V2-Large-hf](https://huggingface.co/depth-anything/Depth-Anything-V2-Large-hf) |

## Paper & citation

- **Depth Anything V2** : [arXiv:2406.09414](https://arxiv.org/abs/2406.09414) · [PDF](https://arxiv.org/pdf/2406.09414)

### Depth Anything V2

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{yang2024depthv2,
      title={Depth Anything V2}, 
      author={Lihe Yang and Bingyi Kang and Zilong Huang and Zhen Zhao and Xiaogang Xu and Jiashi Feng and Hengshuang Zhao},
      year={2024},
      eprint={2406.09414},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2406.09414}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Yang, L., Kang, B., Huang, Z., Zhao, Z., Xu, X., Feng, J., & Zhao, H. (2024). *Depth Anything V2*. arXiv preprint arXiv:2406.09414. https://arxiv.org/abs/2406.09414
</details>

<details><summary><b>MLA</b></summary>

Yang, Lihe, et al. "Depth Anything V2." *arXiv preprint arXiv:2406.09414*, 2024, https://arxiv.org/abs/2406.09414.
</details>

<details><summary><b>IEEE</b></summary>

L. Yang et al., "Depth Anything V2," *arXiv preprint arXiv:2406.09414*, 2024. [Online]. Available: https://arxiv.org/abs/2406.09414
</details>

<details><summary><b>Chicago</b></summary>

Yang, Lihe, Bingyi Kang, Zilong Huang, Zhen Zhao, Xiaogang Xu, Jiashi Feng, and Hengshuang Zhao. 2024. "Depth Anything V2." *arXiv preprint arXiv:2406.09414*. https://arxiv.org/abs/2406.09414.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers pillow huggingface_hub
hf download depth-anything/Depth-Anything-V2-Small-hf
```

### Run a single image

```python
from PIL import Image
from transformers import pipeline

pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=0)
result = pipe(Image.open("frame.jpg"))
result["depth"].save("frame_depth.png")          # PIL image; raw tensor in result["predicted_depth"]
```

## Mass generation (depth maps for a whole folder)

```python
import glob, os
from PIL import Image
from transformers import pipeline

pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=0)
paths = sorted(glob.glob("frames/**/*.jpg", recursive=True))
os.makedirs("depth", exist_ok=True)
for p, out in zip(paths, pipe((Image.open(p) for p in paths), batch_size=32)):
    out["depth"].save(os.path.join("depth", os.path.basename(p).rsplit(".", 1)[0] + ".png"))
```
