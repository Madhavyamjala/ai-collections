<div align="center">

# DeMamba

**AI-Generated Video Detection on Million-Scale GenVideo Benchmark**

[![Category](https://img.shields.io/badge/Category-AIGV%20detection%20%2F%20Spatio--temporal%20classifier-8A2BE2?style=for-the-badge)](../../../README.md) [![Paper](https://img.shields.io/badge/Paper-arXiv%202024-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2405.19707) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/chenhaoxing/DeMamba) [![License](https://img.shields.io/badge/License-See%20repository-green?style=for-the-badge)](https://github.com/chenhaoxing/DeMamba)

</div>

---

> **Status:** Partial. Code and the GenVideo / GenVideo-100K datasets are public. **No official pre-trained checkpoint link** is given in the README; you train it yourself.

## What it is

Detail Mamba (DeMamba): a plug-in module that models local spatio-temporal inconsistencies, trained on the GenVideo benchmark.

## Release date

**2024-05-30 (paper)**

## Released checkpoints, hardware & speed

| Item | Where | Notes |
|---|---|---|
| Code | GitHub | Released |
| GenVideo dataset | ModelScope | Released |
| GenVideo-100K (lightweight) | ModelScope | 10k samples per forgery class |
| Pre-trained checkpoint | - | Not linked; train from the code |



## Recreated pipeline (unofficial)

[![Recreated](https://img.shields.io/badge/Recreated-unofficial-orange?style=flat-square)](../../../recreations/demamba/README.md)

No official checkpoint exists, so this repo includes an unofficial pipeline. It uses the official model code and hyper-parameters, with a local data loader (the official one reads from private storage), plus single-video and batch prediction.

Training, single-video and batch code, with full steps: [recreations/demamba](../../../recreations/demamba/README.md).

## Official links

| | Link |
|---|---|
| Code | https://github.com/chenhaoxing/DeMamba |
| GenVideo collection | https://modelscope.cn/collections/Gen-Video-7de46cd6846f4e |
| GenVideo-100K | https://modelscope.cn/datasets/cccnju/GenVideo-100K |
| Paper | https://arxiv.org/abs/2405.19707 |

## Paper & citation

- **DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark** : [arXiv:2405.19707](https://arxiv.org/abs/2405.19707) · [PDF](https://arxiv.org/pdf/2405.19707)

### DeMamba

<details open><summary><b>BibTeX</b></summary>

```bibtex
@article{DeMamba,
      title={DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark},
      author={Haoxing Chen and Yan Hong and Zizheng Huang and Zhuoer Xu and Zhangxuan Gu and Yaohui Li and Jun Lan and Huijia Zhu and Jianfu Zhang and Weiqiang Wang and Huaxiong Li},
      journal={arXiv preprint arXiv:2405.19707},
      year={2024}
}
```
</details>

<details><summary><b>APA</b></summary>

Chen, H., Hong, Y., Huang, Z., Xu, Z., Gu, Z., Li, Y., Lan, J., Zhu, H., Zhang, J., Wang, W., & Li, H. (2024). *DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark*. arXiv preprint arXiv:2405.19707. https://arxiv.org/abs/2405.19707
</details>

<details><summary><b>MLA</b></summary>

Chen, Haoxing, et al. "DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark." *arXiv preprint arXiv:2405.19707*, 2024, https://arxiv.org/abs/2405.19707.
</details>

<details><summary><b>IEEE</b></summary>

H. Chen et al., "DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark," *arXiv preprint arXiv:2405.19707*, 2024. [Online]. Available: https://arxiv.org/abs/2405.19707
</details>

<details><summary><b>Chicago</b></summary>

Chen, Haoxing et al. 2024. "DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark." *arXiv preprint arXiv:2405.19707*. https://arxiv.org/abs/2405.19707.
</details>


## Quick start

### Install & download weights

```bash
git clone https://github.com/chenhaoxing/DeMamba.git && cd DeMamba
pip install modelscope
modelscope download --dataset cccnju/GenVideo-100K --local_dir data/GenVideo-100K
```

### Run on a single video

> The README documents data preparation and training only; follow it to train a checkpoint, then run the repo's test script on a video folder.

## Mass generation (batch inference)

> Same as above: evaluation runs over the dataset split you prepare.
