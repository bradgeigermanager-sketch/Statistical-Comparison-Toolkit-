# Statistical method selection policy

## Select by question and design

Do not run every registered method against every field pair. Define the estimand or question, observational unit, outcome type, predictor/group structure, study design, and dependence structure before evaluating applicability.

## Method registry contract

Each method declares:
- stable method identifier and version;
- question/estimand addressed;
- accepted data types and shapes;
- independent, paired, repeated, clustered, or other design requirements;
- minimum sample and variation requirements;
- assumptions and diagnostics;
- parameters and defaults;
- statistic, effect-size, interval, and p-value outputs;
- missing-data behavior and multiplicity implications;
- references and validation tests.

## Planned method families

Descriptive/robust summaries; distribution shape and goodness-of-fit; two- and multi-group comparisons; paired and repeated-measures comparisons; categorical association; association/correlation/dependence; variance/dispersion; regression and model contrasts; multivariate comparisons; distribution distances; resampling/permutation/bootstrap; time-series/longitudinal methods; and structural/schema comparisons (not statistical tests).

## Core safeguards

- Verify independence or model dependence explicitly; do not treat repeated observations as independent.
- Check relevant assumptions and report diagnostics. An inconclusive diagnostic is not a license to silently switch methods.
- Robust alternatives are not interchangeable with parametric tests if they address different estimands or assumptions.
- Report effect sizes, uncertainty intervals, sample sizes, and exclusions where meaningful.
- Distinguish statistical significance from practical importance.
- Define test families and adjustment policy before interpreting large collections of p-values.
- Record random seeds for stochastic procedures.
- Handle zero variance, ties, small samples, separation, singularity, and numerical failures explicitly.

## Interpretation categories

- **supported inference:** method is applicable and policy requirements are met;
- **qualified inference:** computable result with material limitations;
- **exploratory:** hypothesis-generating, not confirmatory evidence;
- **not comparable:** no defensible comparison with available metadata/data;
- **not computed:** skipped, blocked, cancelled, or failed, with reason.

A non-significant result is not evidence of equivalence. Equivalence and non-inferiority require their own margins, designs, and procedures.
