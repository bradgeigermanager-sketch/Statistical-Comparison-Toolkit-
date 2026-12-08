# Assumptions, multiplicity, and statistical validation

## 1. Assumptions are part of the method

Every statistical method has conditions under which its reference distribution, estimator, or interpretation is justified. Encode these conditions in the method specification and report their status.

Assumption categories include sampling and representativeness; independence/exchangeability; measurement scale and variable meaning; distributional form; equal or modeled variance; linearity/link adequacy; correct model specification; positivity/overlap where relevant; censoring and missingness assumptions; sample-size/asymptotic regime; convergence and numerical stability.

An assumption diagnostic cannot prove an assumption true. Some assumptions depend on design knowledge unavailable from values alone.

## 2. Diagnostics should be plural and contextual

For model-based procedures, consider residual plots, influence diagnostics, leverage, heteroscedasticity patterns, calibration, convergence, and sensitivity to influential observations. For distributional assumptions, use graphical summaries and substantive context alongside formal tests.

Do not use a normality test as a universal gatekeeper. Large samples detect minor departures; small samples may miss meaningful departures. Sampling design, estimator robustness, and inferential target matter.

## 3. Missing data and analysis populations

Record submitted observations, eligible observations, observations included by method, exclusions and reasons, missingness by field/group, imputation or weighting policy, and effective sample size where applicable.

Complete-case analysis can be biased under some missingness mechanisms. Imputation is a modeling procedure, not a harmless fill operation. Multiple imputation requires appropriate models, diagnostics, and pooling rules. Do not automatically impute without explicit policy.

## 4. Multiplicity and test families

When a plan includes multiple hypotheses, define the family and inferential goal before interpreting results.

### Family-wise error rate

Bonferroni controls FWER by comparing each p-value with alpha divided by the number of tests, or equivalently multiplying p-values by family size with truncation at one. Holm's step-down procedure is generally at least as powerful as simple Bonferroni while controlling FWER under broad dependence conditions.

### False discovery rate

Benjamini–Hochberg controls FDR under independence and certain positive dependence conditions. Other procedures may be needed under more general dependence. Name the procedure and assumptions.

### Hierarchical and selective testing

Large systems may have hierarchical families: global tests, subgroup tests, pairwise contrasts, and field-level families. Represent the hierarchy explicitly. Arbitrary post-hoc filtering and selecting favorable tests invalidates naive interpretations.

### Exploratory analysis

Exploratory comparisons may be useful without confirmatory correction, but status must be explicit. Exploratory p-values should not be presented as prespecified confirmatory evidence.

## 5. Numerical and computational validation

Test each implementation for known reference examples; limiting/boundary cases; small/large samples; ties and discrete values; zero variance and constant fields; extreme magnitudes and floating-point stability; missing/infinite values; unbalanced group sizes; sparse contingency tables; singular/near-singular covariance matrices; convergence failures; and reproducibility with fixed seeds.

Compare against trusted reference implementations or published worked examples, avoiding circular tests that compare one code path with itself.

## 6. Simulation-based validation

Simulation can evaluate type-I error, power, interval coverage, bias, and robustness under controlled data-generating processes.

For a method with nominal type-I error α, simulate datasets under the null and estimate the rejection proportion. Report Monte Carlo uncertainty; simulation is not an exact proof of validity.

Test power across plausible effects, sample sizes, distribution shapes, imbalance, missingness, dependence, and outlier conditions. Include both conditions where assumptions hold and where they are violated.

## 7. Reference datasets and golden tests

Maintain deterministic fixtures with analytically known or independently verified answers. Include balanced/unbalanced independent groups; paired/repeated observations; binary/sparse categorical tables; skewed/heavy-tailed distributions; ties/ordinal variables; cluster and temporal structures; missingness and unit mismatches; and multivariate correlated data.

Use tolerances justified by numerical precision and method behavior. Avoid exact floating-point equality unless results are exactly representable.

## 8. Method acceptance checklist

Before production readiness, require:
- precise question and estimand;
- null/alternative definition where applicable;
- mathematical description and reference;
- accepted data types and design structures;
- assumptions and limitations;
- applicability and failure rules;
- effect-size and interval policy;
- missing-data behavior;
- multiplicity integration;
- numerical implementation and edge-case tests;
- simulation or reference validation;
- reproducibility metadata;
- interpretation guidance and examples.

## 9. Result status and failure behavior

Distinguish supported inference, qualified inference, exploratory, not comparable, and not computed. A failed diagnostic must not be silently ignored. A failed method must not silently trigger a different test. An alternative can be recommended, but switching requires explicit plan choice or a transparent predeclared selection rule.

## 10. Statistical integrity

The toolkit must not equate significance with importance; non-significance with equivalence; association with causation; numeric storage with interval/ratio measurement; row separation with independence; lowest p-value with best method; or diagnostics with proof of assumptions.

These safeguards are core product behavior, not optional documentation.
