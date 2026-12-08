# Test-selection framework

## 1. Selection sequence

The toolkit should select methods through an explicit sequence. It must not map a data type directly to a test.

### Step 1 — Identify the question

Examples: compare means; compare proportions; compare medians/quantiles; compare full distributions; compare variability; test association; compare multivariate profiles; compare temporal behavior; assess agreement; assess equivalence/non-inferiority; compare predictive performance.

If the question is unspecified, the toolkit may offer descriptive and exploratory analyses, but must label them exploratory rather than inventing a confirmatory estimand.

### Step 2 — Identify observational unit and design

Determine whether observations are independent groups, paired/matched, repeated measures, clustered/hierarchical, spatially dependent, temporally ordered, weighted samples, censored, or truncated.

If design metadata is missing, mark independence and sampling assumptions as unknown. Do not infer independence from row layout.

### Step 3 — Classify outcome and predictor structure

Classify variables using semantics and metadata: nominal, ordinal, interval, ratio, binary, count, continuous, time-to-event, compositional; univariate or multivariate; predictor, outcome, grouping variable, exposure, offset, identifier, or time index.

Inferred roles are hypotheses with confidence and evidence. User declarations override weak inference but remain recorded.

### Step 4 — Establish correspondence and measurement comparability

Before comparing fields, verify construct, operational definition, units and scale, population and sampling frame, measurement conditions and time basis, missingness, and data quality.

If fields are not comparable, return a reasoned not-comparable status rather than forcing a test.

### Step 5 — Define estimand and hypotheses

Record target parameter, contrast, direction, null, alternative, and practical/equivalence margin if relevant. The estimand determines which methods are relevant.

### Step 6 — Check assumptions and applicability

Each registered method has a machine-readable applicability specification and human-readable rationale. Evaluate sample size, variation, dependence, distributional requirements, ties, sparsity, convergence, and method-specific conditions.

Diagnostics cannot prove assumptions. A normality test cannot establish that a model is appropriate; plots, design knowledge, residual behavior, and robustness also matter.

### Step 7 — Select and justify method(s)

Select a primary method aligned to estimand and design. Offer alternatives only when they answer a clearly described related question. Do not run many tests and then choose the smallest p-value.

### Step 8 — Define multiplicity and analysis status

Assign the test to a declared family, or label it exploratory if no confirmatory family is defined. Specify FWER/FDR policy and whether results are adjusted.

### Step 9 — Estimate and report

Return effect estimate, uncertainty, test statistic and p-value where relevant, sample sizes, diagnostics, assumptions, exclusions, and provenance. If the method fails, report failure and reason; do not silently switch methods.

## 2. Illustrative decision matrix

| Question / structure | Candidate methods | Important qualification |
|---|---|---|
| One quantitative sample vs reference mean | One-sample t; robust or bootstrap interval | Define independent unit and mean estimand |
| Two independent quantitative groups, mean contrast | Welch t-test | Independent observations; targets means |
| Two paired quantitative measurements | Paired t-test on differences | Pairing must be real and identifiers aligned |
| Two independent groups, rank/stochastic question | Mann–Whitney or Brunner–Munzel | State the rank/probabilistic estimand |
| Two paired ordinal measurements | Wilcoxon signed-rank or sign test | Symmetry and zero handling matter |
| Three or more independent groups, means | Welch ANOVA or ANOVA | Choose based on variance/model structure |
| Three or more repeated conditions | Repeated-measures model, mixed model, Friedman | Account for within-unit dependence |
| Two categorical variables | Chi-square or exact test | Sparse tables may require exact/Monte Carlo methods |
| Paired binary outcomes | McNemar | Discordant pairs determine information |
| Correlation/association | Pearson, Spearman, Kendall, or dependence measure | Choose linear, monotonic, ordinal, or general dependence target |
| Distribution equality | KS, AD, CvM, energy, MMD | Specify univariate/multivariate setting |
| Variance/dispersion difference | Levene, Brown–Forsythe, Fligner–Killeen | F-test/Bartlett need stronger distribution assumptions |
| Clustered/repeated outcomes | Mixed model or GEE | Identify cluster unit and cluster count |
| Time-dependent behavior | Time-series-specific methods | Preserve order and dependence |
| Survival/time-to-event | Kaplan–Meier/log-rank/Cox or competing-risk methods | Represent censoring and event type |
| Equivalence | TOST or interval-vs-margin procedure | Prespecified substantive margin required |
| Predictive performance | Leakage-safe cross-validation or held-out comparison | Split at correct unit/time level |

This matrix is a guide, not an automatic rule. The detailed method applicability contract controls.

## 3. Why “run every test on every field” is invalid

A broad automated system can generate meaningless tests:
- Testing a nominal identifier as a continuous measurement.
- Comparing fields with different units.
- Treating repeated measurements as independent.
- Testing all pairs and selecting significant results after the fact.
- Using a median/rank test when the question concerns a mean.
- Interpreting non-significance as equivalence.
- Treating a distribution-distance score as inferential evidence without uncertainty or calibration.

The registry should be broad; the selector should be disciplined.

## 4. Explainable method selection

For every candidate, produce a decision trace:
- question/estimand match;
- data type/scale compatibility;
- design compatibility;
- correspondence status;
- assumption checks;
- sample-size and variation checks;
- multiplicity policy;
- accepted/rejected/qualified status;
- reason and evidence.

This trace makes method choice auditable and allows users to correct missing or mistaken metadata.

## 5. Alternatives and sensitivity analysis

When reasonable methods depend on different assumptions, offer a prespecified sensitivity set. Explain how estimands differ; do not imply all methods are interchangeable.

Examples:
- Welch mean contrast and rank-based distribution comparison answer different questions.
- Parametric model and permutation test may target the same contrast under different assumptions, but only if the permutation scheme is valid.
- Robust estimates can target a trimmed mean or another robust location functional rather than the population mean.

Sensitivity analyses should be planned and reported as a family, not used to select the most favorable result.
