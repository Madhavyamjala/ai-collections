<div align="center">

# CLIP

**OpenAI · Image-text contrastive encoder**

[![Category](https://img.shields.io/badge/Category-Image%20%2F%20Image--text%20encoder-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2021--01--05-blue?style=for-the-badge)](https://huggingface.co/openai/clip-vit-base-patch32) [![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://github.com/openai/CLIP/blob/main/LICENSE) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/openai/clip-vit-base-patch32) [![arXiv](https://img.shields.io/badge/arXiv-2103.00020-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2103.00020)

</div>

---

## Release date

**2021-01-05 (announced) · Hugging Face weights 2022-03-02**

## Variants, hardware & speed

| Variant | Params | Weights (fp32) | Min VRAM (fp16 inference) | Min system RAM | Est. throughput RTX 4090 (fp16, batch 256) |
|---|---|---|---|---|---|
| `clip-vit-base-patch32` | 0.15 B | 0.6 GB | ~1 GB | 4 GB | ~3,000 images/s |
| `clip-vit-base-patch16` | 0.15 B | 0.6 GB | ~1.5 GB | 4 GB | ~1,000 images/s |
| `clip-vit-large-patch14` | 0.43 B | 1.7 GB | ~2 GB | 6 GB | ~300 images/s |
| `clip-vit-large-patch14-336` | 0.43 B | 1.7 GB | ~3 GB | 6 GB | ~130 images/s |

> **Estimates, not benchmarks.** Parameter counts and any figure marked *official* come from the model's Hugging Face card or paper; everything else is a rough estimate for fp16 inference on one GPU and will vary with resolution, batch size and software version.

## Official weights

| Variant | Hugging Face |
|---|---|
| `clip-vit-base-patch32` | [openai/clip-vit-base-patch32](https://huggingface.co/openai/clip-vit-base-patch32) |
| `clip-vit-base-patch16` | [openai/clip-vit-base-patch16](https://huggingface.co/openai/clip-vit-base-patch16) |
| `clip-vit-large-patch14` | [openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14) |
| `clip-vit-large-patch14-336` | [openai/clip-vit-large-patch14-336](https://huggingface.co/openai/clip-vit-large-patch14-336) |

## Paper & citation

- **Learning Transferable Visual Models From Natural Language Supervision** : [arXiv:2103.00020](https://arxiv.org/abs/2103.00020) · [PDF](https://arxiv.org/pdf/2103.00020)

### Learning Transferable Visual Models From Natural Language Supervision

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{radford2021learningtransferablevisualmodels,
      title={Learning Transferable Visual Models From Natural Language Supervision}, 
      author={Alec Radford and Jong Wook Kim and Chris Hallacy and Aditya Ramesh and Gabriel Goh and Sandhini Agarwal and Girish Sastry and Amanda Askell and Pamela Mishkin and Jack Clark and Gretchen Krueger and Ilya Sutskever},
      year={2021},
      eprint={2103.00020},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2103.00020}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., & Sutskever, I. (2021). *Learning Transferable Visual Models From Natural Language Supervision*. arXiv preprint arXiv:2103.00020. https://arxiv.org/abs/2103.00020
</details>

<details><summary><b>MLA</b></summary>

Radford, Alec, et al. "Learning Transferable Visual Models From Natural Language Supervision." *arXiv preprint arXiv:2103.00020*, 2021, https://arxiv.org/abs/2103.00020.
</details>

<details><summary><b>IEEE</b></summary>

A. Radford et al., "Learning Transferable Visual Models From Natural Language Supervision," *arXiv preprint arXiv:2103.00020*, 2021. [Online]. Available: https://arxiv.org/abs/2103.00020
</details>

<details><summary><b>Chicago</b></summary>

Radford, Alec et al. 2021. "Learning Transferable Visual Models From Natural Language Supervision." *arXiv preprint arXiv:2103.00020*. https://arxiv.org/abs/2103.00020.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers pillow huggingface_hub
hf download openai/clip-vit-base-patch16
```

### Run a single prompt (zero-shot image classification)

```python
import torch
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

MODEL_ID = "openai/clip-vit-base-patch16"
model = CLIPModel.from_pretrained(MODEL_ID).eval().to("cuda")
processor = CLIPProcessor.from_pretrained(MODEL_ID)

image = Image.open("frame.jpg").convert("RGB")
labels = ["a real photograph", "an AI-generated image"]
inputs = processor(text=labels, images=image, return_tensors="pt", padding=True).to("cuda")
with torch.no_grad():
    probs = model(**inputs).logits_per_image.softmax(dim=-1)[0]
print(dict(zip(labels, probs.tolist())))
```

## Mass generation (batch image embeddings for a whole folder)

```python
import glob, torch
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

MODEL_ID = "openai/clip-vit-base-patch16"
model = CLIPModel.from_pretrained(MODEL_ID, torch_dtype=torch.float16).eval().to("cuda")
processor = CLIPProcessor.from_pretrained(MODEL_ID)

paths = sorted(glob.glob("frames/**/*.jpg", recursive=True))
feats = []
for i in range(0, len(paths), 256):
    imgs = [Image.open(p).convert("RGB") for p in paths[i:i + 256]]
    px = processor(images=imgs, return_tensors="pt")["pixel_values"].to("cuda", torch.float16)
    with torch.no_grad():
        e = model.get_image_features(pixel_values=px)
    feats.append(torch.nn.functional.normalize(e, dim=-1).cpu())
torch.save({"paths": paths, "features": torch.cat(feats)}, "clip_features.pt")
```
