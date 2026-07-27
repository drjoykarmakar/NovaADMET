from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import pandas as pd

from .chemistry import standardize_smiles


@dataclass(frozen=True)
class ValidationIssue:
    row: int
    field: str
    code: str
    message: str
    severity: str = "error"


@dataclass(frozen=True)
class ValidationResult:
    clean: pd.DataFrame
    issues: tuple[ValidationIssue, ...]

    @property
    def ok(self) -> bool:
        return not any(i.severity == "error" for i in self.issues)


def validate_measurements(frame: pd.DataFrame, allowed_endpoints: Iterable[str]) -> ValidationResult:
    required = {"compound_id", "smiles", "endpoint", "value", "unit"}
    missing = required - set(frame.columns)
    if missing:
        issues = tuple(ValidationIssue(-1, col, "missing_column", f"Missing required column: {col}") for col in sorted(missing))
        return ValidationResult(frame.copy(), issues)

    allowed = set(allowed_endpoints)
    clean = frame.copy()
    issues: list[ValidationIssue] = []
    canonical: list[str | None] = []
    for idx, row in clean.iterrows():
        mol = standardize_smiles(str(row["smiles"]))
        canonical.append(mol.canonical_smiles if mol.valid else None)
        if not mol.valid:
            issues.append(ValidationIssue(int(idx), "smiles", "invalid_smiles", "SMILES could not be parsed"))
        if str(row["endpoint"]) not in allowed:
            issues.append(ValidationIssue(int(idx), "endpoint", "unknown_endpoint", f"Unsupported endpoint: {row['endpoint']}"))
        try:
            float(row["value"])
        except (TypeError, ValueError):
            issues.append(ValidationIssue(int(idx), "value", "non_numeric", "Measurement value must be numeric"))
    clean["canonical_smiles"] = canonical
    return ValidationResult(clean, tuple(issues))
