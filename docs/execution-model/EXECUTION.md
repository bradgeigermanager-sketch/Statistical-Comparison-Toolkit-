# Comparison planning and execution model

## Plan before compute

Produce an inspectable plan before expensive execution. Include selected instances, fields, correspondence states, comparison families, questions, method constraints, missing-data policy, multiplicity policy, resource budget, and exclusions.

## Comparison dimensions

Field-to-field; instance-to-instance; group-to-group; group against reference; multivariate profiles; temporal windows/trajectories; schema/structure; and combinations across selected dimensions. Each job identifies observational units and avoids duplicate comparisons unless explicitly justified.

## Combinatorial growth

For n instances, exhaustive unique pairwise comparison produces n(n-1)/2 jobs. At n=10,000 this is 49,995,000 pairs, before multiplying by fields, methods, or parameter variants.

Therefore estimate job count and cost; support scope/budgets; use indexing and candidate generation where defensible; allow sampled exploration with explicit sampling metadata; distinguish approximate screening from exact analysis; and require explicit authorization for workloads exceeding configured limits.

## Execution modes

1. Sequential execution is the correctness baseline.
2. Bounded parallel execution may distribute independent jobs.
3. Batch execution groups jobs for throughput.
4. Incremental execution recomputes only affected jobs when inputs/plans change.
5. Distributed execution is deferred until serialization, idempotency, and failure semantics stabilize.

## Job lifecycle

Suggested states: `planned`, `queued`, `running`, `succeeded`, `qualified`, `skipped`, `failed`, `cancelled`. Retries are bounded and recorded. A retry must not silently change method, parameters, or data. Checkpoints identify completed jobs and the exact plan/version.

## Determinism and reproducibility

Persist stable job IDs, input fingerprints or immutable source references, plan version, method version, parameters, random seed, environment versions, timestamps, and execution status. Preserve deterministic result ordering even when jobs run concurrently.

## Resource and data controls

Set limits for memory, CPU, wall time, result count, and input size. Avoid logging raw sensitive values by default. Keep secrets out of plans and logs. External backends require explicit trust and data-transfer policies.
