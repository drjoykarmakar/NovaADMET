from __future__ import annotations

from pathlib import Path
from uuid import uuid4

import numpy as np

from admet_core.chemistry import standardize_smiles
from admet_ml.features import FEATURE_COLUMNS, featurize_smiles
from admet_ml.modeling import ModelBundle, domain_score, predict_with_uncertainty, train_baseline

from .schemas import BatchPredictionRequest, BatchPredictionResponse, PredictionResponse
from .settings import settings


def _demo_bundle(endpoint: str) -> ModelBundle:
    # Deterministic synthetic model so the starter runs before real endpoint data is supplied.
    smiles = ["CCO", "CCN", "c1ccccc1", "CC(=O)O", "CCCl", "CCBr", "CCCC", "CCOC", "CN(C)C", "O=C(O)c1ccccc1"] * 6
    X = featurize_smiles(smiles).to_numpy()
    rng = np.random.default_rng(17)
    y = ((X[:, 1] + 0.02 * X[:, 0] + rng.normal(0, 0.3, len(X))) > 1.8).astype(int)
    return train_baseline(endpoint, "classification", X, y, FEATURE_COLUMNS)


def get_bundle(endpoint: str) -> ModelBundle:
    path = Path(settings.model_dir) / f"{endpoint}.joblib"
    return ModelBundle.load(path) if path.exists() else _demo_bundle(endpoint)


def predict_batch(payload: BatchPredictionRequest) -> BatchPredictionResponse:
    standardized = [standardize_smiles(m.smiles) for m in payload.molecules]
    if any(not m.valid for m in standardized):
        invalid = [payload.molecules[i].compound_id for i, m in enumerate(standardized) if not m.valid]
        raise ValueError(f"Invalid SMILES for compounds: {', '.join(invalid)}")
    Xdf = featurize_smiles([m.canonical_smiles for m in standardized])
    bundle = get_bundle(payload.endpoint)
    point, lower, upper = predict_with_uncertainty(bundle, Xdf.to_numpy())
    scores = domain_score(bundle, Xdf.to_numpy())
    predictions = []
    for i, molecule in enumerate(payload.molecules):
        score = float(scores[i])
        confidence = "high" if score >= 0.75 else "medium" if score >= 0.45 else "low"
        warnings = list(standardized[i].warnings)
        if score < 0.45:
            warnings.append("outside_or_near_edge_of_training_domain")
        predictions.append(PredictionResponse(
            compound_id=molecule.compound_id, endpoint=payload.endpoint, value=float(point[i]),
            lower=float(lower[i]), upper=float(upper[i]), confidence=confidence,
            in_domain=score >= 0.45, domain_score=score, model_version=bundle.version, warnings=warnings))
    return BatchPredictionResponse(request_id=str(uuid4()), predictions=predictions)
