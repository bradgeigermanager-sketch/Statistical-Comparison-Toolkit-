# Robustness and Sensitivity Analysis

## 1. Purpose

Robustness and sensitivity analysis examine whether conclusions depend materially on modeling choices, data decisions, assumptions, influential observations, or uncertain mappings.

A robustness analysis changes an analysis choice while attempting to preserve the scientific question. A sensitivity analysis varies an assumption or uncertainty that cannot be resolved directly from the available data. These concepts overlap, but should be labeled precisely.

## 2. Sensitivity dimensions

The toolkit should support planned evaluation of:
- influential observations and outliers;
- transformations and scale choices;
- distributional and model assumptions;
- variance and dependence structures;
- missing-data assumptions and imputation models;
- semantic correspondence uncertainty;
- measurement error;
- prior distributions and Bayesian model choices;
- feature selection and tuning;
- weight trimming or calibration choices;
- time windows and subgroup definitions;
- alternative estimands and practical-equivalence margins.

Not every variation is a legitimate sensitivity analysis. Changing the estimand should be reported as a different question, not merely another model specification.

## 3. Analysis multiverse

A comparison plan may contain a finite, justified set of analysis specifications. Each specification must record what changes, why it is defensible, whether it was prespecified, and whether it was selected after seeing outcomes.

Do not search a large space of specifications and report only the most favorable result. If many variants are explored, account for selection and multiplicity or label the work exploratory.

## 4. Influence and outlier analysis

Use method-appropriate influence diagnostics, leverage, residuals, robust summaries, and leave-one-out or leave-cluster-out analyses. Outlier flags are not automatic deletion instructions. Distinguish data errors from valid rare observations.

Any exclusion requires a rule, rationale, and audit trail. Report results with and without influential observations when this materially affects interpretation.

## 5. Robust estimators

Robust estimators may reduce sensitivity to certain departures, but each protects against particular contamination or model deviations. Examples include trimmed means, median-based summaries, M-estimators, robust regression, rank procedures, and robust covariance estimators.

“Robust” is not a universal guarantee. State the contamination model, breakdown properties where known, efficiency tradeoffs, and target parameter. A robust estimator can target a different quantity from the classical estimator.

## 6. Sensitivity to unobserved factors and assumptions

Some assumptions are not testable from observed data. The toolkit should provide structured sensitivity interfaces for unmeasured confounding, MNAR missingness, prior choice, measurement error, and model misspecification where valid methods exist.

Sensitivity parameters must have interpretable meanings and plausible ranges supplied or approved by the analyst. Do not invent plausible ranges automatically.

## 7. Comparing results across specifications

Do not compare p-values alone. Compare target estimates, intervals, direction, practical magnitude, diagnostics, and decision implications. If specifications target different estimands or populations, make that distinction explicit and avoid a single pooled “robustness score.”

A result may be robust in direction but not magnitude, or stable in point estimate but uncertain. Summaries should preserve these distinctions.

## 8. Validation and reporting

Test sensitivity tooling with simulated data where the true data-generating process and perturbations are known. Verify reproducibility, correct labeling of prespecified versus exploratory variants, and complete retention of all executed specifications.

Report the base analysis, variants, changed assumptions, rationale, outcomes, and limitations. Production tools must not silently discard unfavorable variants or choose a preferred specification based on statistical significance.
