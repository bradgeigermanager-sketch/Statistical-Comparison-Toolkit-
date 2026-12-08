# Combinatorial Comparison Mathematics

## 1. Purpose and scope

This document specifies how `statcompare` should reason about comparisons across many datasets, instances, variables, variable groups, time windows, and combinations of these objects. It addresses the mathematical space of possible comparisons, the distinction between meaningful and merely enumerable combinations, and the computational controls required to avoid unbounded work.

The toolkit must support broad discovery without treating every mathematically constructible comparison as statistically meaningful or computationally affordable.

## 2. Comparison universe

Let a collection contain instances

\[
\mathcal{D}=\{D_1,\ldots,D_n\}.
\]

Each instance may have its own schema. After discovery and correspondence mapping, let the set of candidate analytical variables be

\[
\mathcal{V}=\{V_1,\ldots,V_p\},
\]

where a variable may represent an original field, a derived field, a mapped concept, or a documented transformation. A comparison candidate is not merely a pair of identifiers: it is a structured object containing the units of analysis, population or sample definition, variable mapping, design relationship, estimand, and method constraints.

Comparison dimensions can include:

- instance or dataset;
- field or mapped variable;
- groups or partitions within an instance;
- time points, windows, or trajectories;
- variable sets and multivariate feature spaces;
- distributional, structural, or model representations.

## 3. Pairwise comparisons

The number of unique unordered pairs among n instances is

\[
\binom{n}{2}=\frac{n(n-1)}{2}.
\]

For n = 10,000 this is 49,995,000 pairs. Ordered pairs number n(n-1), while including self-comparisons gives n². The default for symmetric comparisons should be one unordered pair with a canonical ordering. Directional comparisons (for example, transfer, prediction, or before-to-after change) must preserve order and must not be deduplicated as if symmetric.

The engine must distinguish:
- **pair identity**: which objects are compared;
- **comparison direction**: whether A versus B differs from B versus A;
- **comparison target**: difference, similarity, agreement, prediction, equivalence, or another estimand;
- **method identity**: the mathematical procedure used.

A pair may legitimately produce multiple results when it answers distinct questions. Conversely, multiple generated paths that represent the same comparison and same method should be deduplicated.

## 4. Group and subset comparisons

For n objects, the number of non-empty subsets is 2^n - 1; the number of subsets of size k is \(\binom{n}{k}\). If empty and full subsets are excluded, the count is 2^n - 2. These counts grow rapidly and make exhaustive subset enumeration unsuitable as a default.

Group comparisons require explicit group semantics:
- mutually exclusive and exhaustive partitions;
- overlapping membership;
- nested or hierarchical groups;
- matched sets;
- treatment/control or exposed/unexposed groups;
- groups defined by a query or learned clustering.

The same record may not be treated as independent in overlapping groups. Membership and overlap must be represented in the design metadata.

For k groups, pairwise group comparisons produce \(\binom{k}{2}\) contrasts. An omnibus test may answer whether any group differs, but it does not identify which groups differ. Post-hoc contrasts require their own multiplicity strategy and estimands.

## 5. Variable combinations and interaction spaces

For p candidate variables, the number of unordered variable subsets of size k is \(\binom{p}{k}\). The number of all non-empty subsets is 2^p - 1. Ordered sequences and interaction terms have different counts and meanings.

The toolkit should distinguish:
- univariate analysis;
- bivariate association or joint distribution;
- prespecified multivariable feature sets;
- interaction terms;
- higher-order joint distributions;
- derived composite variables;
- exploratory feature subsets.

A combinatorial variable set is valid only when variable types, units, sample alignment, missingness, and conceptual interpretation permit the intended operation. Arbitrary concatenation of columns is not a meaningful multivariate analysis.

Interaction analysis must define the scale and model form. An interaction on an additive scale need not correspond to an interaction on a multiplicative scale.

## 6. Redundancy and equivalence of candidates

Candidate generation should create a canonical comparison key from stable object identifiers, normalized variable mappings, design, estimand, method, and relevant parameters.

Deduplication may collapse:
- reversed order for a symmetric statistic;
- duplicate variable aliases already mapped to one canonical concept;
- repeated requests with identical immutable inputs and settings;
- equivalent comparison plans after safe canonicalization.

Deduplication must not collapse:
- directional analyses;
- different estimands;
- independent versus paired designs;
- different populations or time windows;
- different preprocessing or missing-data strategies;
- analyses with materially different hypotheses.

Record the reason for each candidate being retained, merged, skipped, or rejected.

## 7. Candidate generation versus statistical inference

Enumeration is a planning operation, not evidence. A candidate comparison may be:
- structurally possible;
- semantically meaningful;
- statistically identifiable;
- methodologically supported;
- computationally feasible;
- approved for execution.

These are separate gates. A candidate that passes one gate does not automatically pass the next.

## 8. Complexity and resource control

Every plan should estimate candidate count, expected input volume, memory requirements, method cost class, and likely output volume. Complexity estimates should be conservative and clearly marked as estimates.

Recommended controls:
- maximum comparisons per plan and per execution;
- maximum combination order;
- maximum wall-clock and compute budget;
- concurrency limits and per-method resource ceilings;
- streaming and chunked processing;
- index-assisted candidate filtering;
- user-selected or prespecified subsets;
- staged execution (screening then confirmatory analysis);
- deterministic sampling for exploratory screening;
- cancellation, checkpointing, retry, and resume;
- explicit truncation and incomplete-run status.

Sampling candidates is not equivalent to sampling observations. Both must be documented independently.

## 9. Screening, pruning, and prioritization

Pruning rules must be explicit and auditable. Permissible reasons may include:
- no usable correspondence;
- incompatible measurement scale;
- insufficient sample size for a declared method;
- duplicate candidate;
- known structural impossibility;
- user-defined scope restriction;
- resource budget exceeded.

A heuristic score may prioritize candidates but must not be presented as inferential evidence. If a screening stage uses observed data to select hypotheses, downstream inference must account for selection or be clearly labeled exploratory.

## 10. Multiplicity across comparison families

A comparison family is a declared set of hypotheses sharing a scientific or operational question. Families may be defined by dataset pair, variable, outcome, group contrast, time window, or another prespecified structure.

The system should support:
- family-wise error rate procedures;
- false discovery rate procedures;
- hierarchical gatekeeping;
- omnibus-first workflows;
- prespecified primary versus secondary hypotheses;
- exploratory results separated from confirmatory results.

There is no universally correct family boundary. The plan must state why the chosen family is appropriate. The number of attempted, completed, filtered, and reported hypotheses must remain visible.

## 11. Pairwise network and graph representations

Pairwise results can be represented as weighted graphs:
- nodes represent instances, groups, variables, or distributions;
- edges represent a specified comparison result;
- edge attributes retain effect, uncertainty, method, sample size, and provenance.

A graph edge is not automatically a statistically validated relationship. Thresholding, ranking, clustering, and community detection create additional analytical steps and possible selection effects.

Graph summaries should preserve directionality, missing edges, uncertainty, and the meaning of edge weights.

## 12. Higher-order comparisons

Higher-order comparison may involve triples or larger collections. Examples include:
- comparing several distributions jointly;
- testing equality across multiple groups;
- assessing whether a relationship is stable across contexts;
- evaluating multiway interactions;
- comparing covariance or dependence structures.

The toolkit must avoid manufacturing a single omnibus score unless its mathematical definition and interpretation are explicit. Higher-order methods should be implemented as named, validated methods with well-defined inputs and null hypotheses.

## 13. Execution states and audit trail

Each candidate should have a stable identifier and lifecycle state, such as planned, eligible, queued, running, completed, qualified, skipped, failed, cancelled, or superseded. State transitions and reasons must be recorded.

A partial run must never appear complete. Retries must preserve the original attempt and link subsequent attempts. Deterministic plans should be reproducible from immutable input versions, mapping versions, method versions, parameters, and random seeds.

## 14. Production requirements

Production support for combinatorial planning requires:
1. mathematically correct candidate counts;
2. deterministic canonicalization and deduplication;
3. explicit symmetric/directional behavior;
4. resource estimation and enforceable budgets;
5. auditable pruning and sampling;
6. multiplicity-family declarations;
7. resumable execution and partial-run reporting;
8. tests for boundary cases and large candidate spaces.

The first production implementation should prioritize pairwise candidate generation, canonical deduplication, explicit plan limits, and auditable execution states. Exhaustive high-order enumeration should remain disabled by default until bounded strategies are validated.
