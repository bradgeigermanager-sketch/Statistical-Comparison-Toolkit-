# Predictive Calibration and Uncertainty Evaluation

## 1. Purpose

This specification defines how the toolkit compares predictive systems beyond a single accuracy or loss score. It addresses calibration, probabilistic forecasts, prediction intervals, distributional predictions, and uncertainty quality.

Prediction quality and inferential uncertainty about a population parameter are distinct. A confidence interval for a regression coefficient is not a prediction interval for a future observation.

## 2. Evaluation design

Every predictive comparison must specify:
- prediction target and forecast horizon;
- prediction unit and intended deployment population;
- training, tuning, and evaluation partitions;
- temporal, group, spatial, or cluster structure;
- outcome availability and leakage controls;
- loss or scoring rule;
- baseline and comparator models;
- uncertainty estimation procedure.

Evaluation splits must reflect the intended deployment setting. Random splitting can leak information when observations are repeated, grouped, spatially dependent, or time-ordered.

## 3. Point prediction

For point predictions, report metrics suited to the target, such as mean absolute error, mean squared error / root mean squared error, or task-specific losses. Metrics have different scale sensitivity and penalize errors differently.

Do not rank models by metrics calculated on different evaluation populations or incompatible target transformations without explicit justification.

## 4. Probabilistic prediction and proper scoring

Probabilistic predictions should be evaluated using proper scoring rules where applicable, including log score and Brier score for supported outcomes, and suitable continuous-distribution scores such as CRPS.

A proper scoring rule rewards honest probabilistic forecasts in expectation under its conditions. The score and outcome representation must be specified. Calibration and sharpness should be examined together: a forecast can be calibrated but uninformative, or sharp but miscalibrated.

## 5. Calibration

For binary outcomes, calibration compares predicted probabilities with observed event frequencies. Reliability diagrams, calibration intercept/slope, and suitable summary measures may be used with uncertainty.

For continuous outcomes, calibration can be assessed through probability integral transform diagnostics, quantile calibration, or other distribution-specific checks.

Calibration is population- and time-dependent. A model calibrated on one evaluation sample may not remain calibrated after distribution shift. Calibration adjustments must be fit on data separate from the final evaluation data.

## 6. Prediction intervals and distributional uncertainty

Evaluate prediction interval coverage and width at declared nominal levels, including subgroup and conditional coverage where appropriate. Marginal coverage does not guarantee conditional coverage for every subgroup or input region.

For predictive distributions, assess calibration, sharpness, tail behavior, and scoring performance. For conformal methods, state exchangeability assumptions, split or cross-fitting design, and whether guarantees are marginal or conditional.

## 7. Comparing predictive models

Use paired comparisons when models make predictions on the same evaluation units. Preserve pairing in bootstrap or other uncertainty procedures. For cross-validation, account for dependence among folds and repeated training sets; naive tests treating folds as independent observations are generally invalid.

Report score differences with uncertainty and practical thresholds. A small score advantage may not be operationally meaningful. Do not interpret predictive superiority as causal superiority or scientific explanation.

## 8. Data shift and subgroup evaluation

Evaluate temporal, covariate, label, and concept shift where relevant. Subgroup analyses need adequate sample support and multiplicity awareness. Report changes in calibration and performance across groups without implying that a single aggregate metric guarantees subgroup reliability.

## 9. Validation and reporting

Use held-out data, temporal backtests, or other design-appropriate evaluation. Prevent preprocessing, feature selection, tuning, and calibration leakage. Report data splits, model versions, scoring rules, uncertainty method, calibration diagnostics, interval coverage, subgroup results, and deployment assumptions.

## 10. Production boundary

Predictive evaluation methods must require a declared evaluation design and leakage checks. A model cannot be labeled better solely because its training score is higher, and a prediction interval cannot be called calibrated based on its nominal construction alone. Production release requires reproducible evaluation and monitoring plans.
