"""Çoklu seed topluluğu + TTA + doğrulamada öğrenilen derece eşikleri.

1) dump: her checkpoint için val/test/APTOS olasılıklarını (orijinal + yatay çevirme ortalaması) kaydeder.
2) analiz: tek model / topluluk / TTA / eşik ayarı kombinasyonlarını ölçer.
Eşikler YALNIZ doğrulama setinde öğrenilir; test ve APTOS'a dokunulmaz.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from PIL import Image
from torch.utils.data import DataLoader, Dataset

from src.dataset import build_dataloaders, build_transforms
from src.external_eval import resolve_image
from src.model import build_model
from src.utils import classification_metrics, ensure_dir, get_device


class CsvImages(Dataset):
    def __init__(self, csv, image_dir, transform):
        self.frame = pd.read_csv(csv)
        self.image_dir, self.transform = Path(image_dir), transform

    def __len__(self):
        return len(self.frame)

    def __getitem__(self, i):
        row = self.frame.iloc[i]
        image = Image.open(resolve_image(self.image_dir, str(row.id_code))).convert("RGB")
        return self.transform(image), int(row.diagnosis)


def predict(model, loader, device):
    probs, flip_probs, labels = [], [], []
    with torch.no_grad(), torch.autocast(device.type, enabled=device.type == "cuda"):
        for images, y in loader:
            images = images.to(device)
            probs.append(torch.softmax(model(images).float(), 1).cpu())
            flip_probs.append(torch.softmax(model(torch.flip(images, dims=[3])).float(), 1).cpu())
            labels.append(y)
    return torch.cat(probs).numpy(), torch.cat(flip_probs).numpy(), torch.cat(labels).numpy()


def dump(args):
    device = get_device()
    out = ensure_dir(args.out_dir)
    for ck in args.checkpoints:
        name = Path(ck).stem
        state = torch.load(ck, map_location=device, weights_only=False)
        cfg = state["config"]
        model = build_model(cfg["model"]["arch"], cfg["data"]["num_classes"], pretrained=False)
        model.load_state_dict(state["model_state"])
        model.to(device).eval()
        size, bs = cfg["data"]["image_size"], cfg["data"]["batch_size"]
        _, val_loader, test_loader, _ = build_dataloaders(
            args.data_dir, size, bs, 2, state["classes"], preprocess_config=cfg.get("preprocess"))
        aptos = DataLoader(CsvImages(args.aptos_csv, args.aptos_dir,
                                     build_transforms(size, False, cfg.get("preprocess"))),
                           batch_size=bs, num_workers=2)
        splits = [(args.ext_name, aptos)] if args.only_ext else [("val", val_loader), ("test", test_loader), (args.ext_name, aptos)]
        for split, loader in splits:
            p, pf, y = predict(model, loader, device)
            np.savez(out / f"{name}_{split}.npz", p=p, pf=pf, y=y)
            print(name, split, len(y), flush=True)


def apply_thresholds(score, t):
    return np.digitize(score, np.sort(t))


def fit_thresholds(score, y, qwk_fn):
    """Koordinat iniş: her eşiği sırayla ızgara üzerinde val QWK'yi en yükseltecek şekilde kaydır."""
    t = np.array([0.5, 1.5, 2.5, 3.5])
    best = qwk_fn(y, apply_thresholds(score, t))
    for _ in range(3):
        for i in range(4):
            for c in np.linspace(t[i] - 0.5, t[i] + 0.5, 41):
                cand = t.copy(); cand[i] = c
                q = qwk_fn(y, apply_thresholds(score, cand))
                if q > best:
                    best, t = q, cand
    return np.sort(t)


def analyse(args):
    from sklearn.metrics import cohen_kappa_score
    qwk = lambda a, b: cohen_kappa_score(a, b, weights="quadratic")
    d = Path(args.out_dir)
    names = [Path(c).stem for c in args.checkpoints]
    ext = args.ext_name
    load = lambda n, s: np.load(d / f"{n}_{s}.npz")
    rows = []

    def variant(label, members, tta, thresh):
        P = {}
        for s in ("val", "test", ext):
            arr = [load(n, s) for n in members]
            P[s] = np.mean([(a["p"] + a["pf"]) / 2 if tta else a["p"] for a in arr], axis=0)
            P[s + "_y"] = arr[0]["y"]
        if thresh:
            grade = np.arange(5)
            t = fit_thresholds(P["val"] @ grade, P["val_y"], qwk)
            pred = {s: apply_thresholds(P[s] @ grade, t) for s in ("val", "test", ext)}
        else:
            t, pred = None, {s: P[s].argmax(1) for s in ("val", "test", ext)}
        r = {"varyant": label, "esikler": None if t is None else [round(float(x), 3) for x in t]}
        for s in ("val", "test", ext):
            m = classification_metrics(P[s + "_y"].tolist(), pred[s].tolist(), P[s].tolist())
            r[s] = {k: round(float(m[k]), 4) for k in ("qwk", "macro_f1", "referable_roc_auc", "ece")}
            r[s]["accuracy"] = round(float((pred[s] == P[s + "_y"]).mean()), 4)
        rows.append(r)
        print(label, {s: r[s]["qwk"] for s in ("val", "test", ext)}, flush=True)

    for n in names:
        variant(f"tek:{n}", [n], False, False)
    if args.groups:
        for g in args.groups:
            label, members = g.split("=")
            variant(label, members.split(","), True, False)
            variant(label + "+esik", members.split(","), True, True)
    variant("topluluk", names, False, False)
    variant("topluluk+TTA", names, True, False)
    variant("topluluk+TTA+esik", names, True, True)
    for n in names:
        variant(f"tek:{n}+esik", [n], False, True)
    json.dump(rows, open(d / f"ensemble_sonuc_{ext}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["dump", "analiz"])
    ap.add_argument("--checkpoints", nargs="+", required=True)
    ap.add_argument("--data-dir", default="")
    ap.add_argument("--aptos-csv", default="")
    ap.add_argument("--aptos-dir", default="")
    ap.add_argument("--out-dir", default="outputs/ensemble")
    ap.add_argument("--ext-name", default="aptos")
    ap.add_argument("--only-ext", action="store_true")
    ap.add_argument("--groups", nargs="*", default=[], help="etiket=uye1,uye2 biçiminde alt topluluklar")
    a = ap.parse_args()
    dump(a) if a.mode == "dump" else analyse(a)


if __name__ == "__main__":
    main()
