# Effect sizes, confidence intervals, and uncertainty

## 1. Why effect sizes are essential

A test statistic and p-value do not communicate magnitude or practical importance. The same effect can produce different p-values under different sample sizes; a tiny effect can be detectable in a very large sample, while an important effect can remain uncertain in a small sample.

Report a quantity in the original measurement scale whenever possible, with a standardized effect as a supplement when useful.

## 2. Difference and ratio measures

### Mean difference

Δ̂μ = x̄A − x̄B.

Interpret in original units. Unit compatibility and measurement comparability are mandatory.

### Proportion difference

Δ̂p = p̂A − p̂B.

Risk ratio and odds ratio may also be useful where design and scientific question justify them. These measures are not interchangeable.

### Ratios and log ratios

A ratio can be meaningful for positive measurements, rates, and multiplicative effects. Handle zero values carefully and require a defensible scale. Log transformation changes the model and interpretation; it is not generic normalization.

### Quantile differences

Δ̂q = Q̂A(q) − Q̂B(q).

Quantile contrasts are useful when distribution tails or medians matter. Uncertainty methods must respect sample size and quantile behavior.

## 3. Standardized mean effects

Common standardized effects include Cohen's d, Hedges' g, and paired standardized mean differences. Their denominators differ. Pooled-standard-deviation standardization encodes a variance assumption; alternatives may be more appropriate under heteroscedasticity.

Every standardized effect declares numerator contrast, denominator definition, small-sample correction, independent/paired design, sign convention, and uncertainty method.

A standardized effect should not replace the original-scale estimate when that scale is interpretable.

## 4. Rank and probabilistic effects

Rank-based methods can be paired with probability of superiority/common-language effect, rank-biserial correlation, Cliff's delta, or a Hodges–Lehmann location-shift estimate under its assumptions.

Do not describe every rank-based effect as a median difference. Distribution shape and stochastic ordering affect interpretation.

## 5. Categorical effects

Possible measures include risk difference, risk ratio, odds ratio, phi coefficient, Cramér's V, and contingency-table residuals. Number needed to treat/harm requires a design and causal interpretation that supports it.

State category ordering, reference levels, denominators, and interval procedure.

## 6. Association measures

Report the association coefficient and uncertainty, not only a p-value: Pearson r for linear association; Spearman rho and Kendall tau for rank association; partial correlation with conditioning set; Cramér's V for nominal association; mutual information or distance correlation for broader dependence.

Association does not imply causation. Covariate adjustment does not automatically remove confounding.

## 7. Dispersion and agreement

Report variance ratios, standard-deviation ratios, robust scale contrasts, ICC definitions, or agreement limits as appropriate. Agreement analysis must distinguish correlation from agreement: two instruments can be highly correlated while disagreeing systematically.

## 8. Confidence and uncertainty intervals

For each interval, record target parameter, nominal confidence level, construction method, standard error or resampling scheme, assumptions, pointwise/simultaneous status, and multiplicity adjustment.

Intervals may be symmetric or asymmetric. Exact, score, likelihood-based, bootstrap, and normal-approximation intervals behave differently. Do not force all intervals into estimate ± margin.

## 9. Bootstrap intervals

Candidate procedures include percentile, basic, studentized, and bias-corrected/accelerated intervals. No single bootstrap interval is universally best. Document sample-size limitations, resampling unit, replicate count, seed, failure behavior, and whether the statistic is smooth or difficult at boundaries.

For clustered data, resample clusters when justified. For paired data, resample pairs. For time series, use an appropriate block or model-based scheme rather than independently resampling rows.

## 10. Practical significance

Allow users to specify smallest effect size of interest, minimal practically important difference, equivalence bounds, and decision thresholds tied to costs or consequences. Record rationale. Do not select thresholds after seeing results to force a desired conclusion.

A statistically detectable result may be practically negligible. An uncertain estimate may still include effects that would be operationally important.

## 11. Reporting rule

A result should ordinarily present:
1. target and contrast;
2. estimate in original units;
3. interval estimate;
4. standardized or domain-specific effect where useful;
5. sample sizes and missingness;
6. test statistic and p-value if testing was requested;
7. practical-threshold interpretation, if prespecified;
8. limitations and assumptions.

Do not reduce a result to a significance badge or binary pass/fail without quantitative context.
