# Sequential and Adaptive Statistical Inference

## 1. Purpose

This specification covers analyses in which data arrive over time, results are repeatedly examined, sample sizes or allocation adapt, or stopping decisions depend on interim observations.

Ordinary fixed-sample p-values and confidence intervals generally do not retain their nominal properties under arbitrary repeated inspection or data-dependent stopping.

## 2. Design declaration

A sequential plan must specify:
- primary estimand and hypotheses;
- maximum sample size or observation horizon;
- planned interim looks or monitoring schedule;
- stopping boundaries and decision rules;
- allocation or adaptation rules;
- outcome and covariate availability timing;
- handling of delayed, missing, or revised observations;
- multiplicity across endpoints, arms, looks, and analyses;
- whether the procedure is confirmatory or exploratory.

Unplanned repeated inspection must be recorded as a deviation; it must not be hidden by reporting only the final analysis.

## 3. Error control and confidence sequences

Candidate approaches include group-sequential designs, alpha-spending functions, sequential probability ratio tests, always-valid p-values, and confidence sequences.

These procedures have different assumptions and guarantees. A confidence sequence is designed to provide time-uniform coverage under its stated conditions; an ordinary confidence interval calculated at each look is not automatically a confidence sequence.

The registry must specify the filtration / information available at each look, stopping-time assumptions, dependence structure, and exact error guarantee.

## 4. Adaptive designs

Adaptive randomization, sample-size re-estimation, response-adaptive allocation, and multi-stage selection can change the sampling distribution and operating characteristics.

The full adaptation algorithm must be part of the design contract. Inference must account for adaptation where required. The toolkit must not analyze adaptively collected data as if allocation and stopping had been fixed in advance unless a valid method justifies that treatment.

## 5. Multiple looks and endpoints

Repeated looks, multiple outcomes, subgroups, arms, and candidate models create overlapping multiplicity structures. A single final p-value correction may not repair all selection and stopping effects.

Define the family and error criterion before execution. Record all planned and unplanned looks and decisions. Exploratory monitoring should be clearly separated from confirmatory claims.

## 6. Streaming and incremental computation

Streaming algorithms may maintain sufficient statistics, sketches, windows, or approximate summaries. The result must state whether it is exact, approximate, windowed, or based on a subsample.

Windowed statistics target a changing recent population; cumulative statistics target the accumulated stream. These are not interchangeable. Data revisions, late arrivals, deduplication, and time-window boundaries must be versioned.

## 7. Validation

Evaluate type-I error, power, coverage, expected sample size, stopping behavior, and robustness under the declared adaptation rules using simulation. Include null and alternative scenarios, delayed outcomes, nonstationarity, and operational interruptions.

## 8. Reporting and production boundary

Report the monitoring design, looks, stopping rule, adaptation history, information available at each decision, and achieved error guarantee. Do not present ordinary fixed-sample inference as valid after unaccounted optional stopping. Sequential methods require explicit plans and specialized validation before production use.
