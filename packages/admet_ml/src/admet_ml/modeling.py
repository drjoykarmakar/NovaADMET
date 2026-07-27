from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor


@dataclass
class ModelBundle:
    endpoint: str
    task: str
    model: Any
    feature_columns: list[str]
    version: str
    training_domain_center: list[float]
    training_domain_scale: list[float]

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self, path)

    @classmethod
    def load(cls, path: Path) -> "ModelBundle":
        return joblib.load(path)


def train_baseline(endpoint: str, task: str, X: np.ndarray, y: np.ndarray, feature_columns: list[str], seed: int = 17) -> ModelBundle:
    if task == "classification":
        model = RandomForestClassifier(n_estimators=200, min_samples_leaf=2, class_weight="balanced", random_state=seed)
    elif task == "regression":
        model = RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=seed)
    else:
        raise ValueError(f"Unsupported task: {task}")
    model.fit(X, y)
    center = X.mean(axis=0)
    scale = X.std(axis=0)
    scale[scale == 0] = 1.0
    return ModelBundle(endpoint, task, model, feature_columns, "baseline-0.1.0", center.tolist(), scale.tolist())


def predict_with_uncertainty(bundle: ModelBundle, X: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    estimators = getattr(bundle.model, "estimators_", None)
    if bundle.task == "classification":
        point = bundle.model.predict_proba(X)[:, 1]
        if estimators:
            samples = np.vstack([est.predict_proba(X)[:, 1] for est in estimators])
        else:
            samples = np.vstack([point])
    else:
        point = bundle.model.predict(X)
        samples = np.vstack([est.predict(X) for est in estimators]) if estimators else np.vstack([point])
    lower = np.minimum(np.quantile(samples, 0.05, axis=0), point)
    upper = np.maximum(np.quantile(samples, 0.95, axis=0), point)
    return point, lower, upper


def domain_score(bundle: ModelBundle, X: np.ndarray) -> np.ndarray:
    center = np.asarray(bundle.training_domain_center)
    scale = np.asarray(bundle.training_domain_scale)
    z = np.sqrt(np.mean(((X - center) / scale) ** 2, axis=1))
    return np.exp(-z)
