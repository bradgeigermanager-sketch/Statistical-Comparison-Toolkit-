# Unified Statistical Method Registry

## 1. Purpose

The method registry is the authoritative catalogue of procedures that the toolkit can recommend, plan, execute, validate, and report. It is a machine-oriented contract supported by human-readable mathematical specifications.

The registry must not be a flat list of function names. It must describe what a method estimates, which questions it answers, which data designs it supports, what assumptions it requires, what it returns, and what evidence supports its release status.

## 2. Registry design principles

1. Stable identifiers are independent of display names and implementation modules.
2. Variants with different estimands, assumptions, or reference distributions receive distinct identifiers.
3. Mathematical identity is separate from implementation version.
4. Applicability is evaluated before execution.
5. Method selection is explainable and traceable to the comparison plan.
6. Unsupported conditions produce explicit outcomes, not silent fallback.
7. Registry entries can be extended by plugins without weakening common validation requirements.
8. A method may support more than one execution backend, but backend choice does not change its statistical definition.
9. Proposed and documented methods are not represented as implemented.
10. Deprecation and retirement preserve historical identifiers and result interpretability.

## 3. Identifier convention

Use stable lowercase identifiers with family prefixes:

- `desc.*` — descriptive summaries and data profiling.
- `mean.*` — mean and location inference.
- `prop.*` — proportions and rates.
- `rank.*` — rank and probabilistic comparisons.
- `cat.*` — categorical and contingency-table methods.
- `var.*` — variance and dispersion.
- `assoc.*` — association and dependence.
- `dist.*` — distribution comparison.
- `multi.*` — multivariate and high-dimensional methods.
- `time.*` — time-series, longitudinal, and survival methods.
- `eq.*` — equivalence and non-inferiority.
- `bayes.*` — Bayesian inference and model comparison.
- `info.*` — information-theoretic measures.
- `model.*` — model fit and predictive comparison.
- `opt.*` — optimization procedures.
- `power.*` — power and sample-size analysis.
- `resample.*` — general resampling primitives where exposed as methods.

Identifiers are illustrative until accepted into the canonical registry. Never recycle an identifier for a materially different procedure.

## 4. Required registry entry

Each entry must define the following fields.

| Field | Requirement |
|---|---|
| `method_id` | Stable unique identifier |
| `display_name` | Unambiguous human-readable name |
| `family` | Primary method family |
| `aliases` | Search aliases; not alternative mathematical definitions |
| `specification_version` | Version of the mathematical contract |
| `implementation_version` | Version of the executable implementation, if present |
| `lifecycle_status` | proposed, specified, implemented, validated, production, deprecated, retired |
| `purpose` | Questions the method can answer |
| `estimand_or_target` | Parameter, functional, distance, score, or decision target |
| `hypothesis_contract` | Null/alternative definition where applicable |
| `input_contract` | Required data, shape, metadata, and supported value domains |
| `design_support` | Independent, paired, clustered, weighted, temporal, censored, etc. |
| `assumptions` | Conditions required for validity and interpretation |
| `applicability_checks` | Machine-checkable requirements and human-review requirements |
| `preprocessing` | Permitted transformations and whether they change the estimand |
| `estimator_or_statistic` | Mathematical definition |
| `reference_distribution` | Analytical, exact, permutation, bootstrap, posterior, asymptotic, or none |
| `effect_measure` | Effect size or comparison quantity |
| `uncertainty_method` | Confidence, credible, bootstrap, posterior, or other interval strategy |
| `multiplicity_behavior` | Hypothesis-family participation and adjustment compatibility |
| `diagnostics` | Diagnostics and their limitations |
| `output_contract` | Required result fields and status semantics |
| `failure_modes` | Known invalid or unstable conditions |
| `alternatives` | Other eligible methods with distinct estimands or assumptions |
| `validation_evidence` | Reference cases, simulation, numerical tests, benchmarks |
| `references` | Authoritative literature, textbooks, or validated implementation references |
| `resource_profile` | Expected time/memory behavior and limits |
| `provenance_requirements` | Seeds, versions, source identifiers, transformation history |
| `deprecation_policy` | Replacement guidance and compatibility behavior |

A field may be explicitly not applicable, but should not be silently omitted when it is required for interpretation.

## 5. Method family map and candidate inventory

This table establishes the initial family structure. It is not a claim that all entries are implemented.

| Family | Representative candidates | Primary target |
|---|---|---|
| Descriptive | counts, quantiles, robust summaries, empirical CDF | Sample description |
| Mean/location | one-sample, Student, Welch, paired t | Mean or location contrasts |
| Proportions/rates | exact binomial, two-proportion, rate models | Probability or rate contrasts |
| Rank/probabilistic | Mann–Whitney, Brunner–Munzel, sign, signed-rank | Rank or probabilistic superiority targets |
| Categorical | chi-square, Fisher exact, McNemar, trend tests | Category association or marginal change |
| Variance/dispersion | Levene, Brown–Forsythe, Fligner–Killeen | Scale or spread differences |
| Association | Pearson, Spearman, Kendall, regression association | Dependence parameters |
| Distribution | KS, Cramér–von Mises, Anderson–Darling, Wasserstein, energy, MMD | Distribution equality or discrepancy |
| Multivariate | MANOVA, Hotelling T², PERMANOVA, covariance comparisons | Joint mean or multivariate structure |
| Time/survival | paired longitudinal models, autocorrelation, log-rank, Cox models | Temporal effects and event-time targets |
| Equivalence | TOST and specialized non-inferiority procedures | Equivalence or bounded effects |
| Bayesian | posterior contrasts, hierarchical models, Bayes factors | Posterior parameters and model evidence |
| Information theory | entropy, mutual information, conditional mutual information | Uncertainty and dependence |
| Model comparison | likelihood-ratio, AIC/BIC, cross-validation, proper scores, WAIC/LOO | Fit or predictive performance |
| Optimization | least squares, likelihood optimization, regularization, constrained optimization | Parameter or decision objective |
| Power/design | analytical power, simulation-based power, sample-size estimation | Operating characteristics |

The catalog must keep distinct procedures distinct. For example, Student and Welch t-tests, paired and independent t-tests, Pearson and rank correlation, and KL and Jensen–Shannon divergence must not share one generic method identity.

## 6. Applicability engine

The applicability engine evaluates a method entry against a comparison candidate and produces:

- applicable;
- conditionally applicable;
- unsupported;
- not applicable;
- insufficient information.

It must return the reasons and evidence behind the decision. A condition that cannot be checked from the data must be marked unknown, not assumed true.

Applicability checks should cover:
- semantic correspondence and unit compatibility;
- measurement scale and outcome structure;
- observational unit and design;
- sample size, variation, ties, sparse cells, and support;
- missingness, censoring, truncation, and weighting;
- model identifiability and numerical conditions;
- exchangeability and resampling restrictions;
- multiplicity and selection context;
- computational resource limits.

A method selector may recommend a qualified method when some assumptions require user confirmation. It must not convert an unknown condition into a pass.

## 7. Selection and alternative handling

Selection begins with the estimand and design, not the method's availability. The registry can return multiple candidates when they address the same target under different defensible assumptions, or when sensitivity analysis is useful.

Alternatives must explain what changes:
- estimand;
- assumptions;
- reference distribution;
- robustness properties;
- power;
- interpretation;
- computational cost.

Do not label a procedure as a drop-in fallback if it answers a different question. If a selected method fails, report the failure first; any alternative requires an explicit new selection record.

## 8. Result contract integration

Every method result should reference:
- method identifier and specification/implementation versions;
- comparison-plan identifier and candidate identifier;
- input and transformation provenance;
- applicability decision and assumption status;
- target quantity and units;
- estimate, direction, and effect measure where defined;
- uncertainty and inferential outputs where defined;
- diagnostics, warnings, and exclusions;
- multiplicity family and adjustment;
- execution metadata and reproducibility information;
- lifecycle status at execution time.

Results should be immutable records. Corrections or reruns create new result versions linked to the prior run rather than overwriting the historical result.

## 9. Registry lifecycle

| Status | Meaning | Permitted behavior |
|---|---|---|
| proposed | Candidate identified but not fully specified | Discovery and planning only |
| specified | Mathematical and input/output contracts documented | Planning; no production execution |
| implemented | Code exists and passes basic tests | Development or explicitly experimental use |
| validated | Method passes its defined statistical and numerical validation suite | Controlled use subject to declared limitations |
| production | Approved for supported production use | Eligible for production planning and execution |
| deprecated | Retained for compatibility but discouraged | Existing results remain interpretable; new use warns |
| retired | No longer executable in supported releases | Historical metadata and results remain readable |

Lifecycle state is not the same as result validity or analysis evidence status.

## 10. Extension and plugin requirements

Third-party methods must provide the same required contract, declare dependencies, license, resource profile, security boundary, and validation evidence. A plugin cannot mark itself production-ready merely by declaring that status; host policy must evaluate the submitted evidence.

Plugin outputs must pass common result-schema validation. Plugin failures must be isolated and reported without corrupting other candidate results.

## 11. Minimum registry acceptance checklist

- [ ] Stable identifier and distinct mathematical identity.
- [ ] Estimand or target clearly defined.
- [ ] Hypotheses and reference distribution documented where relevant.
- [ ] Design and data requirements explicit.
- [ ] Assumptions and unknown-condition behavior explicit.
- [ ] Missingness, ties, zeros, sparse cells, and edge cases specified.
- [ ] Effect and uncertainty policy defined.
- [ ] Multiplicity behavior defined.
- [ ] Diagnostics and failure modes specified.
- [ ] Reference tests and simulation validation supplied.
- [ ] Numerical tolerances and reproducibility requirements defined.
- [ ] Resource profile and execution limits declared.
- [ ] Result schema and documentation complete.
- [ ] Lifecycle state justified and auditable.

## 12. Relationship to implementation

The registry is the contract that implementation must satisfy. It should be stored in a versioned machine-readable format, validated by automated schema checks, and rendered into human-readable documentation. The initial implementation should include only a small, high-value production subset and should not expose unvalidated catalog entries as executable production methods.
