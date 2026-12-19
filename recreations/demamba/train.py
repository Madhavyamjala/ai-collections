"""Train DeMamba (XCLIP_DeMamba) with the official model code and the official hyper-parameters
(configs/XCLIP_DeMamba.yaml + train.py): AdamW lr 1e-6 wd 1e-8, BCEWithLogits, 30 epochs,
MultiStepLR milestones [20, 25] gamma 0.1, batch 128, 4000 iterations per epoch, class-balanced
resampling every epoch, 8 frames at 224 px.

Usage:
    git clone https://github.com/chenhaoxing/DeMamba.git
    hf download microsoft/xclip-base-patch16 --local-dir weights/xclip-base-patch16
    python train.py --demamba-repo DeMamba --frames frames --train-csv data/train.csv --val-csv data/val.csv \
                    --xclip weights/xclip-base-patch16 --out runs/demamba
"""
import argparse
import csv
import json
import os
import random

import cv2
import numpy as np
import torch
from sklearn.metrics import accuracy_score, average_precision_score, roc_auc_score
from torch.utils.data import DataLoader, Dataset

from common import frames_to_tensor, load_model, pick_window


def read_csv(path):
    with open(path, encoding="utf-8") as f:
        return [(r["content_path"], int(r["label"]), json.loads(r["frame_seq"])) for r in csv.DictReader(f)]


class FrameDataset(Dataset):
    def __init__(self, root, rows, train):
        self.root, self.rows, self.train = root, rows, train

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        rel, label, seq = self.rows[i]
        frames = []
        for idx in pick_window(len(seq), self.train):
            img = cv2.imread(os.path.join(self.root, rel, f"{seq[idx]}.jpg"))
            if img is not None:
                frames.append(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        # official: no crop when training (except youku), 10% centre crop at validation
        return frames_to_tensor(frames, self.train, 0.0 if self.train else 0.1), torch.tensor([float(label)])


def balanced_indices(rows):
    pos = [i for i, r in enumerate(rows) if r[1] == 1]
    neg = [i for i, r in enumerate(rows) if r[1] == 0]
    n = min(len(pos), len(neg))
    idx = random.sample(pos, n) + random.sample(neg, n)
    random.shuffle(idx)
    return idx


@torch.no_grad()
def evaluate(model, loader, device):
    model.eval()
    probs, labels = [], []
    for x, y in loader:
        with torch.autocast("cuda", dtype=torch.bfloat16, enabled=device == "cuda"):
            logit = model(x.to(device))
        probs.append(logit.float().sigmoid()[:, 0].cpu())
        labels.append(y[:, 0])
    p, t = torch.cat(probs).numpy(), torch.cat(labels).numpy()
    metrics = {"acc": accuracy_score(t, p > 0.5)}
    if len(set(t)) == 2:
        metrics.update(auc=roc_auc_score(t, p), ap=average_precision_score(t, p))
    return metrics


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demamba-repo", required=True)
    ap.add_argument("--frames", required=True)
    ap.add_argument("--train-csv", required=True)
    ap.add_argument("--val-csv", required=True)
    ap.add_argument("--xclip", default="microsoft/xclip-base-patch16")
    ap.add_argument("--out", default="runs/demamba")
    ap.add_argument("--epochs", type=int, default=30)
    ap.add_argument("--steps-per-epoch", type=int, default=4000)
    ap.add_argument("--batch-size", type=int, default=128)
    ap.add_argument("--val-batch-size", type=int, default=64)
    ap.add_argument("--lr", type=float, default=1e-6)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--linear-probe", action="store_true", help="freeze the X-CLIP encoder (official tuning_mode 'lp')")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    os.makedirs(a.out, exist_ok=True)

    model = load_model(a.demamba_repo, a.xclip).to(device)
    if a.linear_probe:
        for p in model.encoder.parameters():
            p.requires_grad = False
    if torch.cuda.device_count() > 1:
        model = torch.nn.DataParallel(model)            # official trains with DataParallel

    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=a.lr, weight_decay=1e-8)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[20, 25], gamma=0.1)
    loss_fn = torch.nn.BCEWithLogitsLoss()

    train_rows, val_rows = read_csv(a.train_csv), read_csv(a.val_csv)
    val_loader = DataLoader(FrameDataset(a.frames, val_rows, False), batch_size=a.val_batch_size,
                            num_workers=a.workers, pin_memory=True)
    best = -1.0
    for epoch in range(a.epochs):
        model.train()
        ds = FrameDataset(a.frames, [train_rows[i] for i in balanced_indices(train_rows)], True)
        loader = DataLoader(ds, batch_size=a.batch_size, shuffle=True, num_workers=a.workers,
                            pin_memory=True, drop_last=True)
        running = 0.0
        for step, (x, y) in enumerate(loader):
            if step >= a.steps_per_epoch:
                break
            with torch.autocast("cuda", dtype=torch.bfloat16, enabled=device == "cuda"):
                loss = loss_fn(model(x.to(device)).float(), y.to(device))
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            running += loss.item()
            if step % 50 == 0:
                print(f"epoch {epoch} step {step} loss {running / (step + 1):.4f}", flush=True)
        sched.step()

        m = evaluate(model, val_loader, device)
        print(f"epoch {epoch} val {m}", flush=True)
        state = (model.module if hasattr(model, "module") else model).state_dict()
        torch.save({"epoch": epoch + 1, "model_state_dict": state, "val": m}, os.path.join(a.out, "last.pth"))
        if m["acc"] > best:                               # official keeps best by accuracy
            best = m["acc"]
            torch.save({"epoch": epoch + 1, "model_state_dict": state, "val": m}, os.path.join(a.out, "best_acc.pth"))


if __name__ == "__main__":
    main()
