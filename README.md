# Statistical Comparison Toolkit

A schema-flexible, statistically rigorous toolkit for comparing heterogeneous data instances, datasets, groups, variables, distributions, and time-dependent observations.

> **Project status:** Initial foundation. This repository establishes architecture, data contracts, and development direction. Statistical procedures will be added incrementally with tests, documented assumptions, and reproducibility metadata. This scaffold is not yet a validated statistical analysis package.

## Goals

- Accept data whose schemas are unknown in advance and may differ between instances.
- Discover structure, types, units, missingness, and candidate semantic correspondences without silently rewriting source data.
- Plan comparisons across variables, instances, groups, multivariate structures, and time.
- Select methods according to data type, study design, assumptions, and the question being asked—not by indiscriminately running every test.
- Make analyses reproducible and auditable: preserve inputs or stable references, transformations, exclusions, method versions, parameters, diagnostics, and warnings.
- Scale from one-at-a-time analysis to controlled parallel and distributed execution.
- Expose stable Python APIs first, with future CLI, service API, and integration adapters.

## Design principles

1. **Schema independence:** discover input schemas rather than assuming one global schema.
2. **Semantic caution:** similar values or distributions do not establish that variables mean the same thing.
3. **Plan before execution:** comparison generation is reviewable and separable from computation.
4. **Applicability before breadth:** run a method only when its requirements and design assumptions are sufficiently met.
5. **No silent data loss:** exclusions, coercions, missing-data handling, and transformations are explicit.
6. **Uncertainty is first-class:** report effect sizes and uncertainty intervals alongside inferential statistics where appropriate.
7. **Multiplicity is managed:** large test families require an explicit error-rate or exploratory policy.
8. **Reproducibility:** record seeds, software versions, parameters, and provenance.
9. **Bounded computation:** estimate workload and apply explicit limits before generating combinatorial comparisons.
10. **Extensibility:** methods, adapters, correspondence strategies, and execution backends are registrable.

## Repository map

- `src/statcompare/` — Python package.
- `schemas/` — versioned JSON Schema contracts.
- `docs/architecture/` — component boundaries and design decisions.
- `docs/schema-discovery/` — heterogeneous input and correspondence policy.
- `docs/statistical-methods/` — method registry and selection safeguards.
- `docs/execution-model/` — planning, scheduling, and resource controls.
- `examples/` — illustrative inputs.
- `tests/` — automated tests.
- `.github/workflows/` — continuous integration.

## Development setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
pytest
```

## Statistical and mathematical documentation

The statistical design is documented independently of the implementation. Start with:

- [Mathematical foundations](docs/statistical-methods/MATHEMATICAL_FOUNDATIONS.md) — estimands, hypotheses, sampling, measurement scales, dependence, uncertainty, and inference.
- [Statistical test and method catalog](docs/statistical-methods/TEST_CATALOG.md) — planned method families, what each answers, and key assumptions.
- [Test-selection framework](docs/statistical-methods/TEST_SELECTION_FRAMEWORK.md) — explainable selection from the question and study design.
- [Effect sizes and uncertainty](docs/statistical-methods/EFFECT_SIZES_AND_UNCERTAINTY.md) — original-scale effects, standardized effects, confidence intervals, and practical importance.
- [Assumptions, multiplicity, and validation](docs/statistical-methods/ASSUMPTIONS_MULTIPLICITY_AND_VALIDATION.md) — diagnostics, multiple testing, simulation, and numerical correctness.
- [Production acceptance standard](docs/statistical-methods/IMPLEMENTATION_ACCEPTANCE_STANDARD.md) — evidence required before a method is called production-ready.
- [Combinatorial comparison mathematics](docs/statistical-methods/COMBINATORIAL_COMPARISON_MATHEMATICS.md) — pairwise and higher-order candidate spaces, subsets, redundancy, multiplicity, and bounded execution.
- [Distribution comparison mathematics](docs/statistical-methods/DISTRIBUTION_COMPARISON_MATHEMATICS.md) — empirical distributions, distances, divergences, optimal transport, kernel methods, and multivariate distribution tests.
- [Multivariate and high-dimensional statistics](docs/statistical-methods/MULTIVARIATE_AND_HIGH_DIMENSIONAL_STATISTICS.md) — joint comparisons, covariance structures, regularization, dimension reduction, and high-dimensional inference.
- [Bayesian statistical comparison](docs/statistical-methods/BAYESIAN_STATISTICS.md) — posterior inference, credible intervals, Bayes factors, hierarchical models, predictive checks, and decision theory.
- [Information theory](docs/statistical-methods/INFORMATION_THEORY.md) — entropy, mutual information, conditional dependence, divergence, and information gain.
- [Optimization and model comparison](docs/statistical-methods/OPTIMIZATION_AND_MODEL_COMPARISON.md) — parameter estimation, regularization, validation, predictive scoring, hyperparameter tuning, and multi-objective selection.

These documents describe intended scope and standards. They do not imply that every catalogued method has been implemented.

## Integration and implementation planning

- [Cross-document integration review](docs/statistical-methods/CROSS_DOCUMENT_INTEGRATION_REVIEW.md) — consistency rules, overlap map, technical cautions, and remaining cross-cutting gaps.
- [Unified method registry](docs/statistical-methods/UNIFIED_METHOD_REGISTRY.md) — stable method identities, registry fields, applicability states, lifecycle, and extension requirements.
- [Implementation priority matrix](docs/statistical-methods/IMPLEMENTATION_PRIORITY_MATRIX.md) — P0 foundations, P1 core production candidates, and advanced/specialized implementation tiers.

## Current limitations

- No statistical test suite is implemented yet.
- Semantic variable matching is a proposal mechanism, not an automatic assertion of equivalence.
- JSON Schemas are initial contracts and will evolve through explicit versioning.
- The project has not yet selected a license. No license grant should be inferred until one is approved and added.

## Change control

Changes to statistical behavior must include the intended question/estimand, applicability rules, assumptions, edge-case behavior, tests, effect-size and uncertainty policy, multiplicity implications, and references where relevant. Avoid presenting exploratory results as confirmatory evidence.

See [the roadmap](docs/ROADMAP.md), [architecture](docs/architecture/OVERVIEW.md), and [statistical method policy](docs/statistical-methods/SELECTION_POLICY.md).

## Additional statistical specifications

- [Complex survey and weighted statistics](docs/statistical-methods/COMPLEX_SURVEY_AND_WEIGHTED_STATISTICS.md) — survey designs, weight semantics, population estimands, and design-based variance.
- [Causal estimands and identification](docs/statistical-methods/CAUSAL_ESTIMANDS_AND_IDENTIFICATION.md) — causal questions, identification assumptions, design boundaries, and sensitivity.
- [Missing-data methods and sensitivity](docs/statistical-methods/MISSING_DATA_METHODS_AND_SENSITIVITY.md) — missingness mechanisms, imputation, likelihood, weighting, censoring, and sensitivity.
- [Measurement error, reliability, and invariance](docs/statistical-methods/MEASUREMENT_ERROR_RELIABILITY_AND_INVARIANCE.md) — measurement models, agreement, reliability, and cross-group comparability.
- [Compositional data statistics](docs/statistical-methods/COMPOSITIONAL_DATA_STATISTICS.md) — simplex geometry, log-ratio methods, zero handling, and compositional comparisons.
- [Sequential and adaptive inference](docs/statistical-methods/SEQUENTIAL_AND_ADAPTIVE_INFERENCE.md) — repeated looks, stopping rules, adaptive designs, and time-uniform inference.
- [Robustness and sensitivity analysis](docs/statistical-methods/ROBUSTNESS_AND_SENSITIVITY_ANALYSIS.md) — influence, robust estimators, analysis variants, and assumption sensitivity.
- [Predictive calibration and uncertainty](docs/statistical-methods/PREDICTIVE_CALIBRATION_AND_UNCERTAINTY.md) — scoring rules, calibration, prediction intervals, leakage, and model comparison.

## Machine-readable contracts

- [Machine-readable contract architecture](docs/architecture/MACHINE_READABLE_CONTRACTS.md) — contract boundaries, design rules, semantic validation, and versioning.
- [Input instance schema](schemas/input-instance.schema.json) — heterogeneous dataset identity, local schema, data reference, and study design.
- [Variable correspondence schema](schemas/variable-correspondence.schema.json) — multi-field mappings, evidence, confidence, unit compatibility, and review.
- [Comparison plan schema](schemas/comparison-plan.schema.json) — estimands, comparison questions, candidate methods, multiplicity, and bounded execution.
- [Statistical result schema](schemas/statistical-result.schema.json) — estimates, effect sizes, uncertainty, inference, diagnostics, provenance, and execution status.

These are versioned structural contracts, not statistical implementations. Semantic and statistical validity require additional validation beyond JSON Schema.

- [Semantic validation rules](docs/architecture/SEMANTIC_VALIDATION_RULES.md) — cross-contract reference, design, mapping, policy, and result invariants.
- [Contract examples](examples/contracts/) — illustrative input, correspondence, plan, and result records; result numbers are placeholders only.
