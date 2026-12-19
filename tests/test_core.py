import math
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.prepare_data import extract_patient_id, resolve_missing_ids, split_records
from src.utils import (classification_metrics, expected_calibration_error,
                       multiclass_brier_score, patient_bootstrap_ci)


def test_patient_split_has_no_leakage():
    records = []
    for patient in range(30):
        label = patient % 5
        records.extend(
            [(Path(f"{patient}_left.jpg"), label, str(patient)),
             (Path(f"{patient}_right.jpg"), label, str(patient))]
        )
    splits = split_records(records, val_ratio=0.2, test_ratio=0.2, seed=42)
    patient_sets = [{row[2] for row in splits[name]} for name in ("train", "val", "test")]
    assert patient_sets[0].isdisjoint(patient_sets[1])
    assert patient_sets[0].isdisjoint(patient_sets[2])
    assert patient_sets[1].isdisjoint(patient_sets[2])
    assert extract_patient_id(Path("123_left.jpeg")) == "123"


def test_metrics():
    y_true = [0, 1, 2, 3, 4]
    y_pred = [0, 1, 2, 3, 4]
    probabilities = np.eye(5)
    metrics = classification_metrics(y_true, y_pred, probabilities)
    assert metrics["qwk"] == 1.0
    assert metrics["macro_f1"] == 1.0
    assert metrics["referable_roc_auc"] == 1.0
    undefined = classification_metrics([0, 1], [0, 1], np.eye(5)[:2])
    assert math.isnan(undefined["referable_roc_auc"])


def test_missing_id_defaults_to_error_behavior():
    records = [(Path("unknown.jpg"), 0, None)]
    try:
        resolve_missing_ids(records, "error")
    except ValueError as exc:
        assert "1 görüntü" in str(exc)
    else:
        raise AssertionError("missing patient id must fail in error mode")
    assert resolve_missing_ids(records, "warn_fallback") == 1


def test_ece_and_brier():
    y_true = [0, 1]
    perfect = np.array([[1.0, 0.0], [0.0, 1.0]])
    assert multiclass_brier_score(y_true, perfect) == 0.0
    assert expected_calibration_error(y_true, perfect, n_bins=2) == 0.0
    uncertain = np.array([[0.5, 0.5], [0.5, 0.5]])
    assert multiclass_brier_score(y_true, uncertain) == 0.5
    assert expected_calibration_error(y_true, uncertain, n_bins=2) == 0.0


def test_patient_bootstrap_shape():
    y_true = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    probabilities = np.eye(5)[y_true]
    result = patient_bootstrap_ci(y_true, y_true, probabilities, [f"p{i // 2}" for i in range(10)], n_boot=10)
    assert set(result) == {"qwk", "macro_f1", "referable_roc_auc"}
    assert all(set(interval) == {"estimate", "lower", "upper"} for interval in result.values())


if __name__ == "__main__":
    test_patient_split_has_no_leakage()
    test_metrics()
    test_missing_id_defaults_to_error_behavior()
    test_ece_and_brier()
    test_patient_bootstrap_shape()
    print("OK: core tests")
