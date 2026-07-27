from __future__ import annotations

import numpy as np


def deterministic_group_split(groups: list[str], test_fraction: float = 0.2) -> tuple[np.ndarray, np.ndarray]:
    """Deterministic group holdout suitable as a baseline for scaffold/series labels."""
    unique = sorted(set(groups))
    n_test = max(1, int(round(len(unique) * test_fraction)))
    test_groups = set(unique[-n_test:])
    train = np.array([g not in test_groups for g in groups])
    test = ~train
    return train, test
