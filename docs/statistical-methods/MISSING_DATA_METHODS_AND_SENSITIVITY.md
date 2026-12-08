# Missing-Data Methods and Sensitivity Analysis

## 1. Purpose

This specification defines how the toolkit describes missingness, constructs analysis populations, selects eligible methods, and evaluates sensitivity to missing-data assumptions.

Missingness is not merely a null-value cleanup task. It can alter the target population, induce selection bias, reduce precision, and change the validity of estimates and tests.

## 2. Missingness representation

Distinguish at minimum:
- structurally not applicable;
- not collected or not observed;
- refused / withheld;
- below or above detection limit;
- censored or interval-censored;
- lost to follow-up;
- invalid or failed measurement;
- unknown reason.

Do not collapse these states into one generic null when the reason is known. Preserve the original value, missingness indicator, reason, source, and transformation history.

## 3. Missingness mechanisms

The standard conceptual categories are:

- **MCAR:** missingness is independent of observed and unobserved data under the stated formulation.
- **MAR:** conditional on observed information, missingness does not depend on the missing values.
- **MNAR:** missingness still depends on unobserved values after conditioning on observed information.

These are assumptions about the data-generating and observation process. They cannot generally be conclusively distinguished by a test on observed values alone.

## 4. Analysis population and exclusion accounting

Every result must declare its analysis population and inclusion rule. Reconcile counts from source records through each transformation and exclusion. Report per-variable and per-method sample sizes, pairwise-complete counts where used, and reasons for exclusion.

Complete-case analysis can change the target population and may be biased unless its assumptions are defensible. Pairwise deletion can yield inconsistent covariance matrices and differing sample populations across comparisons.

## 5. Method families

### 5.1 Complete-case analysis

Use only observations complete for the variables required by the analysis. Document the selection rule and resulting population. Do not describe complete-case results as unbiased without an appropriate justification.

### 5.2 Available-case summaries

Use observed values for descriptive summaries, while reporting denominators and missingness patterns. Different summaries may be based on different subsets; make that visible.

### 5.3 Imputation

Possible approaches include deterministic single imputation, multiple imputation, chained equations, joint-model imputation, and specialized multilevel or survey-aware imputation.

Single imputation often understates uncertainty if treated as fully observed data. Multiple imputation must combine within- and between-imputation uncertainty using an appropriate method, and its imputation model must respect variable types, design, interactions, hierarchy, and analysis goals.

### 5.4 Likelihood-based methods

Likelihood methods can use incomplete observations under their model and missingness assumptions. The implementation must specify the observed-data likelihood, model, and assumptions; “uses all available data” is not itself a validity guarantee.

### 5.5 Inverse-probability weighting

Model observation or response probabilities and weight observed cases accordingly. Require positivity and a defensible response model; diagnose extreme weights and sensitivity to model specification.

### 5.6 Censoring and truncation

Censoring is not generic missingness. Represent censoring mechanism, threshold, interval, and time structure. Use survival or censored-data methods when appropriate rather than imputing a censoring boundary as if it were an observed value.

## 6. Sensitivity analysis

When MAR or other unverifiable assumptions are material, support sensitivity analyses such as pattern-mixture models, selection models, delta adjustments, tipping-point analyses, and bounded analyses where justified.

The plan must identify which assumptions vary, plausible ranges, and how conclusions change. Sensitivity scenarios must not be selected after viewing results without recording that selection.

## 7. Resampling and uncertainty

Bootstrap and permutation procedures must preserve the relevant missingness and design structure. Resampling completed cases as if missingness were irrelevant can misrepresent uncertainty. For multiple imputation, uncertainty procedures must account for both sampling and imputation variability.

## 8. Method-selection safeguards

The applicability engine must consider missingness type, amount, pattern, reason, analysis target, design, and model support. It must not automatically impute all missing values, replace missing values with zero, or treat not-applicable values as observed zeros.

## 9. Validation

Test controlled MCAR, MAR, and MNAR simulations; monotone and non-monotone patterns; structural missingness; censoring; extreme response probabilities; clustered data; and interactions between missingness and weighting. Assess bias, coverage, type-I error, power, and convergence.

## 10. Reporting and production boundary

Report missingness by variable and group, analysis population, method, assumptions, exclusions, imputation or weighting details, and sensitivity results. Methods may be production-ready only for explicitly supported missingness and design scenarios. Unknown missingness mechanisms must remain unknown, not be automatically classified as MAR.
