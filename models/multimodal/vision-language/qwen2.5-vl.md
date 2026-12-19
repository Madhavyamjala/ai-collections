<div align="center">

# Qwen2.5-VL

**Alibaba Qwen · Vision-language model (image + video)**

[![Category](https://img.shields.io/badge/Category-Multimodal%20%2F%20VLM%20(image%20%2B%20video)-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2025--01--26-blue?style=for-the-badge)](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/collections/Qwen/qwen25-vl-6795ffac22b334a837c0f9a5) [![arXiv](https://img.shields.io/badge/arXiv-2502.13923-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2502.13923)

</div>

---

## Release date

**2025-01-26 (3B / 7B / 72B) · 2025-03-21 (32B)**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `Qwen2.5-VL-3B-Instruct` | 3.75 B | 7.5 GB | ~10 GB | ~4 GB | 8 GB | ~264 tok/s | ~150 tok/s |
| `Qwen2.5-VL-7B-Instruct` | 8.29 B | 16.6 GB | ~20 GB | ~7 GB | 9 GB | ~119 tok/s | ~68 tok/s |
| `Qwen2.5-VL-32B-Instruct` | 33.45 B | 66.9 GB | ~76 GB | ~22 GB | 25 GB | ~30 tok/s | ~17 tok/s |
| `Qwen2.5-VL-72B-Instruct` | 73.41 B | 146.8 GB | ~164 GB | ~46 GB | 49 GB | needs > 24 GB tok/s | multi-GPU tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

> Images and video add many tokens (a 16-frame video can be several thousand), so real VRAM use is higher than the table.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Qwen2.5-VL-3B-Instruct` | [Qwen/Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) |
| `Qwen2.5-VL-7B-Instruct` | [Qwen/Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct) |
| `Qwen2.5-VL-32B-Instruct` | [Qwen/Qwen2.5-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct) |
| `Qwen2.5-VL-72B-Instruct` | [Qwen/Qwen2.5-VL-72B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct) |

Full collection: https://huggingface.co/collections/Qwen/qwen25-vl-6795ffac22b334a837c0f9a5

## Paper & citation

- **Qwen2.5-VL Technical Report** : [arXiv:2502.13923](https://arxiv.org/abs/2502.13923) · [PDF](https://arxiv.org/pdf/2502.13923)

### Qwen2.5-VL Technical Report

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{bai2025qwen25vltechnicalreport,
      title={Qwen2.5-VL Technical Report}, 
      author={Shuai Bai and Keqin Chen and Xuejing Liu and Jialin Wang and Wenbin Ge and Sibo Song and Kai Dang and Peng Wang and Shijie Wang and Jun Tang and Humen Zhong and Yuanzhi Zhu and Mingkun Yang and Zhaohai Li and Jianqiang Wan and Pengfei Wang and Wei Ding and Zheren Fu and Yiheng Xu and Jiabo Ye and Xi Zhang and Tianbao Xie and Zesen Cheng and Hang Zhang and Zhibo Yang and Haiyang Xu and Junyang Lin},
      year={2025},
      eprint={2502.13923},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2502.13923}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Bai, S., Chen, K., Liu, X., Wang, J., Ge, W., Song, S., Dang, K., Wang, P., Wang, S., Tang, J., Zhong, H., Zhu, Y., Yang, M., Li, Z., Wan, J., Wang, P., Ding, W., Fu, Z., Xu, Y., ... Lin, J. (2025). *Qwen2.5-VL Technical Report*. arXiv preprint arXiv:2502.13923. https://arxiv.org/abs/2502.13923
</details>

<details><summary><b>MLA</b></summary>

Bai, Shuai, et al. "Qwen2.5-VL Technical Report." *arXiv preprint arXiv:2502.13923*, 2025, https://arxiv.org/abs/2502.13923.
</details>

<details><summary><b>IEEE</b></summary>

S. Bai et al., "Qwen2.5-VL Technical Report," *arXiv preprint arXiv:2502.13923*, 2025. [Online]. Available: https://arxiv.org/abs/2502.13923
</details>

<details><summary><b>Chicago</b></summary>

Bai, Shuai et al. 2025. "Qwen2.5-VL Technical Report." *arXiv preprint arXiv:2502.13923*. https://arxiv.org/abs/2502.13923.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate qwen-vl-utils[decord] huggingface_hub
hf download Qwen/Qwen2.5-VL-7B-Instruct
```

### Run a single prompt (image or video)

```python
import torch
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
from qwen_vl_utils import process_vision_info

MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"
model = Qwen2_5_VLForConditionalGeneration.from_pretrained(MODEL_ID, torch_dtype=torch.bfloat16, device_map="auto")
processor = AutoProcessor.from_pretrained(MODEL_ID)

messages = [{"role": "user", "content": [
    {"type": "video", "video": "file:///path/to/clip.mp4", "fps": 1.0},   # or {"type": "image", "image": "photo.jpg"}
    {"type": "text", "text": "Is this video real or AI-generated? Explain the visual evidence."},
]}]
text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
images, videos = process_vision_info(messages)
inputs = processor(text=[text], images=images, videos=videos, padding=True, return_tensors="pt").to(model.device)
out = model.generate(**inputs, max_new_tokens=256)
print(processor.batch_decode(out[:, inputs.input_ids.shape[1]:], skip_special_tokens=True)[0])
```

## Mass generation

Input `prompts.jsonl` : one `{"id": ..., "image": "path.jpg", "prompt": ...}` per line.

```bash
pip install -U vllm qwen-vl-utils
```

```python
import json
from PIL import Image
from transformers import AutoProcessor
from vllm import LLM, SamplingParams

MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"
processor = AutoProcessor.from_pretrained(MODEL_ID)
llm = LLM(model=MODEL_ID, max_model_len=8192, limit_mm_per_prompt={"image": 1})
params = SamplingParams(temperature=0.0, max_tokens=512)

rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
requests = []
for r in rows:
    msg = [{"role": "user", "content": [{"type": "image"}, {"type": "text", "text": r["prompt"]}]}]
    prompt = processor.apply_chat_template(msg, tokenize=False, add_generation_prompt=True)
    requests.append({"prompt": prompt, "multi_modal_data": {"image": Image.open(r["image"]).convert("RGB")}})

outputs = llm.generate(requests, params)
with open("results.jsonl", "w", encoding="utf-8") as f:
    for r, o in zip(rows, outputs):
        f.write(json.dumps({"id": r["id"], "output": o.outputs[0].text}) + "\n")
```
