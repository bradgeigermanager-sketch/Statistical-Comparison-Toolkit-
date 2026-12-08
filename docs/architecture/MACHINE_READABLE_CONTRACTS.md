# Machine-Readable Contracts

## Purpose

These four JSON Schema Draft 2020-12 documents connect the statistical-method specifications to future ingestion, schema discovery, mapping, planning, execution, and result components. They are data contracts, not implementations of statistical procedures. All use `contract_version: "1.0.0"`.

## Contract inventory

| Contract | Responsibility | Boundary |
|---|---|---|
| [Input instance](../../schemas/input-instance.schema.json) | Dataset identity, source, local schema, data location, study design | Datasets need not share a schema |
| [Variable correspondence](../../schemas/variable-correspondence.schema.json) | Evidence-bearing mappings among fields | Similar names or distributions do not prove semantic equivalence |
| [Comparison plan](../../schemas/comparison-plan.schema.json) | Questions, estimands, candidate methods, multiplicity, execution limits | Planning is distinct from execution |
| [Statistical result](../../schemas/statistical-result.schema.json) | Estimates, effects, uncertainty, inference, diagnostics, assumptions, provenance | Statistical status is distinct from execution status |

## Core design rules

1. Preserve original field names, values, units, and provenance. Represent transformations separately and log them.
2. Treat unknown schema, type, measurement scale, design, and unassessed assumptions as valid states—not as permission to guess.
3. Keep declared types separate from observed types. A discovered mixed or unknown type must not be coerced silently.
4. Model observation units, pairing, repeated measures, clustering, time, strata, and weight semantics because they affect estimands, standard errors, and method eligibility.
5. Record correspondence evidence, confidence, status, and human review. Confidence is not automatically a calibrated probability that two fields are semantically identical.
6. Declare the scientific question and estimand before choosing a statistical method. Data type alone is insufficient.
7. Record candidate method eligibility and rationale. The registry lifecycle state must not be confused with applicability to a particular dataset.
8. Make missing-data, outlier, multiplicity, and practical-significance policies explicit.
9. Separate point estimates, effect sizes, uncertainty intervals, p-values, adjusted p-values, decisions, diagnostics, and limitations.
10. Never silently switch methods after an ineligible method or execution failure.
11. Record input identifiers and hashes, transformations, software, random seeds, and execution events when available.
12. Estimate combinatorial workload before scheduling. Exhaustive unique pairwise comparisons across (n) instances require (n(n-1)/2) pairs; sampling and pruning must be declared and reproducible.

## Contract interpretation

### Input instance

Each dataset instance has its own schema descriptor and data reference. The contract supports inline records, external references, stream references, and metadata-only registration. The latter allows schema discovery and execution to be separated. Field descriptors capture observed and declared types, measurement scale, units, semantic tags, roles, missingness, and constraints.

### Variable correspondence

A correspondence can connect two or more fields, enabling both pairwise mapping and a shared concept across multiple sources. Semantic compatibility and unit convertibility are separate dimensions. Proposed mappings are not silently treated as confirmed; confirmed mappings record review information. Transformations carry parameters and validation state.

### Comparison plan

A plan is an inspectable specification. Each comparison names its scope, question type, variable references, and estimand. Hypotheses and candidate methods are optional because descriptive, predictive, and estimation-focused tasks do not always use null-hypothesis tests. Multiplicity is declared at the plan/family level. Execution settings include worker limits, pair-selection policy, pair limits, seeds, approximation policy, and checkpoint controls.

### Statistical result

The top-level result status describes evidential qualification; execution state describes whether computation ran and how it ended. A successfully computed exploratory result is not thereby confirmatory or fully supported. A p-value may be null when it is not relevant or not computed. It must never be fabricated to populate a field.

## Structural and semantic validation

JSON Schema validation checks structure, types, required fields, and bounded values. It does not establish statistical validity. Application-level semantic validation must additionally check:

- every instance, field, correspondence, plan, comparison, and method reference resolves;
- each field reference belongs to the named instance;
- candidate methods are applicable to the declared estimand, measurement scale, and study design;
- confirmed correspondences have review evidence and compatible semantics;
- units and transformations are valid for the intended comparison;
- paired or clustered data are not analyzed as independent merely because records are stored separately;
- multiplicity families match the planned inferential claims;
- result estimates and intervals use compatible scales and units;
- execution state, timestamps, and result status are coherent.

Enable date-time format assertion in the validator; some JSON Schema implementations treat `format` as annotation only. Add positive and negative fixtures for every schema, including unknown fields/types, null metadata, invalid probabilities, malformed references, and incompatible designs.

## Versioning

The schemas declare contract version `1.0.0`. Breaking changes to required properties, field meaning, or enum semantics require an explicit major-version migration. Additive optional properties may be introduced compatibly. Consumers should preserve extension metadata and reject unsupported major versions rather than silently reinterpret them.

## Deferred contract work

Further specifications should cover canonical identifiers and reference resolution, semantic validation rules, the method registry and method-specific parameter schemas, transformation records, comparison-family construction, execution events/checkpoints, and migration policy. Statistical engine implementation remains a separate later milestone.
