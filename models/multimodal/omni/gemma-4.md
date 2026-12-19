<div align="center">

# Gemma 4

**Google DeepMind · Multimodal LLM (text, image, audio)**

[![Category](https://img.shields.io/badge/Category-Multimodal%20%2F%20Omni%20(text%20%2B%20image%20%2B%20audio)-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2026--03--02-blue?style=for-the-badge)](https://huggingface.co/google/gemma-4-E2B-it) [![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)](https://ai.google.dev/gemma/docs/gemma_4_license) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/google/gemma-4-E2B-it) [![arXiv](https://img.shields.io/badge/arXiv-2607.02770-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2607.02770)

</div>

---

## Release date

**2026-03-02 (E2B, E4B) · 2026-03-11 (26B-A4B, 31B) · 2026-05-23 (12B)**

## Variants, hardware & speed

| Variant | Params | Weights (bf16) | Min VRAM (bf16) | Min VRAM (4-bit) | Min system RAM | Est. speed RTX 4090 (4-bit) | Est. speed A100 80 GB (bf16) |
|---|---|---|---|---|---|---|---|
| `gemma-4-E2B-it` | 5.12 B | 10.2 GB | ~13 GB | ~5 GB | 8 GB | ~495 tok/s | ~280 tok/s |
| `gemma-4-E4B-it` | 8.00 B | 16.0 GB | ~20 GB | ~7 GB | 9 GB | ~248 tok/s | ~140 tok/s |
| `gemma-4-12B-it` | 11.96 B | 23.9 GB | ~28 GB | ~9 GB | 12 GB | ~83 tok/s | ~47 tok/s |
| `gemma-4-26B-A4B-it (MoE)` | 25.81 B | 51.6 GB | ~59 GB | ~17 GB | 20 GB | ~248 tok/s | ~140 tok/s |
| `gemma-4-31B-it` | 31.27 B | 62.5 GB | ~71 GB | ~21 GB | 23 GB | ~32 tok/s | ~18 tok/s |

> **How these numbers are estimated (not benchmarks).** Parameter counts are exact (read from the official safetensors index on Hugging Face). VRAM = weights × 1.1 + 1.5 GB for a short (≈4k-token) context; 4-bit ≈ 0.6 GB per billion params + 1.5 GB. System RAM is the minimum to load 4-bit/GGUF weights. Decode speed is single-stream and memory-bandwidth bound: ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s, A100 80 GB = 2039 GB/s). Long contexts, images/video and batching change all of these. Batched serving with vLLM gives far higher *total* throughput.

> E2B / E4B counts include per-layer embeddings; only ~2B / ~4B are *effective* params, and the 26B-A4B MoE activates ~4B per token, so their speed estimates use those figures.

## Official weights

| Variant | Hugging Face |
|---|---|
| `gemma-4-E2B-it` | [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) |
| `gemma-4-E4B-it` | [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) |
| `gemma-4-12B-it` | [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) |
| `gemma-4-26B-A4B-it` | [google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) |
| `gemma-4-31B-it` | [google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) |
| `gemma-4-12B-it-qat-q4_0-gguf` | [google/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf) |

## Paper & citation

- **Gemma 4 Technical Report** : [arXiv:2607.02770](https://arxiv.org/abs/2607.02770) · [PDF](https://arxiv.org/pdf/2607.02770)

### Gemma 4 Technical Report

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{gemmateam2026gemma4technicalreport,
      title={Gemma 4 Technical Report}, 
      author={Gemma Team and Sherif El Abd and Vaibhav Aggarwal and Robin Algayres and Alek Andreev and Olivier Bachem and Ian Ballantyne and Cormac Brick and Victor Cărbune and Michelle Casbon and Mayank Chaturvedi and Aditya Chawla and Victor Cotruta and Alice Coucke and Phil Culliton and Robert Dadashi and Lucas Dixon and Mohamed Elhawaty and Utku Evci and Clément Farabet and Johan Ferret and Filippo Galgani and Sertan Girgin and Jean-Bastien Grill and Maarten Grootendorst and Jiaxian Guo and Cassidy Hardin and Yanzhang He and Steven M. Hernandez and Omri Homburger and Léonard Hussenot and Juyeong Ji and Armand Joulin and Aishwarya Kamath and Parnian Kassraie and Olivier Lacombe and Preethi Lahoti and Gaël Liu and Gus Martins and Luciano Martins and Tatiana Matejovicova and Ramona Merhej and Nikola Momchev and Sneha Mondal and Ryan Mullins and Sindhu Raghuram Panyam and Shreya Pathak and Sarah Perrin and André Susano Pinto and Etienne Pot and Angéline Pouget and Alexandre Ramé and Sabela Ramos and Douglas Reid and David Rim and Morgane Rivière and Karsten Roth and Louis Rouillard and Omar Sanseviero and Pier Giuseppe Sessa and Shane Settle and Danila Sinopalnikov and Sara Smoot and Piotr Stanczyk and Andreas Steiner and Lawrence Stewart and Ilya Tolstikhin and Michael Tschannen and Anton Tsitsulin and Nino Vieillard and Renjie Wu and Pingmei Xu and Haichuan Yang and Edouard Yvinec and Biao Zhang and Li Zhang and Joe Zou and Nicolas Aagnes and Abdelrahman Abdelhamed and Jakub Adamek and Shivani Agrawal and Shubham Agrawal and Ibrahim Alabdulmohsin and Jean Baptiste Alayrac and Uri Alon and Chandramouli Amarnath and Ankesh Anand and Chrysovalantis Anastasiou and Setareh Ariafar and François-Xavier Aubet and Kyriakos Axiotis and Federico Barbero and Joelle Barral and Alexei Bendebury and Urs Bergmann and Stanley Bileschi and Kat Black and Mathieu Blondel and Sebastian Borgeaud and Arthur Bražinskas and Ryan Burnell and Robert Busa-Fekete and Mu Cai and Daniele Calandriello and Glenn Cameron and Charlotte Caucheteux and Rahma Chaabouni and Garima Chadha and Jetha Chan and Blake Jianhang Chen and Jesse Chen and Lin Chen and Xu Chen and Derek Cheng and Tzu-hsiang Chien and Nikolai Chinaev and Yi Chou and Zhaohui Chu and Benjamin Coleman and Pooja Consul and Sam Conway-Rahman and Scott Crowell and Dylan Cutler and Vivek Dani and Samira Daruki and Anil Das and Daniel Deutsch and Nishanth Dikkala and Li Ding and Qiuhan Ding and Shenil Dodhia and Konstantin Donhauser and Tulsee Doshi and Anca Dragan and Alex Druinsky and Sahil Dua and Zoltan Egyed and Danielle Eisenbud and Daniel Eppens and Cindy Fan and Bahare Fatemi and Yassir Fathullah and Vlad Feinberg and Milen Ferev and Sebastian Flennerhag and Takumi Fujimoto and João Gabriel Oliveira and Isaac Galatzer-Levy and João Gante and Simon Geisler and Soham Ghosal and Antonious M. Girgis and Tamara von Glehn and Alec Go and Alhaad Gokhale and Alex Grills and Yiming Gu and Mayank Gupta and Pramod Gupta and Guru Guruganesh and Raia Hadsell and Hamza Harkous and Jitendra Harlalka and Demis Hassabis and Anja Hauth and Joe Heyward and Arian Hosseini and Chih-Yang Hsia and I-Hung Hsu and Xiaopeng Huang and Yangsibo Huang and Kevin Hui and Adrian Hutter and Te I and Fotis Iliopoulos and Advait Jain and Ganesh Jawahar and Ziwei Ji and Qilin Jin and Melvin Johnson and Kandarp Joshi and Arun Kandoor and Wang-Cheng Kang and Koray Kavukcuoglu and Mehran Kazemi and Kathleen Kenealy and Amr Khalifa and Phoebe Kirk and Ivan Korotkov and Suraj Kothawade and Vitaly Kovalev and Neel Kovelamudi and Adam Kraft and Ravin Kumar and Vivek Kumar and Harish Kuppam and Justin Lannin and Chen-Yu Lee and Seungji Lee and Dmitry Lepikhin and Alon Levkovitch and Dongdong Li and Qiujia Li and Valentin Liévin and Ethan Lin and Ziqian Lin and Casper Liu and Tianlin Liu and Tianqi Liu and Xin Liu and Ivan Lobov and Mayank Lunayach and Min Ma and Gagan Madan and Andrii Maksai and Eric Malmi and Michal Matuszak and Daniel McDuff and Gaurav Menghani and Maciej Mikuła and Daniil Mirylenka and Karolis Misiunas and Vedant Misra and Andreea Mitran and Kareem Mohamed and Maksim Mukha and Eric Noland and James O'Donnell and Brendan O'Donoghue and Kate Olszewska and Bernett Orlando and Wanqiong Pan and Rina Panigrahy and Unnati Parekh and Nicolas Perez-Nieves and Chunjong Park and Eric Paskie and Liqian Peng and Bryce Petrini and Slav Petrov and Jonas Pfeiffer and Bilal Piot and Martyna Plomecka and Siim Poder and Octavio Ponce and Arijit Pramanik and David Racz and Anish Rajan and Michelle Ramanovich and Anand Rao and Marvin Ritter and Vitor Rodrigues and Evan Rosen and Mikołaj Rybiński and Noveen Sachdeva and Michaël E. Sander and Rohit Sathyanarayana and Sagar Savla and Samuel Schmidgall and Tal Schuster and George Scrivener and Benoit Seguin and Andrew Sellergren and Aliaksei Severyn and Izhak Shafran and Dhruv Shah and Bobak Shahriari and Yuan Shangguan and Ashish Shenoy and Pradeep Shenoy and Rakesh Shivanna and Pauline Sho and Lucas Spangher and Wojciech Stokowiec and Tim Strother and Yao Su and Yinghao Sun and Mukund Sundararajan and Andrea Tacchetti and Mor Hazan Taege and Pouya Tafti and Jean Tarbouriech and Chetan Tekur and Shantanu Thakoor and Rahul Thapa and Madeleine Traverse and Lenart Treven and Tao Tu and Chien Te Tung and Çağlar Ünlü and Petar Veličković and Malini Pooni Venkat and Sagar Gubbi Venkatesh and Vidya Venkiteswaran and Francesco Visin and Alex Vitvitskyi and Kiran Vodrahalli and Weiyi Wang and Xin Wang and Tris Warkentin and Jan Wassenberg and John Wieting and Cindy Wu and Lechao Xiao and Hao Xu and Yuhui Xu and Fuzhao Xue and Arun Yadav and Jun Yan and Antoine Yang and Lin Yang and Ming-Hsuan Yang and Ziyu Ying and Jae Hyeon Yoo and Morteza Zadimoghaddam and Sajjad Zafar and Fred Zhang and Jiageng Zhang and Jianyi Zhang and Xiaofan Zhang and Chao Zhao and David Zhou and Chen Zou},
      year={2026},
      eprint={2607.02770},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2607.02770}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Gemma Team, Abd, S. E., Aggarwal, V., Algayres, R., Andreev, A., Bachem, O., Ballantyne, I., Brick, C., Cărbune, V., Casbon, M., Chaturvedi, M., Chawla, A., Cotruta, V., Coucke, A., Culliton, P., Dadashi, R., Dixon, L., Elhawaty, M., Evci, U., ... Zou, C. (2026). *Gemma 4 Technical Report*. arXiv preprint arXiv:2607.02770. https://arxiv.org/abs/2607.02770
</details>

<details><summary><b>MLA</b></summary>

Gemma Team, et al. "Gemma 4 Technical Report." *arXiv preprint arXiv:2607.02770*, 2026, https://arxiv.org/abs/2607.02770.
</details>

<details><summary><b>IEEE</b></summary>

Gemma Team et al., "Gemma 4 Technical Report," *arXiv preprint arXiv:2607.02770*, 2026. [Online]. Available: https://arxiv.org/abs/2607.02770
</details>

<details><summary><b>Chicago</b></summary>

Gemma Team et al. 2026. "Gemma 4 Technical Report." *arXiv preprint arXiv:2607.02770*. https://arxiv.org/abs/2607.02770.
</details>

## Quick start

### Install

```bash
pip install -U torch transformers accelerate huggingface_hub
hf download google/gemma-4-12B-it
# GGUF route (runs in ~8 GB VRAM with llama.cpp):
# hf download google/gemma-4-12B-it-qat-q4_0-gguf  &&  llama-cli -m gemma-4-12b-it-qat-q4_0.gguf -p "Hello"
```

### Run a single prompt (snippet from the official model card)

```python
from transformers import AutoProcessor, AutoModelForMultimodalLM

MODEL_ID = "google/gemma-4-12B-it"
processor = AutoProcessor.from_pretrained(MODEL_ID)
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Explain what a deepfake is in two sentences."},
]
inputs = processor.apply_chat_template(messages, tokenize=True, return_dict=True, return_tensors="pt",
                                       add_generation_prompt=True, enable_thinking=False).to(model.device)
input_len = inputs["input_ids"].shape[-1]
out = model.generate(**inputs, max_new_tokens=256)
print(processor.decode(out[0][input_len:], skip_special_tokens=True))
```

## Mass generation

Batched generation with plain Transformers (left padding). Input `prompts.jsonl` : `{"id": ..., "prompt": ...}` per line.

```python
import json, torch
from transformers import AutoProcessor, AutoModelForMultimodalLM

MODEL_ID = "google/gemma-4-12B-it"
BATCH = 8
processor = AutoProcessor.from_pretrained(MODEL_ID)
processor.tokenizer.padding_side = "left"
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")

rows = [json.loads(l) for l in open("prompts.jsonl", encoding="utf-8")]
with open("results.jsonl", "w", encoding="utf-8") as f:
    for i in range(0, len(rows), BATCH):
        chunk = rows[i:i + BATCH]
        convs = [[{"role": "user", "content": r["prompt"]}] for r in chunk]
        inputs = processor.apply_chat_template(convs, tokenize=True, return_dict=True, return_tensors="pt",
                                               padding=True, add_generation_prompt=True,
                                               enable_thinking=False).to(model.device)
        with torch.inference_mode():
            out = model.generate(**inputs, max_new_tokens=512, do_sample=False)
        for r, seq in zip(chunk, out[:, inputs["input_ids"].shape[1]:]):
            f.write(json.dumps({"id": r["id"], "output": processor.decode(seq, skip_special_tokens=True)}) + "\n")
```
