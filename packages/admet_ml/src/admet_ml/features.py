from __future__ import annotations

import numpy as np
import pandas as pd

from admet_core.chemistry import lightweight_descriptors

FEATURE_COLUMNS = ["mw", "logp", "tpsa", "hbd", "hba", "rotatable_bonds", "heavy_atoms"]


def featurize_smiles(smiles: list[str]) -> pd.DataFrame:
    rows = [lightweight_descriptors(s) for s in smiles]
    return pd.DataFrame(rows, columns=FEATURE_COLUMNS).replace([np.inf, -np.inf], np.nan).fillna(0.0)
