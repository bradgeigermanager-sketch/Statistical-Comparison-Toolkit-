# Schema discovery and correspondence policy

## Discovery is observation, not correction

Describe what is observed before attempting to standardize it. Preserve original field names, paths, values, and source references. Parsing, coercion, unit conversion, or imputation must be a declared transformation with parameters and provenance.

## Field descriptors

A discovered field may include:
- stable field path, including nested path segments;
- observed primitive/container type or mixed-type profile;
- observation count and missing/null count;
- candidate unit and evidence, if available;
- role hypotheses such as temporal, categorical, ordinal, numeric, textual, identifier, or unknown;
- user-provided description, label, source, and collection context;
- confidence and unresolved ambiguities.

Inferred roles are hypotheses, not ground truth.

## Correspondence dimensions

Candidate field correspondence may use exact/normalized names, nested path, descriptions, semantic metadata, compatible types, units/scales, shared identifiers, explicit crosswalks, and user-confirmed mappings.

Each candidate retains evidence and confidence. Similarity of values or distributions may inform exploratory matching but must not alone establish semantic identity.

## Review states

Use explicit states: `proposed`, `confirmed`, `rejected`, `overridden`, and `unresolved`. Only confirmed mappings or mappings explicitly permitted by user policy may support confirmatory comparisons. An override retains the original proposal and rationale.

## Units and measurement scales

Do not compare numeric values as though they share a unit merely because both are numeric. Distinguish physical units, currency and valuation date, rates and denominators, proportions/percentages/counts, ordinal versus interval/ratio scales, timestamps, time zones, and calendar conventions.

Unknown or incompatible units should block, qualify, or clearly mark a comparison.

## Missingness and exclusions

Report missingness by field and instance. Do not silently drop rows or fields. The plan states the missing-data policy and each method's effective sample size. MCAR, MAR, and MNAR are distinct assumptions and must not be inferred from missingness counts alone.

Different schemas may contain comparable concepts; identical schemas may contain incomparable measures. Keep schema-level comparisons separate from value-level comparisons.
