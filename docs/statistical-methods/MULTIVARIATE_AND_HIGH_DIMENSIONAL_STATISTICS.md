# Multivariate and High-Dimensional Statistics

## 1. Purpose

This document defines requirements for comparing multiple variables jointly and for analyzing data in which the number of variables p may be large relative to the number of observations n. The toolkit must distinguish genuinely multivariate questions from collections of univariate tests.

High-dimensional methods often require regularization, dimension reduction, structural assumptions, or specialized calibration. These assumptions must be explicit and must not be hidden behind generic execution.

## 2. Data representation

Represent an aligned data matrix as

\[
X\in\mathbb R^{n\times p},
\]

where rows correspond to observational units and columns to variables. For a second group, use Y with compatible feature definitions. Compatibility requires semantic correspondence, compatible units and transformations, and a defensible row/feature alignment.

The toolkit must retain:
- observational unit and sampling design;
- feature definitions and units;
- transformations and scaling;
- missingness patterns;
- group membership and repeated measures;
- feature selection history;
- covariance and dependence assumptions.

A matrix with the same number of columns is not necessarily semantically aligned.

## 3. Mean vectors and covariance matrices

For a random vector X with finite second moments, the mean vector is

\[
\mu=E[X],
\]

and covariance matrix is

\[
\Sigma=E[(X-\mu)(X-\mu)^T].
\]

Comparisons may target:
- equality of mean vectors;
- selected mean contrasts;
- equality or structure of covariance matrices;
- correlation matrices;
- eigenvalues/eigenspaces;
- precision matrices;
- dependence or conditional-independence structure.

Equality of means does not imply equality of covariance or joint distributions.

## 4. Classical multivariate methods

Hotelling's T-squared is a multivariate analogue of a mean comparison under assumptions including an appropriate multivariate normal model and covariance structure. MANOVA compares multivariate group means using defined test criteria. Their assumptions, sample-size requirements, singularity constraints, and robustness limitations must be documented.

Classical covariance equality procedures can be sensitive to departures from distributional assumptions. A failed assumption check should qualify or block a method according to its declared contract; it should not silently trigger a different test.

## 5. Covariance and correlation structure

Comparing covariance matrices requires attention to scale, sample size, conditioning, and positive-definiteness. Correlation matrices remove marginal scale but do not remove confounding or establish causal dependence.

Possible targets include:
- Frobenius norm difference;
- operator norm difference;
- eigenvalue spectrum differences;
- selected covariance contrasts;
- structured covariance parameters;
- precision-matrix differences.

A matrix norm is a descriptive discrepancy unless paired with a valid inferential procedure. Report the norm, normalization, matrix dimension, and estimation method.

## 6. Distance and geometry in feature space

Euclidean distance is sensitive to scale and correlated features. Mahalanobis distance incorporates covariance:

\[
d_M(x,y)=\sqrt{(x-y)^T\Sigma^{-1}(x-y)},
\]

when the covariance estimate is invertible and appropriate. In high dimensions, the sample covariance may be singular or unstable, requiring regularization or structured estimation.

Other geometries may be appropriate for compositional, categorical, sparse, functional, or manifold-valued data. A generic numeric vector interface must not imply that Euclidean geometry is universally meaningful.

## 7. High-dimensional regimes

When p is comparable to or greater than n:
- sample covariance matrices may be singular;
- estimates may have high variance;
- classical asymptotic approximations may fail;
- variable selection creates selection bias;
- distances can concentrate;
- multiple testing burden increases;
- model overfitting becomes likely.

Methods may require sparsity, low-rank structure, factor models, shrinkage, robust estimators, or regularized optimization. Each structural assumption must be visible in the plan and result.

## 8. Regularization and shrinkage

Regularization stabilizes estimation by adding constraints or penalties. Examples include ridge-type covariance shrinkage, sparse precision estimation, and low-rank approximations.

Regularized estimates depend on tuning parameters. Tuning must be documented, and uncertainty calculations must account for tuning where relevant. A regularized matrix estimate is not interchangeable with an unregularized sample estimate.

## 9. Dimension reduction

PCA, factor analysis, and other dimension-reduction methods can support exploration and visualization. They do not preserve every aspect of the original data, and a difference in projected space may not equal a difference in the full space.

The toolkit should record:
- transformation and fitted parameters;
- centering/scaling;
- selected dimension;
- explained variance or analogous fit diagnostics;
- training data and leakage boundaries;
- projection stability;
- whether comparison is in original or reduced space.

UMAP and t-SNE are primarily nonlinear visualization tools; distances in their embeddings should not be treated as direct inferential evidence about original-space geometry without method-specific justification.

## 10. Multivariate distribution testing

Joint distribution tests include energy distance and kernel MMD under suitable conditions. They can detect differences not reducible to mean vectors, but their power and calibration depend on dimension, kernel or metric, sample size, and dependence.

Coordinate-wise tests answer separate marginal questions. They can miss dependence changes where all marginal distributions remain unchanged.

## 11. Multiple outcomes and multivariate multiplicity

A single multivariate omnibus test and many univariate tests have different hypotheses and interpretations. The plan must identify whether the scientific target is joint change, any individual outcome change, a prespecified contrast, or a family of effects.

Multiplicity control remains necessary for multiple follow-up contrasts, feature screening, or repeated model selection.

## 12. Missing data and alignment

Multivariate methods may require complete-case matrices, imputation, likelihood-based estimation, or methods designed for incomplete data. Complete-case analysis can change the target population and reduce power. Imputation must be performed within validation boundaries and must preserve relevant multivariate structure.

Rows must represent comparable units. Unmatched rows do not become paired merely because they occupy the same index.

## 13. Functional, compositional, and structured data

Functional observations, time series, spatial fields, networks, compositional vectors, and tensors may require domain-specific mathematical structures. For compositional data, relative information and simplex geometry matter; ordinary Euclidean analysis on raw proportions can be misleading.

The method registry should support specialized data families through explicit adapters and contracts rather than forcing them into an ordinary dense matrix.

## 14. Reporting

Report the feature set, sample sizes, dimensions, design, scaling, missing-data strategy, estimator, regularization, tuning, test statistic, null hypothesis, uncertainty, diagnostics, and whether the result is in original or transformed space.

## 15. Production tiers

**Core:** descriptive multivariate summaries, covariance/correlation estimates, PCA as exploratory analysis, supported energy/MMD procedures, and carefully specified classical methods.

**Advanced:** regularized covariance/precision comparisons, structured multivariate models, robust high-dimensional inference, and multivariate missing-data procedures.

**Specialized:** functional, compositional, spatial, tensor, and high-dimensional conditional inference.

Production acceptance requires simulation studies across n/p regimes, singularity and collinearity tests, missingness scenarios, numerical stability checks, and explicit validation of assumptions.
