# Production acceptance standard for statistical methods

This document defines the minimum evidence required before a statistical procedure can be advertised as implemented and production-ready.

## 1. Method identity

Every method has a stable identifier, display name, family, version, and canonical reference. Similar procedures with different assumptions or definitions must not share an ambiguous name.

Examples include distinct variants of t-tests (Student, Welch, paired); rank tests (Mann–Whitney, Wilcoxon signed-rank, sign); variance tests (Levene, Brown–Forsythe, Bartlett, Fligner–Killeen); intraclass correlation coefficients; correlation measures; and exact tests with different conditioning conventions.

## 2. Mathematical specification

Document estimand or target property; hypotheses if inferential; statistic or estimator; null/reference distribution or resampling construction; effect-size interpretation; interval estimation; validity conditions; limitations and known sensitivities.

## 3. Input contract

Specify accepted shapes and data types; required metadata; independent/paired/clustered/time structure; minimum observations and variation; missing-value behavior; handling of ties, zeros, sparse cells, and infinite values; weight/exposure support; and unit/scale requirements.

## 4. Applicability decision

Return a structured assessment:
- applicable;
- applicable with warnings;
- not applicable;
- insufficient information.

Include reasons, evidence, and unresolved assumptions. Unknown design information remains unknown rather than defaulting to independence.

## 5. Output contract

Where applicable, return estimate and units; effect size and definition; standard error and interval; test statistic and degrees of freedom; raw and adjusted p-value; sample sizes and effective sample sizes; diagnostics and warnings; method parameters/version; random seed and resampling count; execution status and provenance.

## 6. Test suite

At minimum include:
- canonical reference example;
- null/boundary case;
- alternative/effect case;
- small sample;
- unbalanced sample;
- ties/discrete data if supported;
- missingness;
- constant/zero-variance input;
- invalid or incompatible input;
- deterministic seed behavior for stochastic methods;
- numerical stress test;
- comparison to an independent reference implementation or trusted published value.

Methods with broad assumptions additionally need simulation-based type-I error, power, bias, and interval-coverage studies across representative conditions.

## 7. Documentation and examples

Provide a plain-language explanation, mathematical definition, worked example, assumptions and diagnostics, interpretation and non-interpretation, comparison to nearby alternatives, failure cases, and citations to authoritative references.

## 8. Release status

Use explicit lifecycle states:
- proposed: identified but not fully specified;
- specified: mathematical and input/output contracts documented;
- implemented: code exists but validation is incomplete;
- validated: acceptance tests and numerical validation passed;
- production: supported public API with versioning and release notes;
- deprecated: temporarily retained with migration guidance;
- retired: no longer supported.

A function existing in source code does not imply it is validated or production-ready.
