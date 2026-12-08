# Bayesian Statistical Comparison Framework

## 1. Purpose

This document specifies Bayesian methods as a complementary inferential framework. Bayesian analysis represents uncertainty through probability distributions over unknown quantities, conditional on observed data and a model. It is not merely a replacement p-value calculation and should not be presented as such.

The toolkit should support Bayesian methods through explicit model specifications, prior provenance, posterior computation diagnostics, and interpretable posterior summaries.

## 2. Bayes' theorem and posterior inference

For parameter \(\theta\), data y, likelihood p(y|\theta), and prior p(\theta),

\[
p(\theta|y)=\frac{p(y|\theta)p(\theta)}{p(y)}.
\]

The posterior is conditional on both the likelihood/model and prior. Results must therefore retain model identity, prior specification, data version, and computation settings.

## 3. Posterior summaries

Supported summaries may include:
- posterior mean, median, and quantiles;
- credible intervals;
- posterior probability of a directional or threshold event;
- posterior predictive distributions;
- posterior contrasts and transformations.

A 95% credible interval has a posterior probability interpretation conditional on the model and prior. It is not generally interchangeable with a frequentist 95% confidence interval.

## 4. Comparing groups and effects

For a difference parameter \(\Delta=\theta_A-\theta_B\), useful outputs include posterior distribution of Δ, credible interval, and probabilities such as P(Δ > 0 | y) or P(|Δ| < δ | y). The threshold δ should be domain-defined and preferably prespecified.

For ratio or multiplicative effects, define the parameterization and scale explicitly. Posterior probabilities depend on the model and prior; they are not universal properties of the data alone.

## 5. Bayesian equivalence and practical significance

Bayesian evidence for practical equivalence may be expressed as

\[
P(-\delta<\Delta<\delta\mid y),
\]

where δ is a meaningful equivalence region. This differs from simply observing a nonsignificant frequentist test. Report sensitivity to δ and prior choices.

## 6. Bayes factors and model comparison

For models M1 and M0,

\[
BF_{10}=\frac{p(y|M_1)}{p(y|M_0)},
\]

where each marginal likelihood integrates the likelihood over the model's prior. Bayes factors can be sensitive to prior specification, especially for parameters not identified under the null. Prior choices must be justified and reported.

Information criteria such as WAIC and leave-one-out cross-validation estimate predictive performance and are not Bayes factors. They should be labeled distinctly and interpreted according to their own assumptions.

## 7. Hierarchical and partial-pooling models

Hierarchical models represent group-level parameters as drawn from shared population distributions. Partial pooling can stabilize estimates across groups while retaining heterogeneity. The toolkit should distinguish complete pooling, no pooling, and partial pooling, and report the hierarchy and group-level variance.

Hierarchical modeling is particularly relevant when many instances or groups are compared, but it does not automatically eliminate multiplicity or model misspecification concerns.

## 8. Posterior predictive checks

Posterior predictive checks compare observed data with replicated data generated under the fitted model. They can reveal model-data discrepancies but do not prove that a model is correct.

Checks should target relevant features: marginal distributions, tails, dependence, group variation, temporal structure, zero inflation, and missingness mechanisms where modeled.

## 9. Computation and diagnostics

For MCMC-based inference, production support must assess:
- convergence across chains;
- effective sample size;
- autocorrelation and mixing;
- divergent transitions where applicable;
- energy diagnostics and sampler-specific warnings;
- Monte Carlo standard errors;
- sensitivity to initialization and parameterization.

For variational inference, optimization convergence does not guarantee accurate posterior approximation. Approximation quality must be assessed where possible.

A posterior result must not be reported as production-ready when critical diagnostics fail. Numerical convergence is not proof of model validity.

## 10. Prior specification and sensitivity

Record prior distributions, hyperparameters, rationale, source, and whether priors are weakly informative, informative, hierarchical, or data-dependent. Sensitivity analysis should vary defensible priors and show whether conclusions materially change.

Data-dependent priors require careful treatment to avoid double use of data or invalid evidence calculations.

## 11. Bayesian treatment of complex designs

Bayesian models can represent repeated measures, clusters, time series, censoring, missingness, latent variables, and measurement error. The model must reflect the actual sampling and dependence structure. A Bayesian label does not repair an incorrect design model.

## 12. Multiplicity and many comparisons

Bayesian hierarchical models can partially pool estimates and provide joint posterior summaries, but the toolkit must not claim that Bayesian analysis automatically solves multiplicity. Selection, reporting, and decision thresholds still matter.

For large-scale comparisons, report the family of outcomes and the joint or hierarchical structure. Distinguish posterior probability statements for each effect from the probability that any effect exceeds a threshold.

## 13. Decision theory

Bayesian decision analysis combines posterior uncertainty with a loss or utility function. The optimal action minimizes posterior expected loss (or maximizes expected utility). Decision recommendations require an explicit loss function and decision context; posterior probability alone does not determine the best action.

## 14. Result contract

A Bayesian result should include:
- model and likelihood specification/version;
- prior specification/version;
- posterior target and parameterization;
- posterior summaries and credible intervals;
- posterior event probabilities where requested;
- computation algorithm and settings;
- convergence and approximation diagnostics;
- posterior predictive checks;
- sensitivity analysis;
- data and transformation provenance.

## 15. Production tiers

**Core candidates:** conjugate/simple models with well-understood computation, posterior summaries, credible intervals, and posterior probabilities for prespecified contrasts.

**Advanced:** hierarchical models, posterior predictive workflows, Bayesian regression, and carefully validated model comparison.

**Specialized:** complex latent-variable models, high-dimensional Bayesian models, nonparametric Bayes, and evidence calculations requiring sophisticated numerical integration.

Each production method requires reference calculations, simulation-based calibration where appropriate, posterior diagnostic tests, prior-sensitivity tests, and documented limitations.
