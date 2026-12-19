<div align="center">

# Stable Video Diffusion

**Stability AI · Image-to-video diffusion (+ temporal VAE)**

[![Category](https://img.shields.io/badge/Category-Video%20%2F%20ITV-8A2BE2?style=for-the-badge)](../../../README.md) [![Release](https://img.shields.io/badge/Release-2023--11--21-blue?style=for-the-badge)](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid) [![License](https://img.shields.io/badge/License-Stability%20AI%20Community%20License-green?style=for-the-badge)](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt/blob/main/LICENSE.md) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-weights-yellow?style=for-the-badge&logo=huggingface)](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid) [![arXiv](https://img.shields.io/badge/arXiv-2311.15127-b31b1b?style=for-the-badge&logo=arxiv)](https://arxiv.org/abs/2311.15127)

</div>

---

## Release date

**2023-11-21**

## Variants, hardware & speed

| Variant | Params (UNet) | Frames | Min VRAM (fp16) | Min system RAM | Est. speed |
|---|---|---|---|---|---|
| `stable-video-diffusion-img2vid` | 1.52 B | 14 @ 576×1024 | ~10 GB with offload + decode_chunk_size=2 | 16 GB | ~1 min / clip on RTX 4090 (est.) |
| `stable-video-diffusion-img2vid-xt` | 1.52 B | 25 @ 576×1024 | ~12 GB with offload | 16 GB | ~2 min / clip on RTX 4090 (est.) |

> **Estimates, not benchmarks.** Parameter counts and any figure marked *official* come from the model's Hugging Face card or paper; everything else is a rough estimate for fp16 inference on one GPU and will vary with resolution, batch size and software version.

## Official weights

| Variant | Hugging Face |
|---|---|
| `stable-video-diffusion-img2vid` | [stabilityai/stable-video-diffusion-img2vid](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid) |
| `stable-video-diffusion-img2vid-xt` | [stabilityai/stable-video-diffusion-img2vid-xt](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt) |

## Paper & citation

- **Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets** : [arXiv:2311.15127](https://arxiv.org/abs/2311.15127) · [PDF](https://arxiv.org/pdf/2311.15127)

### Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets

<details open><summary><b>BibTeX</b></summary>

```bibtex
@misc{blattmann2023stablevideodiffusionscaling,
      title={Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets}, 
      author={Andreas Blattmann and Tim Dockhorn and Sumith Kulal and Daniel Mendelevitch and Maciej Kilian and Dominik Lorenz and Yam Levi and Zion English and Vikram Voleti and Adam Letts and Varun Jampani and Robin Rombach},
      year={2023},
      eprint={2311.15127},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2311.15127}, 
}
```
</details>

<details><summary><b>APA</b></summary>

Blattmann, A., Dockhorn, T., Kulal, S., Mendelevitch, D., Kilian, M., Lorenz, D., Levi, Y., English, Z., Voleti, V., Letts, A., Jampani, V., & Rombach, R. (2023). *Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets*. arXiv preprint arXiv:2311.15127. https://arxiv.org/abs/2311.15127
</details>

<details><summary><b>MLA</b></summary>

Blattmann, Andreas, et al. "Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets." *arXiv preprint arXiv:2311.15127*, 2023, https://arxiv.org/abs/2311.15127.
</details>

<details><summary><b>IEEE</b></summary>

A. Blattmann et al., "Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets," *arXiv preprint arXiv:2311.15127*, 2023. [Online]. Available: https://arxiv.org/abs/2311.15127
</details>

<details><summary><b>Chicago</b></summary>

Blattmann, Andreas et al. 2023. "Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets." *arXiv preprint arXiv:2311.15127*. https://arxiv.org/abs/2311.15127.
</details>

## Quick start

### Install

```bash
pip install -U torch diffusers transformers accelerate imageio imageio-ffmpeg huggingface_hub
hf download stabilityai/stable-video-diffusion-img2vid-xt
```

### Generate one video from an image

```python
import torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import load_image, export_to_video

pipe = StableVideoDiffusionPipeline.from_pretrained("stabilityai/stable-video-diffusion-img2vid-xt", torch_dtype=torch.float16, variant="fp16")
pipe.enable_model_cpu_offload()

image = load_image("first_frame.png").resize((1024, 576))
frames = pipe(image, decode_chunk_size=8, generator=torch.manual_seed(42)).frames[0]
export_to_video(frames, "generated.mp4", fps=7)
```

### Use only the temporal VAE decoder

```python
import torch
from diffusers import AutoencoderKLTemporalDecoder

vae = AutoencoderKLTemporalDecoder.from_pretrained("stabilityai/stable-video-diffusion-img2vid-xt", subfolder="vae", torch_dtype=torch.float16).to("cuda")
# frames: (N, 3, 576, 1024) in [-1, 1]
latents = vae.encode(frames.half().cuda()).latent_dist.sample()
recon = vae.decode(latents, num_frames=frames.shape[0]).sample   # reconstruction error is a forensic signal
```

## Mass generation

```python
import glob, os, torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import load_image, export_to_video

pipe = StableVideoDiffusionPipeline.from_pretrained("stabilityai/stable-video-diffusion-img2vid-xt", torch_dtype=torch.float16, variant="fp16").to("cuda")
os.makedirs("videos", exist_ok=True)
for p in sorted(glob.glob("first_frames/*.png")):
    out = os.path.join("videos", os.path.basename(p).replace(".png", ".mp4"))
    if os.path.exists(out):
        continue
    frames = pipe(load_image(p).resize((1024, 576)), decode_chunk_size=8, generator=torch.manual_seed(0)).frames[0]
    export_to_video(frames, out, fps=7)
```
