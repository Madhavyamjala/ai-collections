<div align="center">

# SafeGuard

**A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection**

[![Category](https://img.shields.io/badge/Category-AIGV%20detection%20%2F%20Multi--agent%20MLLM-8A2BE2?style=for-the-badge)](../../../README.md) [![Paper](https://img.shields.io/badge/Paper-ECCV%202026-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2607.03069) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/williamw99/SafeGuard) [![License](https://img.shields.io/badge/License-Not%20stated%20yet-green?style=for-the-badge)](https://github.com/williamw99/SafeGuard)

</div>

---

> **Status:** Not released. **No code, weights or dataset yet.** The README lists all three as upcoming.

## What it is

A multi-agent perception → reasoning pipeline for spotting socially risky AI-generated videos, with the SafeVid benchmark.

## Release date

**2026-07-03 (paper) · weights not released**

## Released checkpoints, hardware & speed

| Checkpoint | Status |
|---|---|
| Pre-trained checkpoints | Not released |
| SafeVid dataset | Not released |
| Code | Not released |



## Recreated pipeline (unofficial)

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=flat-square)](../../../recreations/safeguard/README.md)

Nothing is released, so this repo includes an unofficial open-model recreation of the paper's method. It trains the four forensic cue scorers and runs the solver, grounding, verifier and refinement loop with Qwen2.5-VL and Grounding DINO, for single videos and batches. It is an approximation: box crops instead of SAM 2 masks, frozen backbones with trained heads, and open VLMs instead of GPT-4o and Gemini.

Training, single-video and batch code, with full steps: [recreations/safeguard](../../../recreations/safeguard/README.md).

## Official links

| | Link |
|---|---|
| Repo | https://github.com/williamw99/SafeGuard |
| Paper | https://arxiv.org/abs/2607.03069 |

## Paper & citation

- **SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection** : [arXiv:2607.03069](https://arxiv.org/abs/2607.03069) · [PDF](https://arxiv.org/pdf/2607.03069)

### SafeGuard

<details open><summary><b>BibTeX</b></summary>

```bibtex
@inproceedings{wu2026safeguard,
  title     = {SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection},
  author    = {Wu, Wenlin and Zhou, Sheng and Song, Peipei and Wang, Wenhao and Xiao, Junbin and Yang, Xun},
  booktitle = {European Conference on Computer Vision (ECCV)},
  year      = {2026}
}
```
</details>

<details><summary><b>APA</b></summary>

Wu, W., Zhou, S., Song, P., Wang, W., Xiao, J., & Yang, X. (2026). *SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection*. European Conference on Computer Vision (ECCV). https://arxiv.org/abs/2607.03069
</details>

<details><summary><b>MLA</b></summary>

Wu, Wenlin, et al. "SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection." *European Conference on Computer Vision (ECCV)*, 2026, https://arxiv.org/abs/2607.03069.
</details>

<details><summary><b>IEEE</b></summary>

W. Wu, S. Zhou, P. Song, W. Wang, J. Xiao, X. Yang, "SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection," *European Conference on Computer Vision (ECCV)*, 2026. [Online]. Available: https://arxiv.org/abs/2607.03069
</details>

<details><summary><b>Chicago</b></summary>

Wu, Wenlin, Sheng Zhou, Peipei Song, Wenhao Wang, Junbin Xiao, and Xun Yang. 2026. "SafeGuard: A Multi-Agent Perception-Reasoning Framework for Social-Risk AI-Generated Video Detection." *European Conference on Computer Vision (ECCV)*. https://arxiv.org/abs/2607.03069.
</details>


## Quick start

### Install & download weights

```bash
git clone https://github.com/williamw99/SafeGuard.git   # currently paper PDFs + README only
```

### Run on a single video

> Nothing to run until the authors release code and checkpoints. Watch the repo for the release.

## Mass generation (batch inference)

> Not available yet.
