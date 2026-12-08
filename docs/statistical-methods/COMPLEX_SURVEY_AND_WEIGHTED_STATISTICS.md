# Complex Survey and Weighted Statistics

## 1. Purpose

This specification defines how the toolkit represents and compares data collected under unequal-probability sampling, stratification, clustering, finite-population designs, and other weighted sampling schemes. Survey design is part of the estimator and its uncertainty—not an optional formatting attribute.

The toolkit must not treat every numeric weight as interchangeable. A field named `weight` is insufficient metadata to determine a valid analysis.

## 2. Weight semantics

Distinguish at least:

- **Sampling / inverse-probability weights:** represent inverse inclusion probabilities, possibly adjusted for nonresponse or calibration.
- **Frequency weights:** represent replicated counts of observational units under a model where that interpretation is valid.
- **Analytic / precision weights:** encode relative measurement precision or inverse error variance under a specified model.
- **Exposure weights or offsets:** represent time, population at risk, or another denominator in rate models; they are not generic sampling weights.
- **Calibration / post-stratification weights:** adjust weighted sample totals to known population margins.
- **Replicate weights:** encode repeated design-consistent variance calculations, such as jackknife, BRR, or bootstrap replicates.

Each weight declaration must include its type, construction, target population or model, normalization convention, zero/negative-value policy, and provenance. Do not convert between types without a documented statistical justification.

## 3. Survey design representation

A survey design may include:

- inclusion probabilities or base weights;
- strata identifiers;
- primary and later-stage sampling-unit identifiers;
- finite-population sizes or sampling fractions;
- nonresponse adjustments;
- calibration margins and controls;
- replicate weights and replicate scaling factors;
- domain/subpopulation definitions;
- replacement and sampling-without-replacement details.

Missing design metadata must be marked unknown. The system must not infer a simple random sample from a flat table.

## 4. Estimands and estimators

The analysis must declare whether the target is a finite-population total, mean, proportion, ratio, domain estimate, regression parameter, or another population quantity.

For a basic weighted mean, one common estimator is the Hájek ratio estimator:

\[
\widehat{\mu}_w=\frac{\sum_i w_i y_i}{\sum_i w_i}.
\]

A Horvitz–Thompson total estimator has the form:

\[
\widehat{T}_{HT}=\sum_{i\in s}\frac{y_i}{\pi_i},
\]

where \(\pi_i\) is the inclusion probability. These estimators target different quantities and have different properties. The registry must identify the exact estimator rather than report a generic “weighted mean.”

Variance estimation must reflect the design. Options include Taylor linearization, design-specific replicate weights, and supported design-based resampling. Ordinary iid standard errors are not an acceptable default for clustered or stratified survey samples.

## 5. Comparisons across populations and domains

Before comparing groups, determine whether group estimates refer to the same target population, time period, domain definition, and weighting basis. Comparisons of independently calibrated estimates may need covariance information when samples overlap or share design features.

Domain estimates should use design-consistent subpopulation methods rather than automatically dropping all out-of-domain observations when that would alter variance estimation.

## 6. Diagnostics and safeguards

Validate:
- positive and finite weights where required;
- extreme weights and influential observations;
- effective sample-size summaries, clearly labeled as diagnostics rather than universal replacements for design degrees of freedom;
- stratum and cluster counts;
- singleton-stratum handling policy;
- calibration balance;
- replicate-weight completeness and scaling;
- domain sample support;
- consistency of weight meaning across compared datasets.

Do not silently trim, cap, normalize, or calibrate weights. Each transformation changes the estimator or target and must be explicitly planned and recorded.

## 7. Missingness and nonresponse

Nonresponse adjustments do not automatically solve nonresponse bias. Record the adjustment model and assumptions. Missing-data procedures must be compatible with the survey design and weights; ordinary imputation or complete-case analysis can distort design-based inference if applied without regard to strata, clusters, and weights.

## 8. Registry candidates

Candidate method families include weighted totals and means, design-based proportions, ratio estimators, domain estimation, design-based regression, Taylor-linearized variance, replicate-weight variance, and design-adjusted comparisons.

Each method needs a distinct method identifier and contract specifying its target, supported design, variance method, degrees-of-freedom treatment, and diagnostics.

## 9. Validation

Use authoritative survey examples and reference calculations covering stratification, clustering, unequal inclusion probabilities, finite-population corrections, calibration, replicate weights, domain estimation, and overlapping samples. Simulation should examine bias and interval coverage under designs both correctly and incorrectly specified.

## 10. Production boundary

Weighted analysis is production-eligible only when the weight semantics and design metadata are sufficiently specified. If only a generic weight column is present, the toolkit may provide descriptive diagnostics but must not claim design-correct population inference.
