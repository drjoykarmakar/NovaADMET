# Model validation protocol

## Required evaluation levels

1. **Data integrity:** structures, units, duplicates, censored values and endpoint mappings.
2. **Retrospective internal validation:** scaffold/series and temporal splits, not random split alone.
3. **External validation:** data from a different source or organization.
4. **Prospective validation:** predictions fixed before experiments are run.
5. **Operational monitoring:** drift, domain coverage, calibration and error by chemical series.

## Classification endpoints

Report ROC-AUC, PR-AUC, balanced accuracy, sensitivity, specificity, MCC, Brier score, calibration curve and confusion matrices at decision-relevant thresholds. PR-AUC is important when adverse outcomes are rare.

## Regression endpoints

Report MAE, RMSE, R², rank correlation, residual plots, error by value range, error by scaffold and empirical coverage of prediction intervals.

## Applicability domain

Every prediction must report whether the query lies inside the supported chemical domain. A production implementation should combine feature-space distance, nearest-neighbor similarity, ensemble disagreement and endpoint-specific coverage rules.

## Release gate

A model may be promoted only when:
- dataset and feature lineage are complete;
- predefined metrics meet endpoint-specific acceptance criteria;
- calibration and interval coverage are acceptable;
- no material subgroup regression is unexplained;
- scientific and engineering reviewers approve the model card.
