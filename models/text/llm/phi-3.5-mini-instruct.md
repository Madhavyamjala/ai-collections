<div align="center">

# Phi-3.5-mini-instruct

**Microsoft · Text LLM**

[![Category](https://img.shields.io/badge/Category-Text%20%2F%20LLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2024--08--16-blue?style=for-the-badge)](https://huggingface.co/microsoft/Phi-3.5-mini-instruct) [![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://huggingface.co/microsoft/Phi-3.5-mini-instruct/blob/main/LICENSE) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/microsoft/Phi-3.5-mini-instruct) [![arXiv](https://img.shields.io/badge/arXiv-2404.14219-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2404.14219)

</div>

---

## Release date

**2024-08-16**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `Phi-3.5-mini-instruct` | 3.82 B | 7.6 GB | ~10 GB | ~4 GB | 8 GB | ~259 tok/s | ~147 tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

## Official weights

| Variant | Hugging Face |
|---|---|
| `Phi-3.5-mini-instruct` | [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct) |

## Paper & citation

- **Phi-3 Technical Report (covers Phi-3.5)** : [arXiv:2404.14219](https://arxiv.org/abs/2404.14219) · [PDF](https://arxiv.org/pdf/2404.14219)

### Phi-3 Technical Report (covers Phi-3.5)

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{abdin2024phi3technicalreporthighly,
      title={Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone}, 
      author={Marah Abdin and Jyoti Aneja and Hany Awadalla and Ahmed Awadallah and Ammar Ahmad Awan and Nguyen Bach and Amit Bahree and Arash Bakhtiari and Jianmin Bao and Harkirat Behl and Alon Benhaim and Misha Bilenko and Johan Bjorck and Sébastien Bubeck and Martin Cai and Qin Cai and Vishrav Chaudhary and Dong Chen and Dongdong Chen and Weizhu Chen and Yen-Chun Chen and Yi-Ling Chen and Hao Cheng and Parul Chopra and Xiyang Dai and Matthew Dixon and Ronen Eldan and Victor Fragoso and Jianfeng Gao and Mei Gao and Min Gao and Amit Garg and Allie Del Giorno and Abhishek Goswami and Suriya Gunasekar and Emman Haider and Junheng Hao and Russell J. Hewett and Wenxiang Hu and Jamie Huynh and Dan Iter and Sam Ade Jacobs and Mojan Javaheripi and Xin Jin and Nikos Karampatziakis and Piero Kauffmann and Mahoud Khademi and Dongwoo Kim and Young Jin Kim and Lev Kurilenko and James R. Lee and Yin Tat Lee and Yuanzhi Li and Yunsheng Li and Chen Liang and Lars Liden and Xihui Lin and Zeqi Lin and Ce Liu and Liyuan Liu and Mengchen Liu and Weishung Liu and Xiaodong Liu and Chong Luo and Piyush Madan and Ali Mahmoudzadeh and David Majercak and Matt Mazzola and Caio César Teodoro Mendes and Arindam Mitra and Hardik Modi and Anh Nguyen and Brandon Norick and Barun Patra and Daniel Perez-Becker and Thomas Portet and Reid Pryzant and Heyang Qin and Marko Radmilac and Liliang Ren and Gustavo de Rosa and Corby Rosset and Sambudha Roy and Olatunji Ruwase and Olli Saarikivi and Amin Saied and Adil Salim and Michael Santacroce and Shital Shah and Ning Shang and Hiteshi Sharma and Yelong Shen and Swadheen Shukla and Xia Song and Masahiro Tanaka and Andrea Tupini and Praneetha Vaddamanu and Chunyu Wang and Guanhua Wang and Lijuan Wang and Shuohang Wang and Xin Wang and Yu Wang and Rachel Ward and Wen Wen and Philipp Witte and Haiping Wu and Xiaoxia Wu and Michael Wyatt and Bin Xiao and Can Xu and Jiahang Xu and Weijian Xu and Jilong Xue and Sonali Yadav and Fan Yang and Jianwei Yang and Yifan Yang and Ziyi Yang and Donghan Yu and Lu Yuan and Chenruidong Zhang and Cyril Zhang and Jianwen Zhang and Li Lyna Zhang and Yi Zhang and Yue Zhang and Yunan Zhang and Xiren Zhou},
      year={2024},
      eprint={2404.14219},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2404.14219}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Abdin, M., Aneja, J., Awadalla, H., Awadallah, A., Awan, A. A., Bach, N., Bahree, A., Bakhtiari, A., Bao, J., Behl, H., Benhaim, A., Bilenko, M., Bjorck, J., Bubeck, S., Cai, M., Cai, Q., Chaudhary, V., Chen, D., Chen, D., ... Zhou, X. (2024). *Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone*. arXiv preprint arXiv:2404.14219. https://arxiv.org/abs/2404.14219
</details>

<details><summary><b>MLA</b></summary>

Abdin, Marah, et al. "Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone." *arXiv preprint arXiv:2404.14219*, 2024, https://arxiv.org/abs/2404.14219.
</details>

<details><summary><b>IEEE</b></summary>

M. Abdin et al., "Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone," *arXiv preprint arXiv:2404.14219*, 2024. [Online]. Available: https://arxiv.org/abs/2404.14219
</details>

<details><summary><b>Chicago</b></summary>

Abdin, Marah et al. 2024. "Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone." *arXiv preprint arXiv:2404.14219*. https://arxiv.org/abs/2404.14219.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate huggingface_hub
hf download microsoft/Phi-3.5-mini-instruct          # optional: pre-download the weights
```

### Run a single prompt

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "microsoft/Phi-3.5-mini-instruct"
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

MODEL_ID = "microsoft/Phi-3.5-mini-instruct"
rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
llm = LLM(model=MODEL_ID, max_model_len=8192, tensor_parallel_size=1)  # raise TP for multi-GPU
params = SamplingParams(temperature=0.0, max_tokens=512)

conversations = [[{"role": "user", "content": r["prompt"]}] for r in rows]
outputs = llm.chat(conversations, params)          # vLLM batches everything internally

with open("results.jsonl", "w", encoding="utf-8") as f:
    for r, o in zip(rows, outputs):
        f.write(json.dumps({"id": r["id"], "output": o.outputs[0].text}) + "\n")
```
