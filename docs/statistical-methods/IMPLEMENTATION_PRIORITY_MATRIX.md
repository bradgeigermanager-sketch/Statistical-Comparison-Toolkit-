# Statistical Implementation Priority Matrix

## 1. Purpose

This matrix converts the mathematical documentation and unified method registry into a staged implementation plan. It prioritizes methods by foundational value, broad applicability, interpretability, validation feasibility, computational cost, and dependency on other toolkit capabilities.

Priority is not a claim that a method is simple or universally valid. Every method must satisfy the production acceptance standard before it is labeled production-ready.

## 2. Prioritization criteria

Evaluate each candidate on:

- **Foundational value:** needed by many other methods or workflows.
- **Coverage:** number of common data questions and variable types supported.
- **Interpretability:** whether outputs can be explained with clear estimands and limitations.
- **Validation feasibility:** availability of trusted reference calculations and simulation designs.
- **Dependency readiness:** whether schema mapping, design metadata, missing-data, or result contracts exist.
- **Resource profile:** typical runtime, memory, and scaling characteristics.
- **Risk:** potential for misuse, invalid assumptions, or misleading automated selection.

Priorities should be revisited when evidence, user requirements, or implementation constraints change. Do not inflate the core tier by including methods whose requirements cannot yet be checked.

## 3. Priority tiers

| Tier | Meaning | Release policy |
|---|---|---|
| P0 — shared foundations | Contracts and infrastructure required by all method families | Build first; validate before statistical breadth |
| P1 — core production | High-value methods with manageable assumptions and validation | Production only after method-specific acceptance |
| P2 — advanced | Important methods with additional design, model, or computational requirements | Controlled release after supporting infrastructure |
| P3 — specialized | Narrow, high-dimensional, computationally intensive, or assumption-sensitive methods | Explicit opt-in and domain-specific validation |
| P4 — research / deferred | Methods requiring further specification or insufficiently mature validation | Documentation and experiments only |

## 4. P0 — shared foundations

| Component | Scope | Why it precedes tests | Exit criteria |
|---|---|---|---|
| Input and provenance contract | Immutable source references, schema discovery, source hashes/versions, typed missing states | Comparisons cannot be audited without stable inputs | Versioned schemas and round-trip tests |
| Semantic correspondence | Candidate mappings, units, definitions, confidence, review state | Same-name or same-type fields may not be comparable | Mapping audit trail and rejection/override tests |
| Design metadata | Unit, pairing, clusters, strata, weights, time, censoring | Controls valid uncertainty and method eligibility | Explicit unknown state and design validation |
| Comparison plan | Candidate, estimand, design, methods, multiplicity family, resource budget | Separates discovery from execution | Plan serialization, validation, review, reproducibility |
| Registry and applicability engine | Stable method IDs and reasoned eligibility | Prevents dtype-driven method selection | Registry schema and deterministic applicability tests |
| Result contract | Estimates, intervals, diagnostics, provenance, status | Makes results comparable and auditable | Versioned schema and validation tests |
| Missingness and exclusion accounting | Typed missing states, inclusion masks, counts, reasons | Prevents silent sample changes | Every analysis population reconciles to source counts |
| Multiplicity framework | Family definitions, FWER/FDR procedures, exploratory status | Broad comparisons create many related hypotheses | Verified correction implementations and family tests |
| Execution controls | Work estimates, budgets, checkpoints, cancellation, retries | Prevents unbounded pairwise/higher-order workloads | Deterministic scheduling and resource-limit tests |
| Numerical validation harness | Reference values, simulations, tolerance policy | Basic numerical correctness is prerequisite to release | Reproducible test and simulation reports |

## 5. P1 — core production methods

The following are recommended first production candidates, assuming the P0 contracts are in place.

| Family | Candidate methods | Why prioritize | Key constraints |
|---|---|---|---|
| Descriptive | counts, frequencies, proportions, mean, variance, median, quantiles, IQR, MAD, empirical CDF, missingness profile | Foundation for every comparison and data-quality workflow | Weighting, missing states, scale and sample definitions |
| Mean/location | one-sample t, Welch two-sample t, paired t | Common estimands with established theory and reference implementations | Independence or valid pairing; distribution and sample-size considerations |
| Proportions | exact binomial, two-proportion intervals/tests with declared method | Common binary outcome comparison | Independent trials, sparse data, interval choice |
| Rank/probabilistic | Mann–Whitney U, Brunner–Munzel, sign test, signed-rank with symmetry conditions | Useful nonparametric and probabilistic targets | Must report actual rank/probability target; tie and zero policies |
| Categorical | chi-square independence/homogeneity, Fisher exact for supported tables, McNemar for paired binary data | Common nominal data and contingency structures | Expected counts, fixed margins, pairing, sparse tables |
| Association | Pearson, Spearman, Kendall with appropriate intervals/tests | Broad dependence summaries | Linearity/monotonicity, ties, outliers, dependence |
| Variance/dispersion | Brown–Forsythe or Levene variants; robust descriptive spread | Dispersion is often overlooked and affects other methods | Exact variant and target must be identified |
| Effect and uncertainty | original-scale contrasts, standard errors and intervals for supported core methods, bootstrap primitives | Avoids p-value-only output | Resampling unit must match design |
| Multiplicity | Holm FWER; Benjamini–Hochberg FDR under its stated conditions | Essential for broad field/group comparisons | Explicit family and dependence policy |
| Distribution summaries | empirical CDF, quantile contrasts, KS statistic for supported independent continuous samples | Captures more than mean differences | Exact inference conditions; discrete/tied data caveats |

The first release should be deliberately narrow. A smaller set with reliable applicability checks and complete uncertainty reporting is preferable to a broad set of weakly validated methods.

## 6. P2 — advanced methods

| Family | Candidate methods | Prerequisites / reason for later tier |
|---|---|---|
| Distribution inference | Cramér–von Mises, Anderson–Darling, Wasserstein inference, energy distance, MMD | Design-aware calibration, support and metric choices, resampling validation |
| Regression and generalized models | linear, logistic, Poisson/negative-binomial, robust regression | Link, dispersion, model diagnostics, exposure/offset and dependence contracts |
| Multi-group inference | ANOVA, Welch ANOVA, Kruskal–Wallis, post-hoc procedures | Omnibus/post-hoc distinction and multiplicity |
| Repeated and clustered data | mixed-effects models, GEE, cluster bootstrap | Cluster identifiers, covariance structures, adequate cluster counts |
| Survival | Kaplan–Meier, log-rank, Cox model | Censoring and proportional-hazards requirements |
| Time series | autocorrelation, trend, change-point and forecast evaluation | Temporal ordering, stationarity and leakage safeguards |
| Multivariate | Hotelling T², MANOVA, PERMANOVA, covariance comparison | Feature alignment, sample-size/dimension limits, permutation design |
| Bayesian core | conjugate models, posterior contrasts, credible intervals, prior sensitivity | Model/prior contracts and computation diagnostics |
| Information theory | discrete entropy, cross-entropy, discrete mutual information | Estimator bias, sparse tables, units and normalization conventions |
| Model comparison | likelihood-ratio tests for eligible nested models, AIC/BIC, cross-validation and proper scoring rules | Correct nesting, common evaluation data, leakage prevention |
| Equivalence | TOST for supported designs and prespecified margins | Margin justification and adequate power |
| Power and sample size | analytical calculations for supported designs; simulation-based power | Correct design assumptions and operating-characteristic validation |

## 7. P3 — specialized methods

| Family | Candidate methods | Why specialized |
|---|---|---|
| High-dimensional inference | regularized covariance, shrinkage, sparse precision, high-dimensional mean tests | Strong dependence on dimension, sparsity, and asymptotic regime |
| Advanced distribution methods | sliced Wasserstein, optimal transport, conditional MMD, multivariate energy methods | Metric/kernel choices and substantial computation |
| Bayesian advanced | hierarchical partial pooling, Bayesian regression, WAIC/LOO, Bayes factors | Prior sensitivity, convergence, effective sample size, evidence computation |
| Information theory advanced | continuous MI estimators, conditional MI, high-dimensional estimators | Estimator sensitivity and finite-sample bias |
| Optimization advanced | elastic net, Bayesian optimization, robust and multi-objective optimization | Tuning leakage, convergence, constraints, and resource budgets |
| Causal inference | matching, weighting, g-computation, instrumental variables, difference-in-differences | Identification assumptions and design-specific diagnostics |
| Measurement invariance | latent-variable and multi-group measurement models | Construct validity and model-identification requirements |
| Complex survey | stratified/clustered survey estimators, replicate weights | Weight semantics and design-based variance |
| Compositional data | log-ratio methods and compositional distance | Simplex geometry and zero handling |
| Sequential inference | alpha spending, group-sequential methods, anytime-valid procedures | Stopping rules and time-uniform validity |

## 8. P4 — research or deferred

Defer methods when their mathematical target, assumptions, reference implementation, or validation strategy is not yet sufficiently specified. Examples may include complex causal discovery, high-dimensional conditional independence, nonparametric Bayesian models, specialized optimal transport, advanced information decomposition, and domain-specific robust optimization.

Deferred does not mean unimportant. It means that implementation should wait for a credible specification and validation plan.

## 9. Recommended implementation sequence

### Release foundation

1. Versioned schemas for input instances, variable correspondences, comparison plans, and statistical results.
2. Provenance and typed missingness.
3. Design metadata and semantic mapping review.
4. Registry and applicability engine.
5. Comparison planner with multiplicity-family and resource estimates.
6. Execution state machine and audit trail.
7. Numerical test harness and simulation framework.

### First statistical release

1. Descriptive summaries and data-quality profiles.
2. Mean/location comparisons for one-sample, independent, and paired supported designs.
3. Proportion and categorical comparisons.
4. Rank/probabilistic comparisons with correct estimand descriptions.
5. Association measures.
6. Effect sizes, intervals, and multiplicity adjustment.
7. Empirical distribution summaries and carefully scoped distribution tests.

### Expansion

Add regression, multi-group, clustered/repeated, survival, temporal, multivariate, Bayesian, information-theoretic, and model-comparison methods as their dependencies mature.

### Specialized capabilities

Add causal, complex survey, compositional, high-dimensional, sequential, and advanced optimization workflows through explicit opt-in modules with separate validation plans.

## 10. Cross-cutting work that cannot be postponed

Some items are not optional advanced features because they affect the validity of core comparisons:

- explicit observational-unit and dependence metadata;
- explicit unknown states for missing design information;
- unit and semantic correspondence checks;
- exclusion and missingness accounting;
- method-specific assumption checks;
- effect sizes and uncertainty where defined;
- multiplicity-family tracking;
- reproducible seeds and method versions;
- resource estimation and bounded candidate generation;
- no silent method substitution;
- immutable, traceable result records.

## 11. Release gates

A release must not be promoted solely because all functions return numeric output.

**Gate A — contract correctness:** schemas, identifiers, statuses, and provenance are valid.

**Gate B — mathematical correctness:** formulas, reference distributions, estimands, and edge cases match the specification.

**Gate C — statistical validity:** design assumptions, uncertainty, multiplicity, and interpretation are correct for supported cases.

**Gate D — numerical reliability:** reference values, simulations, stability, and tolerances pass.

**Gate E — operational reliability:** resource limits, cancellation, retries, deterministic behavior, and auditability pass.

**Gate F — documentation and governance:** supported scope, limitations, dependencies, and lifecycle status are accurate.

Only methods passing all applicable gates may be promoted to production.

## 12. Priority conclusion

The recommended strategy is to implement the shared planning, correspondence, design, registry, result, multiplicity, and validation infrastructure first; then deliver a small core of descriptive and classical comparisons. Advanced methods should be added when their design metadata, diagnostics, and validation dependencies are available.

This ordering protects the toolkit's central goal—broad comparison across heterogeneous data—without confusing broad enumeration with broad statistical validity.
