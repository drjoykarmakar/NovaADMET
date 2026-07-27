# Architecture

## Design goals

The platform separates chemical truth, endpoint data, model inference, and explanatory presentation. No language model is allowed to invent measurements or model outputs. Every prediction references an immutable model version and returns an applicability-domain signal.

## Runtime components

```mermaid
flowchart LR
    UI[Scientific workspace] --> API[FastAPI gateway]
    API --> VAL[Structure and request validation]
    VAL --> FEAT[Feature service]
    FEAT --> REG[Model registry]
    REG --> INF[Endpoint inference]
    INF --> UNC[Uncertainty and domain service]
    UNC --> API
    API --> AUDIT[(Audit database)]
    API --> OBJ[(Object store)]
    PIPE[Training pipeline] --> REG
    DATA[Curated assay data] --> PIPE
```

## Bounded contexts

- **Compound registry:** source and standardized structures, salts, stereochemistry, identifiers.
- **Assay registry:** endpoint definitions, methods, units, species, matrix, protocol versions.
- **Dataset registry:** immutable data snapshots with lineage and quality reports.
- **Model registry:** model artifact, code commit, environment, endpoint, training data and metrics.
- **Prediction service:** synchronous batches initially; queued jobs for large files.
- **Audit service:** who predicted what, when, using which model and inputs.

## Production evolution

The starter intentionally uses in-process inference. At scale, split model execution into isolated workers, use a queue, store artifacts in object storage, and enforce tenant-scoped authorization at every boundary.
