# Architecture overview

## Objective

Separate **what should be compared**, **how a method is selected**, and **how computation is executed**. This keeps schema discovery independent from individual statistical procedures.

## Logical pipeline

1. **Input adapters** — mappings, tabular data, JSON, files, databases, and future sources.
2. **Ingestion and identity** — stable instance/source identifiers, provenance, and raw-field paths.
3. **Schema discovery** — observed structure, types, missingness, units, and metadata.
4. **Correspondence engine** — candidate field mappings with evidence, confidence, and review state.
5. **Normalization** — explicitly declared transformations, unit conversions, parsing, and missing-data policies.
6. **Comparison planner** — comparison candidates, estimands, groups, families, and computational cost.
7. **Method registry and selector** — method capabilities and applicability.
8. **Execution engine** — scheduling under resource limits with deterministic job identities.
9. **Diagnostics and multiplicity controller** — assumptions, warnings, and family-level adjustment.
10. **Results and provenance** — estimates, parameters, versions, input references, and reproducibility metadata.
11. **Reporting and visualization** — render results without obscuring uncertainty or limitations.

## Domain objects

- **InputInstance:** submitted data plus stable identity and provenance.
- **DiscoveredSchema:** observed structure, field descriptors, and warnings.
- **VariableDescriptor:** field path, observed type, semantic metadata, unit, and missingness.
- **VariableCorrespondence:** candidate relationship, evidence, confidence, and review state.
- **ComparisonPlan:** explicit analytical jobs and policies.
- **ComparisonJob:** one defined question over specified observations and variables.
- **MethodSpecification:** procedure, applicability predicate, parameters, and output contract.
- **Diagnostic:** assumption check, data-quality issue, or interpretation warning.
- **StatisticalResult:** estimates, uncertainty, test statistic, p-value where applicable, sample sizes, and provenance.
- **ExecutionRecord:** status, timing, resource use, retries, and failure information.

## Separation of concerns

Schema matching is not a statistical test. Similar distributions do not prove semantic equivalence; similarly named fields do not prove units, populations, or measurement procedures match. Correspondence is a separately inspectable decision.

A comparison plan is not an execution result. Plans should be reviewable, serializable, and estimable before work begins.

A p-value is not an effect size, and statistical significance is not practical importance. Results should expose estimates, uncertainty, assumptions, and context.

## Extensibility

Use explicit interfaces for input adapters, field analyzers, correspondence strategies, transformations, method implementations, execution backends, and result exporters. Avoid executing arbitrary code from untrusted inputs. External integrations require permission, provenance, and data-handling boundaries.

The package directories should emerge around stable responsibilities; avoid empty abstraction layers.
