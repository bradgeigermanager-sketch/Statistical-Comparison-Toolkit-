# Distribution Comparison Mathematics

## 1. Purpose

This document defines mathematical approaches for comparing empirical and modeled distributions. Distribution comparison is distinct from comparing means, medians, variances, or individual observations: two distributions can share one or more summary statistics while differing in shape, tails, multimodality, dependence, or support.

The toolkit should expose the target of comparison and the mathematical properties of each measure rather than treating all distribution distances as interchangeable.

## 2. Probability distributions and empirical measures

A probability distribution is a probability measure P over a measurable space. For observations x_1,...,x_n, the empirical measure is

\[
\widehat P_n=\frac{1}{n}\sum_{i=1}^{n}\delta_{x_i},
\]

where \(\delta_{x_i}\) is a point mass at observation x_i.

For two samples, \(\widehat P_n\) and \(\widehat Q_m\) may be compared directly, but inference depends on how observations were sampled and whether samples are independent, paired, clustered, weighted, or temporally dependent.

The system must distinguish:
- empirical sample distribution;
- estimated population distribution;
- parametric fitted distribution;
- posterior predictive distribution;
- weighted or survey distribution;
- conditional distribution;
- joint or multivariate distribution.

## 3. Equality, difference, distance, and divergence

The null hypothesis of distributional equality is commonly expressed as H0: P = Q. A test statistic measures departure from this null, but its scale and interpretation vary by method.

A **metric** satisfies non-negativity, identity of indiscernibles, symmetry, and the triangle inequality. A **divergence** may be asymmetric and may fail the triangle inequality. A **test statistic** need not be a metric or divergence.

The interface must label the mathematical category and avoid calling every numerical discrepancy a distance.

## 4. Univariate distribution comparisons

### 4.1 Kolmogorov–Smirnov distance

For cumulative distribution functions F and G,

\[
D_{KS}=\sup_x |F(x)-G(x)|.
\]

The two-sample KS test is sensitive to the maximum vertical separation of empirical CDFs. Its conventional null distribution and p-value require appropriate sampling assumptions; ties, discrete data, and dependence require special treatment.

### 4.2 Cramér–von Mises and Anderson–Darling

Cramér–von Mises procedures integrate squared CDF discrepancies. Anderson–Darling procedures weight discrepancies to increase sensitivity in tails. The exact weighting, reference distribution, and parameter-estimation correction matter.

### 4.3 Wasserstein distance

For distributions on a metric space with finite p-th moments, the p-Wasserstein distance is

\[
W_p(P,Q)=\left(\inf_{\pi\in\Pi(P,Q)}
\int d(x,y)^p\,d\pi(x,y)\right)^{1/p}.
\]

In one dimension, W1 can be represented as the integral of the absolute difference between CDFs under suitable conditions. Wasserstein distance has an interpretable transport perspective and accounts for geometry of the sample space. Units follow the underlying metric for W1; higher orders scale accordingly.

### 4.4 Energy distance

For random vectors X and Y with suitable finite moments, energy distance can be expressed through expectations of pairwise distances:

\[
\mathcal E(P,Q)=2E\|X-Y\|-E\|X-X'\|-E\|Y-Y'\|.
\]

Conventions sometimes differ by a square or constant factor; the implementation must specify its convention. It can be used for multivariate distribution comparison with appropriate conditions.

## 5. Divergences and information-based discrepancies

### 5.1 Kullback–Leibler divergence

\[
D_{KL}(P\|Q)=\int \log\left(\frac{dP}{dQ}\right)dP,
\]

when P is absolutely continuous with respect to Q. KL divergence is generally asymmetric and may be infinite. Estimation from finite samples is difficult, especially in high dimensions or where support is sparse.

### 5.2 Jensen–Shannon divergence

Jensen–Shannon divergence uses the mixture M = (P+Q)/2:

\[
JS(P,Q)=\tfrac12D_{KL}(P\|M)+\tfrac12D_{KL}(Q\|M).
\]

It is symmetric and bounded under the usual logarithm convention; its square root is a metric under standard conditions. The base of the logarithm determines units.

### 5.3 Other divergences

The catalog may include Hellinger distance, total variation distance, Rényi divergence, and chi-square divergence. Each requires explicit support, normalization, and estimation conditions. No divergence should be selected solely because it returns a finite number.

## 6. Kernel methods and maximum mean discrepancy

For a positive-definite kernel k, maximum mean discrepancy compares kernel mean embeddings:

\[
MMD^2(P,Q)=E[k(X,X')]+E[k(Y,Y')]-2E[k(X,Y)].
\]

With an appropriate characteristic kernel, MMD can distinguish distributions. Kernel choice and bandwidth materially affect sensitivity. Permutation calibration must respect the sampling design and exchangeability assumptions.

## 7. Multivariate distribution comparisons

Multivariate methods include energy tests, kernel two-sample tests, multivariate Cramér–von Mises approaches, and selected depth-based methods. Their performance depends on dimension, sample size, scaling, dependence, and geometry.

Coordinate-wise testing is not equivalent to a joint multivariate test. If multiple coordinates are tested separately, multiplicity and dependence among tests must be addressed.

## 8. Conditional and joint distribution comparisons

The toolkit should distinguish marginal equality P_X = Q_X from joint equality P_(X,Y) = Q_(X,Y), and from conditional equality P(Y|X) = Q(Y|X). Marginals may agree while dependence structures differ.

Conditional comparisons require a defined conditioning set, support overlap, and method appropriate to the data-generating design. High-dimensional conditional distribution testing is a specialized capability and should not be implied by generic field matching.

## 9. Discrete, categorical, and mixed distributions

For categorical distributions, total variation, chi-square-based methods, likelihood-ratio methods, and exact procedures may be appropriate depending on expected counts and sampling design. For mixed data, a distance must respect the variable types and scale; arbitrary numeric encoding can create meaningless geometry.

## 10. Weighted, censored, and truncated observations

Survey weights, importance weights, censoring, truncation, and detection limits alter the empirical distribution and its uncertainty. The toolkit must preserve these mechanisms as metadata and select methods that support them. Treating censored values as exact observations at the censoring boundary generally changes the estimand and can bias results.

## 11. Inference and uncertainty

A distance estimate is descriptive unless accompanied by a valid inferential procedure. Uncertainty can be estimated by:
- design-consistent bootstrap;
- permutation under valid exchangeability;
- asymptotic reference distributions;
- parametric bootstrap under a justified model.

Bootstrap units must match the sampling unit, cluster, pair, or time block. Permutation must not break matching, clusters, temporal structure, or treatment allocation restrictions.

Report estimate, units, sample sizes, uncertainty interval where supported, test statistic, p-value where applicable, null hypothesis, and calibration method.

## 12. Practical interpretation

A small distance does not automatically establish equivalence. A large distance does not automatically imply practical importance. Practical thresholds must be defined in the relevant domain and scale, ideally before examining results.

The system should allow users to compare:
- statistical evidence against equality;
- magnitude of discrepancy;
- uncertainty in discrepancy;
- prespecified acceptable discrepancy;
- robustness across reasonable metrics.

## 13. Production method tiers

**Core candidates:** empirical CDF summaries, KS distance/test for suitable continuous independent samples, Wasserstein-1 in supported settings, energy distance, categorical distribution summaries and selected tests.

**Advanced candidates:** Cramér–von Mises, Anderson–Darling variants, MMD, Jensen–Shannon and Hellinger estimates, weighted and multivariate procedures.

**Specialized/research candidates:** high-dimensional conditional tests, complex mixed-type optimal transport, robust divergence estimation under severe support mismatch, and methods requiring specialized asymptotics.

Every implementation must specify estimand, metric/divergence convention, support conditions, sample design, calibration, numerical stability, and validation tests.
