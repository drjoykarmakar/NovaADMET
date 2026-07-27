from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class TaskType(StrEnum):
    CLASSIFICATION = "classification"
    REGRESSION = "regression"


@dataclass(frozen=True)
class EndpointSpec:
    id: str
    display_name: str
    task: TaskType
    unit: str | None = None
    adverse_class: int | None = None
    threshold: float | None = None
    transform: str | None = None
    description: str = ""


@dataclass(frozen=True)
class MoleculeInput:
    compound_id: str
    smiles: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Prediction:
    compound_id: str
    endpoint: str
    value: float
    lower: float | None
    upper: float | None
    confidence: str
    in_domain: bool
    nearest_neighbor_similarity: float | None
    model_version: str
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class PredictionBatch:
    predictions: tuple[Prediction, ...]
    request_id: str
