<div align="center">

# Mistral-7B-Instruct-v0.3

**Mistral AI · Text LLM**

[![Category](https://img.shields.io/badge/Category-Text%20%2F%20LLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2024--05--22-blue?style=for-the-badge)](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://www.apache.org/licenses/LICENSE-2.0) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) [![arXiv](https://img.shields.io/badge/arXiv-2310.06825-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2310.06825)

</div>

---

## Release date

**2024-05-22 (v0.3 weights) · original Mistral 7B paper 2023-10-10**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `Mistral-7B-Instruct-v0.3` | 7.25 B | 14.5 GB | ~18 GB | ~6 GB | 9 GB | ~137 tok/s | ~77 tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Mistral-7B-Instruct-v0.3` | [mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) |

## Paper & citation

- **Mistral 7B** : [arXiv:2310.06825](https://arxiv.org/abs/2310.06825) · [PDF](https://arxiv.org/pdf/2310.06825)

### Mistral 7B

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{jiang2023mistral7b,
      title={Mistral 7B}, 
      author={Albert Q. Jiang and Alexandre Sablayrolles and Arthur Mensch and Chris Bamford and Devendra Singh Chaplot and Diego de las Casas and Florian Bressand and Gianna Lengyel and Guillaume Lample and Lucile Saulnier and Lélio Renard Lavaud and Marie-Anne Lachaux and Pierre Stock and Teven Le Scao and Thibaut Lavril and Thomas Wang and Timothée Lacroix and William El Sayed},
      year={2023},
      eprint={2310.06825},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2310.06825}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Jiang, A. Q., Sablayrolles, A., Mensch, A., Bamford, C., Chaplot, D. S., Casas, D. d. l., Bressand, F., Lengyel, G., Lample, G., Saulnier, L., Lavaud, L. R., Lachaux, M. A., Stock, P., Scao, T. L., Lavril, T., Wang, T., Lacroix, T., & Sayed, W. E. (2023). *Mistral 7B*. arXiv preprint arXiv:2310.06825. https://arxiv.org/abs/2310.06825
</details>

<details><summary><b>MLA</b></summary>

Jiang, Albert Q., et al. "Mistral 7B." *arXiv preprint arXiv:2310.06825*, 2023, https://arxiv.org/abs/2310.06825.
</details>

<details><summary><b>IEEE</b></summary>

A. Q. Jiang et al., "Mistral 7B," *arXiv preprint arXiv:2310.06825*, 2023. [Online]. Available: https://arxiv.org/abs/2310.06825
</details>

<details><summary><b>Chicago</b></summary>

Jiang, Albert Q. et al. 2023. "Mistral 7B." *arXiv preprint arXiv:2310.06825*. https://arxiv.org/abs/2310.06825.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate huggingface_hub
hf download mistralai/Mistral-7B-Instruct-v0.3          # optional: pre-download the weights
```

### Run a single prompt

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "mistralai/Mistral-7B-Instruct-v0.3"
tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, torch_dtype=torch.bfloat16, device_map="auto")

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

MODEL_ID = "mistralai/Mistral-7B-Instruct-v0.3"
rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
llm = LLM(model=MODEL_ID, max_model_len=8192, tensor_parallel_size=1)  # raise TP for multi-GPU
params = SamplingParams(temperature=0.0, max_tokens=512)

conversations = [[{"role": "user", "content": r["prompt"]}] for r in rows]
outputs = llm.chat(conversations, params)          # vLLM batches everything internally

with open("results.jsonl", "w", encoding="utf-8") as f:
    for r, o in zip(rows, outputs):
        f.write(json.dumps({"id": r["id"], "output": o.outputs[0].text}) + "\n")
```
