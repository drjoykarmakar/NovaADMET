from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from admet_ml.features import FEATURE_COLUMNS, featurize_smiles
from admet_ml.modeling import train_baseline


def main() -> None:
    parser = argparse.ArgumentParser(description="Train baseline endpoint models from a normalized CSV.")
    parser.add_argument("--data", default="data/examples/admet_training_demo.csv")
    parser.add_argument("--output", default="artifacts/models")
    parser.add_argument("--config", default="configs/endpoints.yaml")
    args = parser.parse_args()
    frame = pd.read_csv(args.data)
    out = Path(args.output)
    for endpoint, group in frame.groupby("endpoint"):
        task = str(group["task"].iloc[0])
        X = featurize_smiles(group["smiles"].astype(str).tolist()).to_numpy()
        y = group["label"].to_numpy(dtype=float)
        if task == "classification":
            y = y.astype(int)
        bundle = train_baseline(str(endpoint), task, X, y, FEATURE_COLUMNS)
        path = out / f"{endpoint}.joblib"
        bundle.save(path)
        print(f"saved {endpoint}: {path} ({len(group)} rows)")


if __name__ == "__main__":
    main()
