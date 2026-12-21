"""Training with QWK early stopping, warmup/cosine LR, AMP and multi-seed runs."""

import argparse
import json
import math
import multiprocessing
from collections import Counter
from pathlib import Path

import torch
import torch.nn as nn
from torch.optim import AdamW
from tqdm import tqdm

from src.dataset import build_dataloaders
from src.model import build_model
from src.utils import classification_metrics, ensure_dir, get_device, load_config, set_seed


class OrdinalAwareLoss(nn.Module):
    """Çapraz entropi + beklenen derece (sum p_k * k) üzerinde SmoothL1.

    Çıkış 5 logit olarak kalır (ONNX/C# uyumlu); ikinci terim komşu-derece hatalarını
    uzak hatalardan daha az cezalandırarak dereceler arası sırayı öğretir.
    """

    def __init__(self, ce: nn.Module, weight: float, num_classes: int):
        super().__init__()
        self.ce, self.weight = ce, weight
        self.register_buffer("grades", torch.arange(num_classes, dtype=torch.float32))

    def forward(self, logits, labels):
        loss = self.ce(logits, labels)
        if self.weight > 0:
            expected = torch.softmax(logits.float(), dim=1) @ self.grades
            loss = loss + self.weight * nn.functional.smooth_l1_loss(expected, labels.float())
        return loss


def compute_class_weights(dataset, num_classes: int) -> torch.Tensor:
    counts = Counter(label for _, label in dataset.samples)
    total = sum(counts.values())
    return torch.tensor([total / (num_classes * counts.get(i, 1)) for i in range(num_classes)])


def run_epoch(model, loader, criterion, optimizer, device, train: bool, scaler=None, amp=False):
    model.train(mode=train)
    total_loss = correct = total = 0
    all_labels, all_preds, all_probs = [], [], []
    with (torch.enable_grad() if train else torch.no_grad()):
        for images, labels in tqdm(loader, leave=False):
            images, labels = images.to(device), labels.to(device)
            if train:
                optimizer.zero_grad(set_to_none=True)
            with torch.amp.autocast(device_type=device.type, enabled=amp):
                outputs = model(images)
                loss = criterion(outputs, labels)
            if train:
                if scaler is not None and scaler.is_enabled():
                    scaler.scale(loss).backward(); scaler.step(optimizer); scaler.update()
                else:
                    loss.backward(); optimizer.step()
            total_loss += loss.item() * images.size(0)
            preds = outputs.argmax(dim=1)
            correct += (preds == labels).sum().item(); total += images.size(0)
            all_labels.extend(labels.detach().cpu().tolist())
            all_preds.extend(preds.detach().cpu().tolist())
            all_probs.extend(torch.softmax(outputs.detach(), dim=1).cpu().tolist())
    metrics = classification_metrics(all_labels, all_preds, all_probs)
    metrics["accuracy"] = correct / total
    return total_loss / total, metrics


def set_backbone_trainable(model: nn.Module, trainable: bool) -> None:
    for parameter in model.parameters():
        parameter.requires_grad = trainable
    head = model.classifier if hasattr(model, "classifier") else model.fc
    for parameter in head.parameters():
        parameter.requires_grad = True


def build_scheduler(optimizer, epochs: int, warmup_epochs: int, enabled: bool = True):
    warmup_epochs = max(0, min(int(warmup_epochs), int(epochs)))
    def factor(epoch: int) -> float:
        if not enabled: return 1.0
        if warmup_epochs and epoch < warmup_epochs:
            return float(epoch + 1) / warmup_epochs
        progress = (epoch - warmup_epochs) / max(1, epochs - warmup_epochs)
        return 0.5 * (1.0 + math.cos(math.pi * min(1.0, max(0.0, progress))))
    return torch.optim.lr_scheduler.LambdaLR(optimizer, factor)


def train_one_seed(cfg: dict, data_dir: str, seed: int, multiple: bool = False) -> float:
    cfg = {**cfg, "seed": seed}; set_seed(seed); device = get_device()
    print(f"Seed {seed} | device: {device}")
    train_loader, val_loader, _, classes = build_dataloaders(
        data_dir, cfg["data"]["image_size"], cfg["data"]["batch_size"],
        cfg["data"]["num_workers"], cfg["data"]["class_names"], cfg.get("preprocess"))
    model = build_model(cfg["model"]["arch"], cfg["data"]["num_classes"],
                        cfg["model"]["pretrained"], cfg["model"]["dropout"]).to(device)
    weight = compute_class_weights(train_loader.dataset, cfg["data"]["num_classes"]).to(device)
    criterion = nn.CrossEntropyLoss(weight=weight if cfg["train"]["use_class_weights"] else None)
    ordinal_weight = float(cfg["train"].get("ordinal_weight", 0.0))
    criterion = OrdinalAwareLoss(criterion, ordinal_weight, cfg["data"]["num_classes"]).to(device)
    tc = cfg["train"]
    optimizer = AdamW(model.parameters(), lr=tc["lr"], weight_decay=tc["weight_decay"])
    freeze_epochs = int(tc.get("freeze_backbone_epochs", 0)); set_backbone_trainable(model, freeze_epochs == 0)
    scheduler = build_scheduler(optimizer, tc["epochs"], tc.get("warmup_epochs", 0), tc.get("scheduler", True))
    amp_enabled = bool(tc.get("amp", False) and device.type == "cuda")
    scaler = torch.amp.GradScaler("cuda", enabled=amp_enabled)
    suffix = f"seed_{seed}" if multiple else ""
    ckpt_dir = ensure_dir(Path(tc["checkpoint_dir"]) / suffix)
    log_dir = ensure_dir(Path(tc["log_dir"]) / suffix)
    selection = tc.get("selection_metric", "qwk")
    if selection not in {"qwk", "macro_f1", "referable_roc_auc", "accuracy"}:
        raise ValueError("Invalid selection_metric")
    best, stale, history = float("-inf"), 0, []
    for epoch in range(1, tc["epochs"] + 1):
        if freeze_epochs and epoch == freeze_epochs + 1: set_backbone_trainable(model, True)
        train_loss, train_metrics = run_epoch(model, train_loader, criterion, optimizer, device, True, scaler, amp_enabled)
        val_loss, val_metrics = run_epoch(model, val_loader, criterion, optimizer, device, False, amp=amp_enabled)
        score = val_metrics[selection]
        history.append({"epoch": epoch, "lr": optimizer.param_groups[0]["lr"], "train_loss": train_loss,
                        "val_loss": val_loss, "train": train_metrics, "val": val_metrics})
        print(f"Epoch {epoch}/{tc['epochs']} | val_qwk={val_metrics['qwk']:.4f} | val_loss={val_loss:.4f}")
        if score > best:
            best, stale = score, 0
            torch.save({"model_state": model.state_dict(), "classes": classes, "config": cfg}, ckpt_dir / "best_model.pt")
        else:
            stale += 1
            if stale >= tc["patience"]: print("Early stopping"); break
        scheduler.step()
    with open(log_dir / "history.json", "w", encoding="utf-8") as handle:
        json.dump(history, handle, ensure_ascii=False, indent=2)
    return best


def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--data-dir", required=True)
    parser.add_argument("--config", default="configs/config.yaml")
    seeds = parser.add_mutually_exclusive_group(); seeds.add_argument("--seed", type=int)
    seeds.add_argument("--seeds", type=int, nargs="+"); args = parser.parse_args()
    cfg = load_config(args.config)
    selected = args.seeds or [args.seed if args.seed is not None else cfg.get("seed", 42)]
    scores = {str(seed): train_one_seed(cfg, args.data_dir, seed, len(selected) > 1) for seed in selected}
    if len(scores) > 1:
        with open(ensure_dir(cfg["train"]["log_dir"]) / "multi_seed_summary.json", "w") as handle:
            json.dump(scores, handle, indent=2)


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
