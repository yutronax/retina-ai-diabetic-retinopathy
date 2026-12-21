"""Kaggle'dan indirilen ham veri setini (sınıf-başına klasör yapısı) train/val/test
olarak böler ve data/splits/{train,val,test}/<sınıf>/ altına kopyalar/sembolik link yapar.

Kullanım:
    python -m src.prepare_data --raw-dir data/raw --out-dir data/splits
"""

import argparse
import csv
import json
import logging
import platform
import random
import re
import shutil
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import pandas as pd
import yaml
from sklearn.model_selection import GroupShuffleSplit, StratifiedGroupKFold

IMAGE_EXTS = {".jpg", ".jpeg", ".png"}
LOGGER = logging.getLogger(__name__)


def find_class_dirs(raw_dir: Path) -> list[Path]:
    # Hem "raw_dir/train/<sınıf>" hem de doğrudan "raw_dir/<sınıf>" yapısını destekler.
    candidate = raw_dir / "train"
    base = candidate if candidate.is_dir() else raw_dir
    class_dirs = [d for d in sorted(base.iterdir()) if d.is_dir()]
    if not class_dirs:
        raise FileNotFoundError(
            f"{base} altında sınıf klasörü bulunamadı. Beklenen yapı: <raw_dir>/train/<sınıf_adı>/*.jpg"
        )
    return class_dirs


def split_files(files: list[Path], val_ratio: float, test_ratio: float, seed: int):
    rng = random.Random(seed)
    files = files[:]
    rng.shuffle(files)
    n = len(files)
    n_val = int(n * val_ratio)
    n_test = int(n * test_ratio)
    val_files = files[:n_val]
    test_files = files[n_val : n_val + n_test]
    train_files = files[n_val + n_test :]
    return train_files, val_files, test_files


def extract_patient_id(path: Path) -> str | None:
    """Extract common EyePACS-style patient id, e.g. 123_left -> 123."""
    match = re.match(r"^(.+?)[_-](?:left|right)(?:[._-].*)?$", path.stem, re.IGNORECASE)
    return match.group(1) if match else None


def load_patient_map(csv_path: str | None, image_column: str | None, patient_column: str | None):
    if not csv_path:
        return {}
    frame = pd.read_csv(csv_path)
    image_column = image_column or next(
        (c for c in ("image", "image_id", "filename", "id_code") if c in frame.columns), None
    )
    patient_column = patient_column or next(
        (c for c in ("patient_id", "patient", "subject_id") if c in frame.columns), None
    )
    if not image_column or not patient_column:
        raise ValueError("CSV için görüntü ve hasta kimliği sütunları bulunamadı; seçeneklerle belirtin.")
    return {
        Path(str(image)).stem: str(patient)
        for image, patient in zip(frame[image_column], frame[patient_column])
        if pd.notna(image) and pd.notna(patient)
    }


def _group_split_indices(labels, groups, holdout_ratio: float, seed: int):
    if holdout_ratio <= 0:
        return list(range(len(labels))), []
    n_splits = max(2, round(1 / holdout_ratio))
    try:
        splitter = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=seed)
        train_idx, holdout_idx = next(splitter.split(labels, labels, groups))
    except ValueError:
        splitter = GroupShuffleSplit(n_splits=1, test_size=holdout_ratio, random_state=seed)
        train_idx, holdout_idx = next(splitter.split(labels, labels, groups))
    return train_idx.tolist(), holdout_idx.tolist()


def split_records(records, val_ratio: float, test_ratio: float, seed: int):
    labels = [row[1] for row in records]
    groups = [row[2] for row in records]
    train_val_idx, test_idx = _group_split_indices(labels, groups, test_ratio, seed)
    remaining = [records[i] for i in train_val_idx]
    relative_val = val_ratio / (1 - test_ratio)
    rem_labels = [row[1] for row in remaining]
    rem_groups = [row[2] for row in remaining]
    train_idx, val_idx = _group_split_indices(rem_labels, rem_groups, relative_val, seed + 1)
    return {
        "train": [remaining[i] for i in train_idx],
        "val": [remaining[i] for i in val_idx],
        "test": [records[i] for i in test_idx],
    }


def resolve_missing_ids(records, on_missing_id: str):
    missing = sum(row[2] is None for row in records)
    LOGGER.info("Kimliği çıkarılamayan görüntü sayısı: %d", missing)
    if missing and on_missing_id == "error":
        raise ValueError(f"{missing} görüntü için hasta kimliği çıkarılamadı")
    if missing and on_missing_id == "warn_fallback":
        LOGGER.warning("%d kimliksiz görüntü nedeniyle sınıf-bazlı rastgele bölmeye düşülüyor.", missing)
    if on_missing_id not in {"error", "warn_fallback"}:
        raise ValueError("split.on_missing_id yalnızca error veya warn_fallback olabilir")
    return missing


def write_reproducibility_files(out_dir: Path, splits, class_dirs, seed: int):
    with open(out_dir / "split_manifest.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["file", "patient_id", "label", "split"])
        writer.writeheader()
        for split, rows in splits.items():
            for src, label, patient_id in rows:
                writer.writerow({"file": str(src), "patient_id": patient_id or "",
                                 "label": class_dirs[label].name, "split": split})
    versions = {"seed": seed, "python": platform.python_version()}
    for package in ("torch", "torchvision", "scikit-learn"):
        try:
            versions["sklearn" if package == "scikit-learn" else package] = version(package)
        except PackageNotFoundError:
            versions["sklearn" if package == "scikit-learn" else package] = None
    with open(out_dir / "reproducibility.json", "w", encoding="utf-8") as handle:
        json.dump(versions, handle, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--test-ratio", type=float, default=0.15)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--copy", action="store_true", help="Sembolik link yerine dosyaları kopyala")
    parser.add_argument("--csv", help="İsteğe bağlı görüntü-hasta eşleme CSV'si")
    parser.add_argument("--image-column")
    parser.add_argument("--patient-column")
    parser.add_argument("--config", default="configs/config.yaml")
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    out_dir = Path(args.out_dir)
    class_dirs = find_class_dirs(raw_dir)
    with open(args.config, "r", encoding="utf-8") as handle:
        cfg = yaml.safe_load(handle) or {}
    on_missing_id = cfg.get("split", {}).get("on_missing_id", "error")

    for split in ("train", "val", "test"):
        for cls_dir in class_dirs:
            (out_dir / split / cls_dir.name).mkdir(parents=True, exist_ok=True)

    patient_map = load_patient_map(args.csv, args.image_column, args.patient_column)
    records = []
    for label, cls_dir in enumerate(class_dirs):
        for src in sorted(cls_dir.iterdir()):
            if src.suffix.lower() not in IMAGE_EXTS:
                continue
            patient_id = patient_map.get(src.stem) or extract_patient_id(src)
            records.append((src, label, patient_id))

    missing_count = resolve_missing_ids(records, on_missing_id)
    if records and not missing_count:
        splits = split_records(records, args.val_ratio, args.test_ratio, args.seed)
        LOGGER.info("Hasta bazlı grup bölmesi kullanıldı (%d hasta).", len({r[2] for r in records}))
    else:
        splits = {"train": [], "val": [], "test": []}
        for label, cls_dir in enumerate(class_dirs):
            rows = [r for r in records if r[1] == label]
            train_files, val_files, test_files = split_files([r[0] for r in rows], args.val_ratio, args.test_ratio, args.seed)
            for name, files in (("train", train_files), ("val", val_files), ("test", test_files)):
                splits[name].extend((src, label, None) for src in files)

    summary = {cls_dir.name: [0, 0, 0] for cls_dir in class_dirs}
    for split_index, split in enumerate(("train", "val", "test")):
        for src, label, _ in splits[split]:
                dest_dir = out_dir / split / class_dirs[label].name
                dest = dest_dir / src.name
                if dest.exists():
                    continue
                if args.copy:
                    shutil.copy2(src, dest)
                else:
                    try:
                        dest.symlink_to(src.resolve())
                    except OSError:
                        # Windows'ta sembolik link izni yoksa kopyalamaya düş
                        shutil.copy2(src, dest)

                summary[class_dirs[label].name][split_index] += 1

    write_reproducibility_files(out_dir, splits, class_dirs, args.seed)

    print(f"{'Sınıf':<20} {'train':>8} {'val':>8} {'test':>8}")
    for cls_name, (n_train, n_val, n_test) in summary.items():
        print(f"{cls_name:<20} {n_train:>8} {n_val:>8} {n_test:>8}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    main()
