"""Recompute frozen metrics from saved predictions without fitting or loading models."""
import csv
import hashlib
import json
from pathlib import Path

from phase1 import metrics

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "fake_review_detection/veracity_research/artifacts"


def check_predictions(path, group, prediction, score):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    folds = {}
    for row in rows:
        if folds.setdefault(row[group], row["fold"]) != row["fold"]:
            raise ValueError("Saved group crosses folds")
    return {"rows": len(rows), "groups": len(folds), **metrics(
        [int(row["label"]) for row in rows], [int(row[prediction]) for row in rows],
        [float(row[score]) for row in rows],
    )}


def verify():
    pilot = check_predictions(ROOT / "artifacts/fold_predictions.csv", "group", "text", "fake_margin")
    selected = check_predictions(RESEARCH / "selection_oof_predictions.csv",
                                 "leakage_group", "prediction", "fake_probability")
    assert pilot["rows"] == 100 and abs(pilot["macro_f1"] - 0.58) < 0.001
    assert selected["rows"] == 980 and abs(selected["macro_f1"] - 0.687734) < 0.000001
    hashes = {}
    for path, expected in {
        ROOT / "artifacts/model.joblib": "48d597b99b82b9d3d540479e9bdb61b1bfda8c90248c98a46b7f8c7ec49284f7",
        RESEARCH / "frozen_model.joblib": "fa0b510488b652563d643b7365cd80d7f232e769ad14a4590d8fe85a0b337516",
    }.items():
        with path.open("rb") as handle:
            digest = hashlib.file_digest(handle, "sha256").hexdigest()
        if digest != expected:
            raise ValueError(f"Unexpected digest for {path.name}")
        hashes[path.name] = digest
    return {"pilot": pilot, "selection_oof": selected, "frozen_hashes": hashes}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
