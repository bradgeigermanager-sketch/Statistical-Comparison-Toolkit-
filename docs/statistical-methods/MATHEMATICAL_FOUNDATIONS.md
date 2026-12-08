# Mathematical foundations of statistical comparison

## 1. Purpose

The toolkit compares observations, variables, populations, groups, distributions, multivariate profiles, temporal processes, and data structures. These are distinct mathematical problems. Every comparison begins by identifying the object being compared and the target quantity or relationship of interest.

This document establishes the mathematical vocabulary that should govern method selection and result interpretation. It is a design specification, not a claim that all methods are implemented.

## 2. Observational units, variables, and populations

Let a dataset contain observations X = {x₁, x₂, …, xₙ}. In a tabular setting one may represent numeric data as a matrix X ∈ Rⁿˣᵖ, but the toolkit must not assume every input is numeric, rectangular, independent, or identically structured.

The **observational unit** is the entity on which a measurement is made: person, specimen, transaction, device, location, event, or time interval. It determines what counts as an independent observation. Multiple measurements from one unit are generally not independent merely because they occupy separate rows.

A **variable** is a measured or derived attribute. Its meaning depends on its definition, operationalization, units, population, collection process, and time context—not only its stored name or values.

A **population** is the target set about which an inference is intended. A sample is the observed subset. A test on a convenience sample does not automatically support population-wide conclusions.

## 3. Define the target before choosing a test

Every inferential comparison should identify an estimand or target quantity. Examples include:

- Difference in population means: Δμ = μA − μB.
- Difference in population proportions: Δp = pA − pB.
- Ratio of means or rates, where scientifically meaningful.
- Difference in medians or another quantile.
- Difference in variance or dispersion.
- Association parameters such as Pearson correlation ρ, Spearman rank association, or an odds ratio.
- Distributional distance between probability laws P and Q.
- Difference in multivariate mean vectors.
- Time-dependent contrast, trend, change point, or forecast error.
- Predictive performance difference under a specified validation design.

A test is not selected merely because two columns are available. The toolkit must identify what parameter, feature, or property the user intends to compare.

## 4. Hypotheses and decision problems

A classical hypothesis test defines a null hypothesis H₀ and an alternative H₁. For example:

    H₀: μA − μB = 0
    H₁: μA − μB ≠ 0

The null is a precise mathematical statement, not a generic statement that “there is no difference.” Different tests can encode different nulls even when their names sound similar.

Alternative structures include two-sided, greater-than, less-than, equivalence, and non-inferiority hypotheses. Direction and margins should be specified before examining results when confirmatory interpretation is intended.

## 5. Sampling distributions, test statistics, and p-values

A test statistic T(X) summarizes sample evidence relative to a null model. Under the null and the test's assumptions, it has a reference distribution. A p-value is the probability, assuming the null model and its assumptions, of obtaining a statistic at least as incompatible with the null as the observed statistic, using the specified tail definition.

A p-value is not the probability that the null is true, not the magnitude or practical importance of an effect, not the probability of replication, and not a substitute for checking design and measurement validity.

Expose the statistic, reference distribution or computational method, tail definition, degrees of freedom where relevant, and calculation details.

## 6. Estimation and uncertainty

A point estimate gives one value for a target quantity. An interval estimate describes uncertainty under a stated procedure and assumptions. A confidence interval procedure with nominal coverage 1 − α is designed to cover the fixed target parameter in the long run over repeated sampling under its assumptions.

Intervals should identify their method, coverage level, sampling design, and any multiplicity adjustment. The toolkit should prioritize estimates and uncertainty intervals, not p-values alone.

## 7. Data scales and admissible operations

Distinguish at least:

- **Nominal:** categories without intrinsic order.
- **Ordinal:** ordered categories where spacing is not established.
- **Interval:** meaningful differences but a conventional zero.
- **Ratio:** meaningful differences and ratios with a meaningful zero.
- **Count:** nonnegative integer event totals, often with exposure context.
- **Binary:** two-category outcomes.
- **Time-to-event:** event time plus censoring/observation information.
- **Temporal series:** ordered observations with possible autocorrelation.
- **Compositional:** parts constrained by a fixed total or sum.

Stored data type is not measurement scale. An integer code may represent nominal categories; a decimal may represent an ordinal rating. Classification must use metadata and context, not dtype alone.

## 8. Independence and dependence

Many procedures assume independent observations. Independence is a property of the data-generating design, not something established by different row identifiers.

Dependence can arise from repeated measurements, matched pairs, family/class/site/batch clusters, spatial proximity, temporal autocorrelation, or shared sampling units. Ignoring dependence can understate uncertainty and inflate false-positive rates. Represent design structure explicitly and block or qualify procedures whose assumptions are not met.

## 9. Parametric, nonparametric, and resampling approaches

A **parametric** method specifies a model or distribution family with a finite-dimensional parameter. A **nonparametric** method avoids some distributional-form assumptions, but still has assumptions—often about sampling, independence, exchangeability, or ranks.

A **permutation test** derives a reference distribution by rearranging labels or assignments under a valid exchangeability or randomization argument. Permutations are not universally valid: repeated measures, clusters, stratification, and observational confounding require restricted permutations or another design-aware procedure.

A **bootstrap** approximates sampling uncertainty by resampling observed data under a scheme appropriate to the design. Independent-row resampling is not appropriate for every clustered, paired, or time-series dataset. Record the resampling unit and scheme.

## 10. Similarity, distance, difference, and equivalence

A small distance between observed samples does not establish population equivalence. A non-significant difference test does not establish similarity. A large sample can make a tiny difference statistically detectable; a small sample can fail to detect an important difference.

Keep distinct: difference testing; distance/divergence estimation; association; predictive similarity; agreement; equivalence and non-inferiority.

Candidate distribution distances include Wasserstein distance, Kolmogorov–Smirnov distance, total variation (where estimable), and divergences such as Kullback–Leibler divergence under suitable support and density conditions. They have different properties and are not interchangeable.

## 11. Missingness, censoring, and truncation

Missing values, censored observations, truncated sampling, and structurally inapplicable fields are different states. Do not collapse them into one generic null.

MCAR means missingness is independent of observed and unobserved values; MAR means it may depend on observed data but not unobserved values conditional on observed data; MNAR means it depends on unobserved values even after conditioning on observed data. These are assumptions about the data process and are not diagnosed by a missingness percentage alone.

Censoring is common in survival analysis and requires methods that use partial event-time information rather than treating censored times as ordinary observations.

## 12. Multiple comparisons

Testing many hypotheses can increase the probability of at least one false rejection. Define test families and make the error criterion explicit.

- Family-wise error rate (FWER): probability of one or more false rejections in a family.
- False discovery rate (FDR): expected proportion of false discoveries among rejected hypotheses, under the procedure's conditions.

Bonferroni, Holm, and Benjamini–Hochberg address different goals and assumptions. Adjustment cannot repair invalid tests, biased sampling, data leakage, or unaccounted post-hoc selection.

## 13. Mathematical result contract

Every inferential result should, when applicable, expose:
- target quantity/estimand and units;
- null and alternative hypotheses;
- estimate and direction;
- standard error and interval estimate;
- test statistic and reference distribution;
- raw and adjusted p-values;
- sample sizes and effective sample sizes;
- method assumptions and diagnostics;
- missing-data and exclusion policy;
- dependence/design specification;
- multiplicity family and correction;
- method/version/parameters and reproducibility metadata;
- warnings and interpretation class.

A method may omit fields that do not apply, but absence must be explicit rather than represented by invented zero values.
