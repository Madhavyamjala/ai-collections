<div align="center">

# Mistral-Small-24B-Instruct-2501 (Mistral Small 3)

**Mistral AI · Text LLM**

[![Category](https://img.shields.io/badge/Category-Text%20%2F%20LLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2025--01--28-blue?style=for-the-badge)](https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://www.apache.org/licenses/LICENSE-2.0) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501)

</div>

---

## Release date

**2025-01-28 (weights on Hugging Face)**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `Mistral-Small-24B-Instruct-2501` | 23.57 B | 47.1 GB | ~54 GB | ~16 GB | 19 GB | ~42 tok/s | ~24 tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Mistral-Small-24B-Instruct-2501` | [mistralai/Mistral-Small-24B-Instruct-2501](https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501) |

## Paper & citation

No technical paper was published. The official reference is the release post: [Mistral Small 3 announcement](https://mistral.ai/news/mistral-small-3).

### Mistral Small 3

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{mistral2025small3,
  title        = {Mistral Small 3},
  author       = {{Mistral AI}},
  year         = {2025},
  howpublished = {\url{https://mistral.ai/news/mistral-small-3}},
  note         = {Model release announcement}
}
```
</details>

<details><summary><b>APA</b></summary>

AI, M. (2025). *Mistral Small 3*. Technical report. https://mistral.ai/news/mistral-small-3
</details>

<details><summary><b>MLA</b></summary>

AI, Mistral "Mistral Small 3." *Technical report*, 2025, https://mistral.ai/news/mistral-small-3.
</details>

<details><summary><b>IEEE</b></summary>

M. AI, "Mistral Small 3," *Technical report*, 2025. [Online]. Available: https://mistral.ai/news/mistral-small-3
</details>

<details><summary><b>Chicago</b></summary>

AI, Mistral. 2025. "Mistral Small 3." *Technical report*. https://mistral.ai/news/mistral-small-3.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate huggingface_hub
hf download mistralai/Mistral-Small-24B-Instruct-2501          # optional: pre-download the weights
```

### Run a single prompt

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "mistralai/Mistral-Small-24B-Instruct-2501"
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

MODEL_ID = "mistralai/Mistral-Small-24B-Instruct-2501"
rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
llm = LLM(model=MODEL_ID, max_model_len=8192, tensor_parallel_size=1)  # raise TP for multi-GPU
params = SamplingParams(temperature=0.0, max_tokens=512)

conversations = [[{"role": "user", "content": r["prompt"]}] for r in rows]
outputs = llm.chat(conversations, params)          # vLLM batches everything internally

with open("results.jsonl", "w", encoding="utf-8") as f:
    for r, o in zip(rows, outputs):
        f.write(json.dumps({"id": r["id"], "output": o.outputs[0].text}) + "\n")
```
