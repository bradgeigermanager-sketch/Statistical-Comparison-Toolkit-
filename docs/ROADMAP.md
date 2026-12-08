# Roadmap

A milestone is complete only when its acceptance conditions are met; the presence of a directory or method name is not evidence of implementation.

## M0 — Foundations (current)
- [x] Define goals, scope, and design principles.
- [x] Establish initial JSON Schema contracts.
- [x] Define architecture, discovery policy, method-selection safeguards, and execution model.
- [ ] Validate contracts against representative heterogeneous examples.
- [ ] Decide project license with repository owner.

**Exit gate:** contracts validate representative examples; package installs; CI passes.

## M1 — Ingestion and schema discovery
Support mappings, records, tabular inputs, and JSON. Preserve source identity, field paths, raw values, and provenance. Infer primitive/container types and missingness without silent coercion. Detect candidate units and temporal representations only with evidence and confidence.

**Exit gate:** tests cover nested, sparse, mixed-type, empty, and malformed inputs.

## M2 — Variable correspondence
Generate candidate matches using names, paths, types, units, descriptions, and user metadata. Keep semantic equivalence distinct from statistical similarity. Store rationale, confidence, evidence, and review status; support confirmation, rejection, and override.

**Exit gate:** no inferred mapping is silently treated as confirmed equivalence.

## M3 — Comparison planning
Define comparison units and families. Generate univariate, pairwise, group, multivariate, temporal, and structural candidates. Estimate workload, remove duplicate candidates, and support constraints and review.

**Exit gate:** plans are serializable, deterministic, inspectable, and bounded.

## M4 — Validated statistical methods
Add descriptive summaries and core tests incrementally. Each method needs documented applicability, assumptions, diagnostics, effect sizes, uncertainty intervals, edge-case behavior, numerical validation, and references. Distinguish independent, paired, repeated-measures, and clustered observations.

**Exit gate:** every method has method-specific tests and an explicit applicability contract.

## M5 — Multiplicity and inference policy
Support explicit test families, family-wise error and false-discovery procedures, and confirmatory/exploratory distinctions.

**Exit gate:** correction behavior is independently tested and visible in result metadata.

## M6 — Execution engine
Sequential execution first; then bounded parallel execution. Add cancellation, retries, checkpoints, resumability, resource budgets, and deterministic result ordering. Distributed execution follows only after serialization and failure semantics stabilize.

## M7 — Results and visualization
Standardized result objects and exports; plots with uncertainty and sample-size context; diagnostics and reproducibility manifests.

## M8 — Integrations and service interfaces
CLI, stable Python API, optional HTTP service, and adapters. Define authentication, authorization, quotas, and data-retention policy before hosted deployment.

## Deferred research
High-dimensional geometry, approximate candidate generation, Bayesian hierarchical models, causal designs, streaming updates, and privacy-preserving/federated comparison are not promised capabilities until their assumptions and validation strategies are specified.
