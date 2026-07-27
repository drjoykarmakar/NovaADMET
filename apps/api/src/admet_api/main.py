from fastapi import Depends, FastAPI, Header, HTTPException

from .schemas import BatchPredictionRequest, BatchPredictionResponse
from .service import predict_batch
from .settings import settings

app = FastAPI(
    title="ADMET Prediction Platform API",
    version="0.1.0",
    description="Evidence-first ADMET prediction with uncertainty and applicability-domain reporting.",
)


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    if settings.env != "local" and x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "admet-api", "version": "0.1.0"}


@app.get("/v1/endpoints")
def endpoints() -> dict[str, list[dict[str, str]]]:
    return {"endpoints": [
        {"id": "herg", "task": "classification", "status": "demo"},
        {"id": "cyp3a4", "task": "classification", "status": "demo"},
        {"id": "microsomal_clint", "task": "regression", "status": "planned"},
        {"id": "solubility", "task": "regression", "status": "planned"},
    ]}


@app.post("/v1/predictions", response_model=BatchPredictionResponse, dependencies=[Depends(require_api_key)])
def predictions(payload: BatchPredictionRequest) -> BatchPredictionResponse:
    try:
        return predict_batch(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
