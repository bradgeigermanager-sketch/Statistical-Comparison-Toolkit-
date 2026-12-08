# Semantic Validation Rules

## Purpose

JSON Schema validates document structure. The toolkit also needs semantic validation because a structurally valid record can still contain references that do not resolve, incompatible variables, an invalid study design, or a method that does not answer the stated question. These rules are requirements for future validators; they do not claim that such validators are implemented.

## Validation layers

1. **Structural validation:** Draft 2020-12 schema conformance, including required fields, types, enums, bounds, and format assertions.
2. **Reference validation:** resolve identifiers and ensure each reference points to an object of the correct type.
3. **Domain validation:** check semantic compatibility, units, measurement scales, design, estimands, method applicability, and policy coherence.
4. **Execution validation:** verify state transitions, reproducibility metadata, checkpoints, and terminal outcomes.
5. **Statistical validation:** method-specific numerical, inferential, and simulation/reference tests. This is distinct from all preceding validation layers.

## Input-instance rules

- `instance_id` must be unique within the repository's declared identity scope.
- Every `field_id` must be unique within its input instance. Field names may repeat only where the source format permits it; field IDs remain unambiguous.
- Every primary-key, subject, time, group, cluster, stratum, and weight-field reference must resolve to a declared field.
- `inline_records` should include a records array; external and stream references should include a resolvable URI or registered source locator.
- Declared row counts should be reconciled with actual record counts when records are available. A mismatch is a validation finding, not a reason to silently alter the count.
- Observed type summaries must be computed from the preserved source values using documented rules. Coercion must be logged.
- Weight fields must carry an explicit semantic type. Do not infer that an arbitrary numeric column is a sampling weight.
- Dependence metadata must describe the observational design, not merely the physical layout of the data.

## Variable-correspondence rules

- Each member's instance and field references must resolve.
- A correspondence must not contain two members that resolve to the same field unless the mapping explicitly represents a transformation or alias relationship and the use case permits it.
- Confirmed correspondences require reviewer identity, review time, and a reason or evidence record.
- A confidence score must have a documented interpretation. It must not be presented as a calibrated probability unless calibration has been demonstrated.
- Semantic compatibility and unit compatibility must be evaluated separately.
- Unit conversion must be dimensionally valid and preserve the intended quantity. Conversion constants and operations must be explicit, tested, and recorded.
- Transformations that are lossy, non-invertible, or outcome-dependent must be flagged; some may make a comparison inappropriate.
- Similar empirical distributions are not sufficient evidence that two variables measure the same construct.

## Comparison-plan rules

- All declared instance IDs, correspondence IDs, and field references must resolve.
- Every comparison must name an estimand before method selection. If an estimand cannot be defined, the comparison should remain unresolved or descriptive rather than receiving an arbitrary test.
- Each variable reference must belong to the referenced instance. A correspondence must include the referenced member fields.
- The comparison question must agree with the estimand: difference, equivalence, agreement, association, prediction, and causal effect are not interchangeable.
- Paired methods require a defensible pairing key or design declaration. Repeated, clustered, longitudinal, and complex-survey structures require compatible variance and resampling strategies.
- Candidate-method eligibility is provisional until actual data and design diagnostics are evaluated.
- A fallback candidate is not automatically invoked. Method changes must be governed by an explicit, recorded decision rule.
- Multiplicity family membership must reflect the family of claims being made. Alpha and q thresholds must be in their valid ranges.
- Exhaustive pairwise work must be estimated before scheduling. The unique pair count is (n(n-1)/2). Any sampling, pruning, or approximation must be explicit and reproducible.
- Confirmatory plans should be approved before outcome-dependent analysis choices are made.

## Statistical-result rules

- The result's plan and comparison references must resolve.
- The method ID and version must exist in the method registry. Lifecycle state describes development readiness, not whether the method was suitable for this particular dataset.
- The result status must be consistent with diagnostics, assumptions, warnings, and execution state. A failed computation cannot be represented as a completed supported inference.
- A p-value must be in ([0,1]), and adjusted p-values must identify the adjustment procedure and inferential family.
- Confidence or credible intervals must identify their level, construction method, and estimand scale. Interval endpoints must be ordered where the scale supports ordering.
- Effect-size units and scale must be interpretable relative to the estimand.
- Sample sizes must distinguish rows, independent units, clusters, and groups when those differ.
- Exclusions, missing-data handling, transformations, and analysis populations must be recorded.
- A non-significant test must not be described as evidence of equivalence. Equivalence requires a prespecified margin and a suitable procedure.
- Statistical significance must not be interpreted as practical importance or causal evidence by itself.
- Results with unassessed or questionable assumptions must be qualified accordingly.
- A null p-value is appropriate when no hypothesis test applies; do not synthesize one for descriptive or predictive outputs.

## Cross-contract invariants

| Invariant | Validation action |
|---|---|
| Identity continuity | Ensure all references resolve to the correct object type |
| Provenance continuity | Preserve source IDs, hashes, transformation lineage, and software details |
| Semantic consistency | Ensure field mapping and measurement compatibility support the planned estimand |
| Design consistency | Ensure the planned method respects pairing, clustering, time, weights, and sampling |
| Policy consistency | Ensure missingness, outlier, multiplicity, and approximation policies are explicit |
| Status consistency | Separate evidential qualification from execution completion |
| Reproducibility | Capture seeds, versions, input hashes, and execution attempts |

## Fixture policy

The `examples/contracts/` files are shape examples only. The statistical-result fixture contains conspicuously labeled placeholder values; it is not a computed result and must never be used as empirical evidence. Future automated tests should include both valid fixtures and deliberately invalid fixtures for each rule above.

## Implementation boundary

These rules define acceptance criteria for future contract validators. They do not implement a statistical engine, validate the statistical methods catalog, or establish that any method is production-ready.
