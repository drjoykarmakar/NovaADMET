from __future__ import annotations

import numpy as np
from sklearn.metrics import balanced_accuracy_score, brier_score_loss, mean_absolute_error, mean_squared_error, precision_recall_curve, roc_auc_score


def classification_metrics(y_true: np.ndarray, probability: np.ndarray) -> dict[str, float]:
    prediction = (probability >= 0.5).astype(int)
    precision, recall, _ = precision_recall_curve(y_true, probability)
    pr_auc = float(np.trapz(precision[::-1], recall[::-1]))
    return {
        "roc_auc": float(roc_auc_score(y_true, probability)),
        "pr_auc": pr_auc,
        "balanced_accuracy": float(balanced_accuracy_score(y_true, prediction)),
        "brier_score": float(brier_score_loss(y_true, probability)),
    }


def regression_metrics(y_true: np.ndarray, prediction: np.ndarray) -> dict[str, float]:
    residual = y_true - prediction
    total = np.sum((y_true - np.mean(y_true)) ** 2)
    return {
        "mae": float(mean_absolute_error(y_true, prediction)),
        "rmse": float(mean_squared_error(y_true, prediction) ** 0.5),
        "r2": float(1 - np.sum(residual**2) / total) if total else 0.0,
        "spearman": float(np.corrcoef(np.argsort(np.argsort(y_true)), np.argsort(np.argsort(prediction)))[0, 1]),
    }
