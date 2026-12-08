# Cross-Document Statistical Integration Review

## 1. Purpose and status

This review integrates the mathematical foundations, method catalog, selection framework, effect-size and uncertainty guidance, assumptions and validation policy, production acceptance standard, and the six extended mathematical documents.

It establishes a coherent interpretation and identifies matters that must be resolved consistently before implementation. It does not silently revise or replace the source documents. Where this review recommends a clarification, the recommendation is explicit and should be carried into the relevant source document during a later controlled revision.

## 2. Integrated conceptual model

The toolkit should treat a comparison as a pipeline of distinct decisions:

1. **Object identification:** determine which instances, samples, variables, distributions, models, or time-dependent objects are being compared.
2. **Semantic correspondence:** determine whether the objects measure or represent compatible concepts.
3. **Design identification:** identify observational units, sampling, pairing, clustering, weighting, temporal dependence, censoring, and other design structure.
4. **Question and estimand:** specify the target property or quantity before selecting an inferential procedure.
5. **Candidate generation:** enumerate possible comparisons without yet assuming that they are valid or affordable.
6. **Applicability assessment:** evaluate method requirements, assumptions, sample adequacy, and data quality.
7. **Method selection:** select and justify one or more procedures for the stated target.
8. **Execution planning:** estimate computation, multiplicity, memory, and runtime; obtain approval where configured.
9. **Estimation and inference:** calculate the estimate, uncertainty, diagnostics, and inferential quantities.
10. **Interpretation and reporting:** report scope, limitations, status, provenance, and reproducibility details.

Candidate generation, statistical validity, and execution feasibility are separate states. A candidate may be enumerable but semantically invalid; valid in principle but unsupported by the observed design; statistically supportable but too expensive under the current budget.

## 3. Cross-document consistency rules

### 3.1 One question, one declared target

Every confirmatory analysis must identify its estimand, target property, or decision criterion. A method name alone is not a question. A data type alone is not a method-selection rule.

Exploratory discovery may generate candidate questions and descriptive summaries, but must label them exploratory and avoid implying prespecified confirmatory status.

### 3.2 Semantic alignment precedes numeric comparison

Matching field names, compatible storage types, equal vector lengths, or similar empirical distributions do not prove that variables are equivalent. A mapping must retain evidence, confidence, units, operational definitions, time context, and user review state.

If correspondence is uncertain, the toolkit may present a qualified candidate, but must not silently treat the variables as interchangeable.

### 3.3 Design determines valid uncertainty

Independent, paired, repeated, clustered, stratified, weighted, spatial, and temporally dependent data require different variance estimates, resampling schemes, and sometimes different estimands.

The system must represent design uncertainty explicitly. Unknown design is not equivalent to independent sampling.

### 3.4 Descriptive similarity is not inferential equivalence

A small observed distance, a non-significant difference test, a high correlation, or overlapping intervals does not by itself establish equivalence or agreement. Equivalence requires a defensible margin and an appropriate procedure. Agreement requires methods that address agreement, not correlation alone.

### 3.5 All methods must expose uncertainty appropriately

Report original-scale effects where meaningful. Standardized effects are supplements, not universal replacements. Distinguish confidence intervals, credible intervals, bootstrap intervals, posterior probabilities, prediction intervals, and uncertainty in a distance estimator.

Do not fabricate a p-value, interval, standard error, or effect size when the method does not define one.

### 3.6 Multiplicity begins at the analysis-plan level

A family of tests is defined by the scientific or operational question and selection process, not merely by the order in which code executes. Families can span fields, groups, time windows, model variants, feature screens, and exploratory selection steps.

Record the family definition, correction target, dependence assumptions, and whether the analysis is confirmatory or exploratory. Do not assume one correction procedure is appropriate for every family.

### 3.7 Statistical and computational failures remain visible

A method must not silently switch to another method after failure. Report failure, the failed requirement, and eligible alternatives separately. Distinguish unsupported, not applicable, insufficient data, numerical failure, resource-limited, cancelled, and not run.

## 4. Overlap and relationship map

| Areas | Relationship | Integration rule |
|---|---|---|
| Foundations and test catalog | Foundations define the common statistical language; catalog lists candidate procedures | Every catalog entry must link to an estimand and assumptions |
| Test selection and combinatorics | Selection decides what is meaningful; combinatorics enumerates possible candidates | Enumeration never implies automatic execution |
| Distribution methods and information theory | Both compare probability laws; information theory adds entropy and dependence quantities | Store the exact mathematical functional and estimator |
| Multivariate methods and distribution methods | Multivariate methods compare joint structure; distribution methods compare probability measures | Do not reduce joint comparisons to separate marginal tests without stating the loss of dependence information |
| Effect sizes and Bayesian methods | Both quantify magnitude and uncertainty, but use different inferential interpretations | Preserve interval and probability semantics; never relabel credible intervals as confidence intervals |
| Optimization and statistical inference | Optimization fits or selects models; inference quantifies uncertainty and supports conclusions | Convergence is not validity; predictive performance is not causal effect |
| Multiplicity and feature/model selection | Screening and tuning induce selection effects | Include the selection process in validation and uncertainty design |
| Production acceptance and every method family | Acceptance defines evidence required for release | Method-specific validation plans supplement the common standard |

## 5. Gaps and recommended additions before broad implementation

The following topics are important cross-cutting requirements. They should be added as explicit specifications or carefully scoped extensions; they should not be treated as implied by general statistical documentation.

### 5.1 Sampling weights and complex survey designs

Specify probability weights, frequency weights, analytic weights, strata, primary sampling units, finite-population corrections where applicable, and replicate-weight variance estimation. These weight types are not interchangeable. A generic `weight` field is insufficient without its meaning and estimator contract.

### 5.2 Causal estimands and causal identification

Distinguish descriptive association, predictive performance, and causal effects. Causal claims require a target-trial or causal estimand, assumptions, identification strategy, and sensitivity analysis. The toolkit should support transparent causal-analysis adapters only when the design and assumptions are declared; it must not infer causality from correlations, mutual information, regression coefficients, or group differences.

### 5.3 Missing-data methods and sensitivity

The current missingness discussion establishes MCAR/MAR/MNAR distinctions. Implementation planning should separately specify complete-case analysis, available-case summaries, imputation, likelihood-based methods, inverse-probability weighting, and sensitivity analysis. Each method needs assumptions and must preserve the original missingness pattern.

### 5.4 Measurement error and reliability

Add measurement error, repeated-measure reliability, inter-rater agreement, calibration, and measurement invariance as distinct problems. Reliability, correlation, and agreement are not synonyms. Measurement invariance is particularly important before comparing latent constructs across groups.

### 5.5 Compositional and constrained data

Compositional observations live on a constrained simplex, not unconstrained Euclidean space. Ratios, log-ratio transformations, zero handling, and subcomposition choices require explicit mathematical contracts. Similar caution applies to proportions with denominators and rates with exposure.

### 5.6 Sequential, adaptive, and streaming analysis

Repeatedly inspecting results, stopping when significance is reached, or adapting sampling based on observed results changes inferential properties. Define sequential-testing and alpha-spending policies separately from ordinary fixed-sample tests. Streaming summaries must identify whether exact, approximate, or windowed calculations are used.

### 5.7 Robustness and sensitivity analysis

Provide structured sensitivity analysis for influential observations, outliers, model assumptions, priors, mapping uncertainty, missingness assumptions, transformations, and tuning choices. A robust estimator is not a substitute for investigating why observations differ.

### 5.8 Calibration and uncertainty quality

For predictive probabilities and intervals, evaluate calibration and coverage on suitable held-out data. Distinguish confidence in a parameter, uncertainty in a prediction, and uncertainty in a distributional distance.

### 5.9 Provenance and privacy-aware execution

Record source identity, data version or hash, transformations, correspondence decisions, software and method versions, seeds, and execution environment. Avoid retaining raw sensitive data when a secure reference or sufficient summary is appropriate. Provenance should be useful without unnecessarily exposing source records.

## 6. Important technical cautions

The following are mandatory interpretation safeguards:

- Kolmogorov–Smirnov statistics, Wasserstein distances, energy distances, KL divergence, Jensen–Shannon divergence, and MMD have different definitions, units, support requirements, and invariance properties. Do not combine them into an unqualified generic distance.
- KL divergence can be infinite when the reference distribution assigns zero probability or density where the compared distribution has positive mass. Its direction matters.
- Wasserstein distance depends on the ground metric and scale; feature scaling changes its meaning.
- MMD depends on the kernel and its characteristic properties; kernel choice and bandwidth must be reported.
- High-dimensional covariance estimation may be singular or unstable when the feature count is large relative to sample size.
- PCA and other dimension-reduction procedures can alter the target and may leak information if fit before validation splitting.
- Bayes factors depend on prior distributions and marginal likelihood computation; they are not interchangeable with predictive information criteria.
- Information-theoretic estimates can be strongly biased or unstable in sparse and high-dimensional settings.
- AIC, BIC, cross-validation, likelihood-ratio tests, and Bayesian predictive criteria answer different questions.
- Optimization convergence does not establish global optimality, identifiability, model correctness, or scientific usefulness.
- Pairwise and higher-order enumeration creates a multiplicity and selection problem in addition to a computational problem.

## 7. Unified status vocabulary

Use separate status dimensions rather than one overloaded success flag.

**Candidate status:** generated, rejected, duplicate, deferred.

**Applicability status:** applicable, conditionally applicable, unsupported, not applicable, insufficient information.

**Execution status:** queued, running, completed, failed, cancelled, resource-limited, skipped.

**Evidence status:** descriptive, exploratory, confirmatory, sensitivity analysis, validated prediction, decision analysis.

**Release status:** proposed, specified, implemented, validated, production, deprecated, retired.

A completed computation can still be exploratory or qualified. A production method can return an invalid-input result without itself being defective. These states must not be collapsed.

## 8. Recommended sequence of controlled revisions

1. Adopt the unified method registry and stable identifiers.
2. Add cross-cutting specifications for weights, causal boundaries, missing-data strategies, measurement error, compositional data, and sequential analysis.
3. Define a versioned comparison-plan contract and a versioned result contract.
4. Build the first method registry from the priority matrix.
5. Implement validation and diagnostics before expanding the number of inferential methods.
6. Add advanced and specialized families only after the shared contracts are tested.

## 9. Review conclusion

The documentation is conceptually compatible when the distinctions above are enforced. The largest risk is not lack of a named statistical test; it is allowing schema discovery, candidate enumeration, method selection, inference, and execution to collapse into one automatic operation.

The implementation should therefore be plan-driven, design-aware, method-specific, uncertainty-aware, resource-bounded, and auditable.
