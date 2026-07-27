from pathlib import Path

REQUIRED = [
    "README.md", "pyproject.toml", "docker-compose.yml", "configs/endpoints.yaml",
    "apps/api/src/admet_api/main.py", "packages/admet_core/src/admet_core/chemistry.py",
    "packages/admet_ml/src/admet_ml/modeling.py", "docs/architecture.md", "docs/model-validation.md",
]
root = Path(__file__).resolve().parents[1]
missing = [p for p in REQUIRED if not (root / p).exists()]
if missing:
    raise SystemExit(f"Missing required files: {missing}")
print(f"Repository check passed: {len(REQUIRED)} required files found.")
