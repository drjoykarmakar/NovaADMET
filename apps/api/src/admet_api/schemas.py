from __future__ import annotations

from pydantic import BaseModel, Field


class MoleculeRequest(BaseModel):
    compound_id: str = Field(min_length=1, max_length=128)
    smiles: str = Field(min_length=1, max_length=1000)


class BatchPredictionRequest(BaseModel):
    endpoint: str
    molecules: list[MoleculeRequest] = Field(min_length=1, max_length=1000)


class PredictionResponse(BaseModel):
    compound_id: str
    endpoint: str
    value: float
    lower: float
    upper: float
    confidence: str
    in_domain: bool
    domain_score: float
    model_version: str
    warnings: list[str]


class BatchPredictionResponse(BaseModel):
    request_id: str
    predictions: list[PredictionResponse]
