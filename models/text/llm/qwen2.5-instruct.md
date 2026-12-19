<div align="center">

# Qwen2.5-Instruct

**Alibaba Qwen · Text LLM**

[![Category](https://img.shields.io/badge/Category-Text%20%2F%20LLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2024--09--16-blue?style=for-the-badge)](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/collections/Qwen/qwen25-66e81a666513e518adb90d9e) [![arXiv](https://img.shields.io/badge/arXiv-2412.15115-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2412.15115)

</div>

---

## Release date

**2024-09-16 / 2024-09-17**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `Qwen2.5-0.5B-Instruct` | 0.49 B | 1.0 GB | ~3 GB | ~2 GB | 8 GB | ~2020 tok/s | ~1144 tok/s |
| `Qwen2.5-1.5B-Instruct` | 1.54 B | 3.1 GB | ~5 GB | ~3 GB | 8 GB | ~643 tok/s | ~364 tok/s |
| `Qwen2.5-3B-Instruct` | 3.09 B | 6.2 GB | ~9 GB | ~4 GB | 8 GB | ~320 tok/s | ~181 tok/s |
| `Qwen2.5-7B-Instruct` | 7.62 B | 15.2 GB | ~19 GB | ~7 GB | 9 GB | ~130 tok/s | ~74 tok/s |
| `Qwen2.5-14B-Instruct` | 14.77 B | 29.5 GB | ~34 GB | ~11 GB | 13 GB | ~67 tok/s | ~38 tok/s |
| `Qwen2.5-32B-Instruct` | 32.76 B | 65.5 GB | ~74 GB | ~22 GB | 24 GB | ~30 tok/s | ~17 tok/s |
| `Qwen2.5-72B-Instruct` | 72.71 B | 145.4 GB | ~162 GB | ~46 GB | 48 GB | needs > 24 GB tok/s | multi-GPU tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Qwen2.5-0.5B-Instruct` | [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) |
| `Qwen2.5-1.5B-Instruct` | [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) |
| `Qwen2.5-3B-Instruct` | [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) |
| `Qwen2.5-7B-Instruct` | [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) |
| `Qwen2.5-14B-Instruct` | [Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct) |
| `Qwen2.5-32B-Instruct` | [Qwen/Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct) |
| `Qwen2.5-72B-Instruct` | [Qwen/Qwen2.5-72B-Instruct](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct) |

Full collection: https://huggingface.co/collections/Qwen/qwen25-66e81a666513e518adb90d9e

## Paper & citation

- **Qwen2.5 Technical Report** : [arXiv:2412.15115](https://arxiv.org/abs/2412.15115) · [PDF](https://arxiv.org/pdf/2412.15115)

### Qwen2.5 Technical Report

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{qwen2025qwen25technicalreport,
      title={Qwen2.5 Technical Report}, 
      author={Qwen and An Yang and Baosong Yang and Beichen Zhang and Binyuan Hui and Bo Zheng and Bowen Yu and Chengyuan Li and Dayiheng Liu and Fei Huang and Haoran Wei and Huan Lin and Jian Yang and Jianhong Tu and Jianwei Zhang and Jianxin Yang and Jiaxi Yang and Jingren Zhou and Junyang Lin and Kai Dang and Keming Lu and Keqin Bao and Kexin Yang and Le Yu and Mei Li and Mingfeng Xue and Pei Zhang and Qin Zhu and Rui Men and Runji Lin and Tianhao Li and Tianyi Tang and Tingyu Xia and Xingzhang Ren and Xuancheng Ren and Yang Fan and Yang Su and Yichang Zhang and Yu Wan and Yuqiong Liu and Zeyu Cui and Zhenru Zhang and Zihan Qiu},
      year={2025},
      eprint={2412.15115},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2412.15115}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Qwen, Yang, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Li, C., Liu, D., Huang, F., Wei, H., Lin, H., Yang, J., Tu, J., Zhang, J., Yang, J., Yang, J., Zhou, J., Lin, J., ... Qiu, Z. (2025). *Qwen2.5 Technical Report*. arXiv preprint arXiv:2412.15115. https://arxiv.org/abs/2412.15115
</details>

<details><summary><b>MLA</b></summary>

Qwen, et al. "Qwen2.5 Technical Report." *arXiv preprint arXiv:2412.15115*, 2025, https://arxiv.org/abs/2412.15115.
</details>

<details><summary><b>IEEE</b></summary>

Qwen et al., "Qwen2.5 Technical Report," *arXiv preprint arXiv:2412.15115*, 2025. [Online]. Available: https://arxiv.org/abs/2412.15115
</details>

<details><summary><b>Chicago</b></summary>

Qwen et al. 2025. "Qwen2.5 Technical Report." *arXiv preprint arXiv:2412.15115*. https://arxiv.org/abs/2412.15115.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate huggingface_hub
hf download Qwen/Qwen2.5-14B-Instruct          # optional: pre-download the weights
```

### Run a single prompt

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "Qwen/Qwen2.5-14B-Instruct"
tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, torch_dtype=torch.bfloat16, device_map="auto")

# Too big for your GPU? Load in 4-bit instead (pip install bitsandbytes):
# from transformers import BitsAndBytesConfig
# model = AutoModelForCausalLM.from_pretrained(MODEL_ID, device_map="auto",
#     quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.bfloat16))

messages = [{"role": "user", "content": "Explain what a deepfake is in two sentences."}]
inputs = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt").to(model.device)
out = model.generate(inputs, max_new_tokens=256, do_sample=False)
print(tok.decode(out[0][inputs.shape[-1]:], skip_special_tokens=True))
```

## Mass generation

Input `prompts.jsonl` : one `{"id": ..., "prompt": ...}` per line. Output `results.jsonl`.

```bash
pip install -U vllm
```

```python
import json
from vllm import LLM, SamplingParams

MODEL_ID = "Qwen/Qwen2.5-14B-Instruct"
rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
llm = LLM(model=MODEL_ID, max_model_len=8192, tensor_parallel_size=1)  # raise TP for multi-GPU
params = SamplingParams(temperature=0.0, max_tokens=512)

conversations = [[{"role": "user", "content": r["prompt"]}] for r in rows]
outputs = llm.chat(conversations, params)          # vLLM batches everything internally

with open("results.jsonl", "w", encoding="utf-8") as f:
    for r, o in zip(rows, outputs):
        f.write(json.dumps({"id": r["id"], "output": o.outputs[0].text}) + "\n")
```
