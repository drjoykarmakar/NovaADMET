import numpy as np

from admet_ml.modeling import domain_score, predict_with_uncertainty, train_baseline


def test_classifier_prediction_and_domain() -> None:
    rng = np.random.default_rng(2)
    X = rng.normal(size=(60, 4))
    y = (X[:, 0] > 0).astype(int)
    bundle = train_baseline("demo", "classification", X, y, ["a", "b", "c", "d"])
    p, lo, hi = predict_with_uncertainty(bundle, X[:3])
    score = domain_score(bundle, X[:3])
    assert p.shape == lo.shape == hi.shape == (3,)
    assert np.all(lo <= hi)
    assert np.all((score >= 0) & (score <= 1))
