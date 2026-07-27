from __future__ import annotations

from dataclasses import dataclass
import hashlib
import math
import re


@dataclass(frozen=True)
class StandardizedMolecule:
    original_smiles: str
    canonical_smiles: str
    structure_hash: str
    valid: bool
    warnings: tuple[str, ...]


def _fallback_validate(smiles: str) -> bool:
    if not smiles or len(smiles) > 1000 or any(ch.isspace() for ch in smiles):
        return False
    allowed = re.compile(r"^[A-Za-z0-9@+\-\[\]\(\)=#$%.:/\\]+$")
    return bool(allowed.match(smiles)) and smiles.count("(") == smiles.count(")")


def standardize_smiles(smiles: str) -> StandardizedMolecule:
    """Standardize with RDKit when installed; otherwise use a deterministic safe fallback.

    The fallback is intentionally not chemistry-grade. Production deployments should install
    the `chem` extra and validate the exact normalization policy with project chemists.
    """
    raw = smiles.strip()
    warnings: list[str] = []
    try:
        from rdkit import Chem
        from rdkit.Chem.MolStandardize import rdMolStandardize

        mol = Chem.MolFromSmiles(raw)
        if mol is None:
            return StandardizedMolecule(raw, raw, "", False, ("invalid_smiles",))
        mol = rdMolStandardize.Cleanup(mol)
        parent = rdMolStandardize.FragmentParent(mol)
        uncharger = rdMolStandardize.Uncharger()
        parent = uncharger.uncharge(parent)
        canonical = Chem.MolToSmiles(parent, canonical=True, isomericSmiles=True)
    except ImportError:
        if not _fallback_validate(raw):
            return StandardizedMolecule(raw, raw, "", False, ("invalid_smiles",))
        canonical = raw
        warnings.append("rdkit_not_installed_fallback_used")
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    return StandardizedMolecule(raw, canonical, digest, True, tuple(warnings))


def lightweight_descriptors(smiles: str) -> dict[str, float]:
    """Return deterministic descriptors, using RDKit if available.

    Fallback descriptors exist only to keep the starter project runnable in minimal CI.
    They must never be presented as validated physicochemical estimates.
    """
    try:
        from rdkit import Chem
        from rdkit.Chem import Descriptors, Lipinski

        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            raise ValueError("Invalid SMILES")
        return {
            "mw": float(Descriptors.MolWt(mol)),
            "logp": float(Descriptors.MolLogP(mol)),
            "tpsa": float(Descriptors.TPSA(mol)),
            "hbd": float(Lipinski.NumHDonors(mol)),
            "hba": float(Lipinski.NumHAcceptors(mol)),
            "rotatable_bonds": float(Lipinski.NumRotatableBonds(mol)),
            "heavy_atoms": float(Lipinski.HeavyAtomCount(mol)),
        }
    except ImportError:
        atoms = re.findall(r"Cl|Br|[A-Z][a-z]?", smiles)
        hetero = sum(a not in {"C", "H"} for a in atoms)
        rings = sum(ch.isdigit() for ch in smiles) / 2
        return {
            "mw": float(len(atoms) * 12 + hetero * 4),
            "logp": float(max(-2, min(8, smiles.count("C") / 5 - hetero / 3))),
            "tpsa": float(hetero * 20),
            "hbd": float(smiles.count("N") + smiles.count("O")) / 3,
            "hba": float(hetero),
            "rotatable_bonds": float(max(0, smiles.count("-") - int(rings))),
            "heavy_atoms": float(len(atoms)),
        }
