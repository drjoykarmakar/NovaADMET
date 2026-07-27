from admet_core.chemistry import lightweight_descriptors, standardize_smiles


def test_standardize_is_deterministic() -> None:
    first = standardize_smiles("CCO")
    second = standardize_smiles("CCO")
    assert first.valid
    assert first.structure_hash == second.structure_hash


def test_descriptors_have_expected_keys() -> None:
    result = lightweight_descriptors("CCO")
    assert {"mw", "logp", "tpsa", "hbd", "hba", "rotatable_bonds", "heavy_atoms"} <= result.keys()
