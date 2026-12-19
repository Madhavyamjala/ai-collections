# AGENTS.md

Context for AI coding agents working in this repository.

## What this repo is

A documentation-only reference of open-source AI **models** and **frameworks**. Every entry is one Markdown page with official facts (release date, sizes, weight links, paper, citations) and runnable example code. There is no application code, build or test suite.

Made in collaboration with the Safe Artificial Intelligence Lab, Purdue University Northwest. The repo is MIT-licensed (LICENSE). Third-party models, weights and code keep their own licenses: always state the upstream license on a page and never relicense it.

## Layout

```text
README.md                         Index of every page, grouped by category
AGENTS.md                         This file
models/<category>/<subcategory>/<slug>.md
frameworks/<category>/<subcategory>/<slug>.md
```

Current categories:

| Root | Category | Subcategories |
|---|---|---|
| `models/` | `text` | `llm` |
| `models/` | `image` | `image-text-encoder`, `depth-estimation` |
| `models/` | `video` | `text-to-video` (TTV), `image-to-video` (ITV) |
| `models/` | `multimodal` | `vision-language` (VLM), `omni` |
| `frameworks/` | `video-forensics` | `multi-agent`, `mllm-reasoning`, `tool-using-agent`, `spatio-temporal-classifier` |

Rules:

- Categorise by **input → output modality** for models, and by **task → method family** for frameworks.
- Folder names are lowercase kebab-case. File names are the model family slug, e.g. `qwen2.5-vl.md`.
- One page per **model family**; every released size goes in that page's variant table.
- A model that does two things (e.g. Wan2.1 does TTV and ITV) lives under its primary use; state the other in the category badge.
- Add a new category or subcategory only when an entry fits none of the existing ones, and add it to both tables above and to `README.md`.

## Recreations

`recreations/<framework-slug>/` contains unofficial code for a framework whose official weights are missing or incomplete: a README, requirements.txt, a training pipeline, single-video and batch inference, and test_smoke.py (offline, no downloads).
- Every recreation README starts with a table saying what is official and what is recreated. Never present recreated results or weights as official.
- Reuse official code (clone and import) wherever it exists; recreate only the missing parts.
- Link it from the framework page in a "Recreated pipeline (unofficial)" section placed before "Official links", using the orange `Recreated-unofficial` badge, and in the README framework table.
- Trained weights are not committed. Upload them to Hugging Face only with the owner's explicit approval, and label them "recreated, unofficial".

## Page template

Keep this section order. No emojis anywhere in the repo.

**Model page**

1. Centered header: `# Name`, a bold `Org · Type` line, then badges in this order: Category, Release, License, Hugging Face, arXiv.
2. `## Release date`: the official release date(s), per variant if they differ.
3. `## Variants, hardware & speed`: table with Variant, Params, Weights size, Min VRAM (bf16), Min VRAM (4-bit), Min system RAM, Est. speed, followed by the estimate-method note.
4. `## Official weights`: table of every variant's Hugging Face repo.
5. `## Paper & citation`: paper link + PDF, then BibTeX (open `<details>`), APA, MLA, IEEE and Chicago (collapsed `<details>`).
6. `## Quick start`: `### Install`, then `### Run a single prompt`.
7. `## Mass generation`: a batch script that reads `prompts.jsonl` and writes `results.jsonl` (or one file per item for image/video generators).

**Framework page**

1. Centered header with title and badges: Category, Paper, Code, License, Hugging Face (if weights exist), Project page.
2. A `> **Status:**` line starting with `Available.`, `Partial.` or `Not released.`
3. `## What it is`, `## Release date`, `## Released checkpoints, hardware & speed`, `## Official links`, `## Paper & citation`, `## Quick start` (install + single video), `## Mass generation (batch inference)`.
4. Use the framework repository's **own commands**. Do not invent scripts or flags; if the repo has no batch script, say so.

Badges use shields.io static badges with `style=for-the-badge`. Escape the message: `-` → `--`, `_` → `__`, space → `%20`, `/` → `%2F`, `+` → `%2B`. The Category badge links to `../../../README.md`.

## Facts: where to get them

Never fill facts from memory. Use these sources and note anything you could not verify.

| Fact | Source |
|---|---|
| Release date, parameter count, license, gated status, arXiv tags | `https://huggingface.co/api/models/<org>/<repo>` (`createdAt`, `safetensors.total`, `cardData.license`, `gated`, `tags`) |
| BibTeX | `https://arxiv.org/bibtex/<arxiv-id>`, or the authors' README if it gives one |
| Paper title, authors, date | `http://export.arxiv.org/api/query?id_list=<arxiv-id>` |
| Run commands, checkpoint layout | The official model card or the framework's GitHub README |

If a model has no paper (e.g. Mistral Small 3), cite the official release post with a `@misc` entry and say so on the page.

## Hardware and speed estimates

Numbers that are not from an official source must be labelled as estimates, and each page states the method. For LLMs and VLMs (P = params in billions):

- Weights (bf16) = P × 2 GB
- Min VRAM (bf16) ≈ P × 2 × 1.1 + 1.5 GB (short context)
- Min VRAM (4-bit) ≈ P × 0.6 + 1.5 GB
- Min system RAM ≈ max(8, P × 0.6 + 4) GB
- Single-stream decode speed ≈ 0.55 × GPU bandwidth ÷ bytes read per token (RTX 4090 = 1008 GB/s with 4-bit weights, A100 80 GB = 2039 GB/s with bf16). For MoE or "effective" models use the active parameter count for speed only.

Image and video models are not bandwidth-bound: quote the official figure when the model card gives one (mark it "official"), otherwise give a rough per-image or per-clip estimate marked "est.".

## Code examples

- Prefer the official snippet from the model card, adapted to a neutral prompt.
- LLM and VLM batch scripts use vLLM (`llm.chat` / `llm.generate`); use batched Transformers when vLLM support is uncertain.
- Gated models (Meta Llama) need `hf auth login` and license acceptance; say so in the install block.
- Use `hf download <repo>` (current `huggingface_hub` CLI), not `huggingface-cli`.
- Every Python block must parse (`ast.parse`). Never put real API keys or tokens in examples.

## Content rules

- Neutral reference tone. Do not mention personal projects, papers in progress, or where an entry was used.
- Do not reproduce long passages from papers or READMEs; summarise in one or two sentences.
- When something is not released (weights, code, dataset), say so plainly on the page and in `README.md`.

## Checklist before finishing a change

1. Page is in the right `<category>/<subcategory>` folder and follows the template.
2. `README.md` index updated (row added under the right category, counts in the badges updated).
3. Every link resolves (Hugging Face may return HTTP 429 when checked in bulk; retry slowly before calling it broken).
4. Every Python code block parses.
5. No emojis, no personal project references, and every estimate is labelled.
