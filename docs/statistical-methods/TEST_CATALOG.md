# Statistical test and method catalog

## How to use this catalog

This is the planned method inventory for the production repository. Inclusion means a method is in scope for evaluation and possible implementation; it does not mean it is implemented, validated, or suitable for every dataset.

The toolkit should implement a defensible core first, then expand by family. Each method needs a specification, applicability checks, numerical tests, reference examples, and documented limitations before release.

## A. Descriptive and exploratory summaries

These are foundational methods, not hypothesis tests.

| Method | Mathematical target / purpose | Why include it |
|---|---|---|
| Counts, frequencies, proportions | Empirical category frequencies | Essential for categorical data and quality checks |
| Mean and weighted mean | First moment / weighted average | Common quantitative estimand |
| Median and quantiles | Distribution location | Robust summaries and ordinal/continuous description |
| Variance and standard deviation | Second central moment and scale | Quantifies dispersion |
| MAD and IQR | Robust dispersion | Less sensitive to extreme values |
| Min/max and range | Sample support endpoints | Useful diagnostics, not robust population summaries |
| Skewness and kurtosis | Distribution shape moments | Exploratory indicators; sample-size sensitive |
| Empirical CDF and quantile summaries | Distribution representation | Foundation for distribution comparison |
| Missingness profile | Observed/missing pattern | Reveals comparability and selection concerns |
| Trimmed/winsorized summaries | Robust location and scale | Useful for outliers, with estimand stated |

## B. One-sample inference

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| One-sample t-test | Is a population mean different from a reference? | Independent sample; exact under normal population; outliers matter |
| One-sample proportion test | Does a population proportion equal a reference? | Binary trials and suitable binomial approximation |
| Exact binomial test | Is a binomial probability equal to a specified value? | Independent Bernoulli trials; discreteness affects attainable p-values |
| Sign test | Is a median/paired difference centered at zero under relevant conditions? | Uses signs and discards magnitude; define zero handling |
| Wilcoxon signed-rank one-sample form | Is a symmetric difference distribution centered at zero? | Symmetry matters; not a generic median test |
| Goodness-of-fit tests | Does a sample follow a specified distribution? | Parameter estimation changes null calibration |

## C. Two independent groups

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| Student independent t-test | Difference in means under equal-variance model | Independent observations and equal population variances |
| Welch t-test | Difference in means without equal-variance assumption | Independent observations; still targets means |
| Mann–Whitney U / Wilcoxon rank-sum | Are distributions/ranks stochastically ordered or different? | Not automatically a median test; location-shift reading needs shape assumptions |
| Brunner–Munzel | Probabilistic superiority / relative effect | Useful under unequal distribution shapes |
| Two-sample permutation test | Is a statistic unusual under label exchangeability? | Exchangeability/randomization must be justified |
| Bootstrap contrast | Estimate uncertainty for mean/median/quantile differences | Resampling must match design |
| Two-sample Kolmogorov–Smirnov | Do empirical univariate distributions differ in sup distance? | Standard calibration assumes continuous distributions; ties need care |
| Anderson–Darling two-sample | Distributional difference with tail-sensitive weighting | Specify variant and calibration |
| Cramér–von Mises two-sample | Integrated empirical CDF discrepancy | Specify variant and treatment of ties |
| Energy distance / kernel MMD | Are multivariate distributions equal? | Metric/kernel and calibration choices matter |

## D. Paired and repeated observations

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| Paired t-test | Is mean within-pair difference zero? | Analyze differences; pairs independent of other pairs |
| Wilcoxon signed-rank | Is paired difference distribution centered under symmetry? | Symmetry matters; not simply a median test |
| Paired sign test | Is median paired difference zero under relevant conditions? | Uses direction only |
| Paired permutation/randomization | Is paired contrast unusual under valid within-pair assignment? | Respect pair/block structure |
| Repeated-measures ANOVA | Do means differ across repeated conditions/time? | Sphericity and model assumptions; missingness matters |
| Greenhouse–Geisser / Huynh–Feldt | Adjust repeated-measures inference for sphericity departure | Does not solve all dependence or missingness issues |
| Linear mixed-effects models | Estimate fixed effects with random effects for grouped/repeated data | Correct random-effects structure and convergence |
| Generalized estimating equations | Population-average effects for correlated outcomes | Working correlation and robust variance; cluster count matters |
| Friedman test | Rank-based repeated-condition comparison | Complete blocks; rank distributions, not universal median equality |
| Cochran's Q | Repeated binary outcomes across conditions | Matched binary data; follow-up contrasts need correction |

## E. Three or more groups

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| One-way ANOVA | Equality of group means | Independent errors and model assumptions |
| Welch ANOVA | Equality of means with unequal variances | Independent groups; heteroscedasticity |
| Kruskal–Wallis | Difference in rank distributions | Not a generic median test |
| Mood's median test | Difference in medians | Often low power; ties matter |
| Permutation ANOVA | Group effect under exchangeability | Valid permutation design is essential |
| Levene / Brown–Forsythe | Equality of group spread/variance | Center choice and distribution shape matter |
| Games–Howell | Pairwise means with unequal variances | Post-hoc family must be reported |
| Tukey HSD | All pairwise mean contrasts in ANOVA framework | Model assumptions and family scope |
| Dunnett contrasts | Several treatments vs one control | Define common-control family |
| Dunn rank contrasts | Pairwise rank comparisons | Multiplicity adjustment required |

## F. Categorical and count data

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| Pearson chi-square independence | Are categorical variables associated? | Expected counts/calibration; independent units |
| Chi-square goodness-of-fit | Do category probabilities match specified proportions? | Fixed categories and expected-count conditions |
| Fisher exact | Association in small 2×2 table | Conditional exact inference; two-sided definitions differ |
| Fisher–Freeman–Halton | General r×c exact association | Computationally demanding for larger tables |
| Likelihood-ratio G-test | Categorical model fit/association | Asymptotic approximation and sparse cells |
| McNemar | Paired binary marginal proportions differ | Matched pairs; discordant pairs drive information |
| Bowker symmetry | Symmetry of square matched categorical table | Matched categorical structure |
| Cochran–Mantel–Haenszel | Association stratified across strata | Common-effect assumptions and stratum design |
| Two-proportion z-test | Difference in independent proportions | Approximation conditions |
| Poisson rate comparison | Compare event rates with exposure | Poisson assumptions, offsets, overdispersion |
| Negative-binomial regression | Compare overdispersed counts | Model specification and exposure offsets |

## G. Association, correlation, and dependence

| Method | Typical question | Assumptions and cautions |
|---|---|---|
| Pearson correlation | Linear association between quantitative variables | Outliers; no causal inference |
| Spearman rho | Monotonic rank association | Ties and ordinal handling |
| Kendall tau | Pairwise concordance association | Tie-adjusted variants |
| Point-biserial correlation | Association with a binary indicator | Specific two-group mean relationship under coding |
| Phi coefficient | Association between binary variables | 2×2 structure |
| Cramér's V | Strength of nominal association | Finite-sample bias correction may matter |
| Mutual information | General statistical dependence | Estimation bias and estimator choices |
| Distance correlation | Broad dependence beyond linear correlation | Dimension and calibration considerations |
| Partial correlation | Association conditional on covariates | Not causal adjustment by itself |
| Intraclass correlation | Reliability/agreement or within-cluster similarity | Multiple definitions; model and target must be named |

## H. Variance, dispersion, and agreement

- F-test for two variances: ratio of normal population variances; highly sensitive to non-normality.
- Levene test: equality of variance using deviations from group centers.
- Brown–Forsythe: median-centered variant; distinguish definitions in the literature.
- Fligner–Killeen: rank-based robust scale comparison.
- Bartlett test: equality of variances with strong normality sensitivity.
- Bland–Altman analysis: bias and limits of agreement; repeated measurements require adapted modeling.
- Concordance correlation coefficient: agreement relative to the identity line; distinct from ordinary correlation.
- Intraclass correlation variants: reliability/agreement; state model, unit, single/average, consistency/absolute agreement definition.

## I. Distributional goodness-of-fit and distance

- Shapiro–Wilk: normality departure; not a universal model-adequacy gate.
- Anderson–Darling one-sample: specified-distribution fit; parameter estimation changes calibration.
- Kolmogorov–Smirnov one-sample: supremum empirical-CDF discrepancy; standard null assumes fully specified continuous distribution.
- Cramér–von Mises: integrated CDF discrepancy.
- Chi-square goodness-of-fit: discrete/binned fit; binning affects power.
- Wasserstein distance: transport cost; requires metric and scale.
- Energy distance: distribution discrepancy with metric-based inference.
- Jensen–Shannon divergence: symmetric bounded divergence for probability distributions.
- Kullback–Leibler divergence: asymmetric; can be infinite under support mismatch.
- Total variation: maximum probability discrepancy; difficult to estimate in high-dimensional continuous settings.

## J. Regression and model-based comparisons

Include linear, logistic, multinomial, ordinal, Poisson, negative-binomial, generalized additive, quantile, and robust regression. Include likelihood-ratio, Wald, and score tests only with appropriate model/nesting/regularity conditions. AIC/BIC are model-selection summaries, not hypothesis tests or proof of truth. Cross-validation and held-out metrics compare predictive performance only under leakage-safe splits.

Model-based results require diagnostics, design specification, uncertainty, and validation.

## K. Multivariate comparison

- Hotelling's T-squared: multivariate mean-vector contrast; sample-size/covariance conditions.
- MANOVA: multivariate group effects; identify the test statistic and assumptions.
- PERMANOVA: distance-based group comparison; dispersion differences can confound location interpretation.
- Multivariate energy tests: distributional equality beyond mean vectors.
- Kernel maximum mean discrepancy: kernel-based distribution comparison; kernel choice and calibration matter.
- Canonical correlation: association between variable sets.
- Procrustes analysis: alignment/disparity of configurations; coordinate choices matter.
- PCA score/loading comparisons: account for sign, rotation, and identifiability.
- Covariance/correlation matrix comparisons: dimension and regularization matter.

When p is comparable to or greater than n, use specialized regularization, shrinkage, dimension-aware calibration, or justified dimension reduction. Do not apply ordinary low-dimensional formulas blindly.

## L. Time series, longitudinal, and event-time methods

Include autocorrelation/partial-autocorrelation diagnostics; Ljung–Box residual autocorrelation test; ADF and KPSS stationarity tests (different nulls); change-point and structural-break tests; Mann–Kendall trend tests with serial-dependence adjustment; time-series regression/intervention analysis; rolling-origin forecast comparisons; Kaplan–Meier and log-rank; Cox regression with proportional-hazards diagnostics; and competing-risk methods where event types preclude one another.

Preserve time order. Random shuffling is generally invalid for time-dependent data. Represent censoring and competing events explicitly.

## M. Equivalence, non-inferiority, and practical significance

Include two one-sided tests (TOST), non-inferiority procedures, confidence-interval inclusion within prespecified bounds, and smallest-effect-of-interest thresholds. Margins require substantive justification and should not be chosen after seeing results.

A conventional failure to reject a difference null does not establish equivalence.

## N. Power and sample-size planning

Include prospective power analysis for specified effect/design/alpha/method; minimum detectable effect; precision/sample-size planning based on interval width; cluster design effects and intraclass correlation; and simulation-based power for complex designs.

Post-hoc observed power derived from the observed effect and p-value should not be presented as additional evidence. Emphasize interval width and sensitivity to plausible effects.

## Implementation priority

1. Descriptive summaries and data diagnostics.
2. One-sample, independent two-group, paired, and multi-group core comparisons.
3. Categorical tests and association measures.
4. Effect sizes, confidence intervals, and multiplicity control.
5. Robust, permutation, and bootstrap methods.
6. Regression and generalized linear models.
7. Multivariate and distribution-distance methods.
8. Longitudinal, time-series, survival, equivalence, and specialized methods.

Priority reflects common use and the ability to establish a reliable foundation—not a claim that simpler methods are always more scientifically important.
