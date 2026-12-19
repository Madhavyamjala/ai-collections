<div align="center">

# ai-collections

**A curated reference of open-source AI models and frameworks: official weights, hardware needs, papers, citations and ready-to-run code.**

![Models](https://img.shields.io/badge/models-12-blue?style=for-the-badge)
![Frameworks](https://img.shields.io/badge/frameworks-5-8A2BE2?style=for-the-badge)
![Categories](https://img.shields.io/badge/categories-Text%20%7C%20Image%20%7C%20Video%20%7C%20Multimodal-orange?style=for-the-badge)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

Made in collaboration with the [Safe Artificial Intelligence Lab, Purdue University Northwest](https://www.pnw.edu/college-of-technology/labs-and-facilities/safe-artificial-intelligence-lab/).

</div>

---

## Layout

```text
models/
├── text/
│   └── llm/                         Text-only large language models
├── image/
│   ├── image-text-encoder/          Contrastive image-text embedding models
│   └── depth-estimation/            Monocular depth models
├── video/
│   ├── text-to-video/               TTV (and ITV) generators
│   └── image-to-video/              ITV generators
└── multimodal/
    ├── vision-language/             VLMs: image and/or video in, text out
    └── omni/                        Text + image + audio in, text out
frameworks/
└── video-forensics/                 AI-generated video (AIGV) detection
    ├── multi-agent/                 Several MLLM agents + a judge
    ├── mllm-reasoning/              Single MLLM that reasons over artifacts
    ├── tool-using-agent/            MLLM that calls forensic tools
    └── spatio-temporal-classifier/  Non-LLM video classifier
```

## Models

### Text

| Subcategory | Model | Org | Sizes | Released |
|---|---|---|---|---|
| LLM | [Qwen2.5-Instruct](models/text/llm/qwen2.5-instruct.md) | Alibaba Qwen | 0.5B to 72B | 2024-09 |
| LLM | [Llama 3.3](models/text/llm/llama-3.3.md) | Meta | 70B | 2024-11 |
| LLM | [Mistral-7B-Instruct-v0.3](models/text/llm/mistral-7b-instruct-v0.3.md) | Mistral AI | 7B | 2024-05 |
| LLM | [Mistral-Small-24B-Instruct-2501](models/text/llm/mistral-small-24b-instruct-2501.md) | Mistral AI | 24B | 2025-01 |
| LLM | [Phi-3.5-mini-instruct](models/text/llm/phi-3.5-mini-instruct.md) | Microsoft | 3.8B | 2024-08 |

### Image

| Subcategory | Model | Org | Sizes | Released |
|---|---|---|---|---|
| Image-text encoder | [CLIP](models/image/image-text-encoder/clip.md) | OpenAI | ViT-B/32 to ViT-L/14-336 | 2021-01 |
| Depth estimation | [Depth Anything V2](models/image/depth-estimation/depth-anything-v2.md) | HKU / TikTok | 25M to 335M | 2024-06 |

### Video

| Subcategory | Model | Org | Sizes | Released |
|---|---|---|---|---|
| TTV + ITV | [Wan2.1](models/video/text-to-video/wan2.1.md) | Alibaba Wan | 1.3B, 14B | 2025-02 |
| ITV | [Stable Video Diffusion](models/video/image-to-video/stable-video-diffusion.md) | Stability AI | 1.5B | 2023-11 |

### Multimodal

| Subcategory | Model | Org | Sizes | Released |
|---|---|---|---|---|
| VLM (image + video) | [Qwen2.5-VL](models/multimodal/vision-language/qwen2.5-vl.md) | Alibaba Qwen | 3B to 72B | 2025-01 |
| VLM (image) | [Llama 3.2 Vision](models/multimodal/vision-language/llama-3.2-vision.md) | Meta | 11B, 90B | 2024-09 |
| Omni (text + image + audio) | [Gemma 4](models/multimodal/omni/gemma-4.md) | Google DeepMind | E2B to 31B | 2026-03 |

## Frameworks

### Video forensics (AI-generated video detection)

| Subcategory | Framework | Venue | Official weights |
|---|---|---|---|
| Multi-agent MLLM | [ARGUS](frameworks/video-forensics/multi-agent/argus.md) | arXiv 2026 | Available |
| Multi-agent MLLM | [SafeGuard](frameworks/video-forensics/multi-agent/safeguard.md) | ECCV 2026 | Not released; [recreated (unofficial)](recreations/safeguard/README.md) |
| MLLM artifact reasoning | [Skyra](frameworks/video-forensics/mllm-reasoning/skyra.md) | arXiv 2025 | Available |
| Tool-using MLLM | [TUE-Detector](frameworks/video-forensics/tool-using-agent/tue-detector.md) | arXiv 2026 | Partial (SFT only); [RL stage recreated (unofficial)](recreations/tue-detector/README.md) |
| Spatio-temporal classifier | [DeMamba](frameworks/video-forensics/spatio-temporal-classifier/demamba.md) | arXiv 2024 | No checkpoint linked; [recreated pipeline (unofficial)](recreations/demamba/README.md) |

## Recreations

`recreations/` holds unofficial training and inference code for frameworks whose official weights are missing or incomplete (DeMamba, SafeGuard, TUE-Detector RL stage). No trained weights are included; each README says exactly what is official and what is recreated.

## What every page contains

- Official release date
- All variants with parameter count, minimum VRAM / RAM and estimated speed
- Official Hugging Face / GitHub links
- Paper link with citations in BibTeX, APA, MLA, IEEE and Chicago
- Install and single-prompt example
- Mass-generation (batch) script

> Hardware and speed figures are **estimates** derived from exact parameter counts (the method is stated on each page), not benchmarks. Facts were checked against Hugging Face, arXiv and the official repositories on 2026-12-18.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) to get started and [AGENTS.md](AGENTS.md) for the page template, folder rules and how to verify facts before adding a model or framework.

## License

The documentation and code in this repository are released under the [MIT License](LICENSE).
Models, weights, datasets and upstream code referenced or downloaded by this repo keep their own licenses, which are listed on each page. Check them before use.

## Acknowledgements

Made in collaboration with the [Safe Artificial Intelligence Lab at Purdue University](https://www.pnw.edu/college-of-technology/labs-and-facilities/safe-artificial-intelligence-lab/).
