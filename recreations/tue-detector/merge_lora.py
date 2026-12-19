"""Merge the LoRA adapter saved by the official RL trainer (<output>/final) into the SFT checkpoint,
so vLLM can serve it for inference.

    python merge_lora.py --base checkpoints/TUE-SFT --adapter runs/rl/final --out runs/rl-merged
"""
import argparse
import os
import shutil

import torch
from peft import PeftModel


def load_base(path):
    # Load exactly as the official GRPOTrainer does, so the adapter's module names match.
    from transformers import AutoModelForCausalLM, AutoModelForImageTextToText
    try:
        return AutoModelForCausalLM.from_pretrained(path, trust_remote_code=True, torch_dtype=torch.bfloat16)
    except ValueError:                                   # older transformers: VL configs not mapped to CausalLM
        return AutoModelForImageTextToText.from_pretrained(path, torch_dtype=torch.bfloat16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--adapter", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    model = PeftModel.from_pretrained(load_base(a.base), a.adapter).merge_and_unload()
    model.save_pretrained(a.out, safe_serialization=True)
    # tokenizer, chat template and (video) preprocessor configs come from the base checkpoint
    for f in os.listdir(a.base):
        if f.endswith((".json", ".jinja", ".txt")) and not f.startswith(("model", "config")) and not os.path.exists(os.path.join(a.out, f)):
            shutil.copy(os.path.join(a.base, f), a.out)
    print(f"merged model saved to {a.out}")


if __name__ == "__main__":
    main()
