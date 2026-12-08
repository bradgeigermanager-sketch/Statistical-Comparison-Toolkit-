# Information Theory for Dataset and Variable Comparison

## 1. Purpose

Information theory provides measures of uncertainty, dependence, information gain, and discrepancy between probability distributions. It can support comparison of datasets, variables, models, and representations, but information-theoretic quantities are not interchangeable with ordinary statistical effect sizes or hypothesis tests.

## 2. Entropy

For a discrete random variable X with probability mass function p(x), Shannon entropy is

\[
H(X)=-\sum_x p(x)\log p(x).
\]

For continuous variables, differential entropy uses an integral but is coordinate- and scale-dependent and can be negative. The toolkit must not compare discrete entropy and differential entropy as if they shared an invariant scale.

The logarithm base determines units: base 2 gives bits; base e gives nats.

## 3. Joint and conditional entropy

Joint entropy H(X,Y) measures uncertainty in the pair. Conditional entropy is

\[
H(Y|X)=H(X,Y)-H(X).
\]

Conditional entropy depends on the distribution and can be affected by estimation error and finite-sample bias. It is not a causal measure.

## 4. Mutual information

Mutual information is

\[
I(X;Y)=\sum_{x,y}p(x,y)\log\frac{p(x,y)}{p(x)p(y)}
\]

for discrete variables, with an analogous measure for continuous distributions. It quantifies statistical dependence and is zero under independence under standard conditions.

Mutual information can detect nonlinear dependence that correlation misses, but estimation is challenging for continuous and high-dimensional data. Estimator choice, discretization, bandwidth, bias correction, and sample size must be reported.

## 5. Conditional mutual information

\[
I(X;Y|Z)=H(X|Z)-H(X|Y,Z)
\]

measures dependence between X and Y conditional on Z. It is not automatically evidence of a direct causal relationship. Conditioning can introduce bias in some causal structures, and the conditioning set must be justified.

## 6. KL divergence and related quantities

KL divergence measures information discrepancy between distributions and is generally asymmetric. Jensen–Shannon divergence, cross-entropy, and related quantities can support model or distribution comparison. See the distribution comparison document for support conditions, metric properties, and estimation concerns.

Cross-entropy between a true distribution P and model Q is

\[
H(P,Q)=-E_P[\log q(X)].
\]

It combines entropy of P and KL divergence from P to Q. In predictive evaluation, log loss is a proper scoring rule when evaluated under an appropriate data-generating and validation setup.

## 7. Information gain and feature comparison

Information gain can be expressed as a reduction in uncertainty, often through mutual information. It may be used for feature screening or decision-tree splitting. Screening many features creates selection effects; rankings are exploratory unless validated on independent data or within a proper nested validation procedure.

Information gain is not equivalent to causal importance, unique contribution, or out-of-sample predictive value.

## 8. Comparing representations and datasets

Information-theoretic comparison may assess:
- entropy changes across versions or populations;
- changes in dependence between variables;
- conditional dependence structure;
- distributional divergence;
- predictive log-score differences;
- information retained or lost under a transformation.

A comparison requires aligned variable definitions, compatible measurement procedures, and explicit handling of sample design.

## 9. Estimation challenges

Common issues include:
- finite-sample bias;
- sparse contingency tables;
- high-dimensional sparsity;
- discretization sensitivity;
- bandwidth and neighborhood selection;
- support mismatch;
- measurement noise;
- unequal sample sizes;
- repeated observations and clustering.

Bias correction does not guarantee consistency or remove all estimator dependence. Uncertainty should be estimated with design-consistent resampling or suitable asymptotic theory.

## 10. Normalization

Normalized mutual information and entropy-normalized scores have multiple definitions. The exact formula must be named and stored. Normalization can aid comparison but may alter interpretation and may behave unexpectedly when entropies are small or zero.

The toolkit must never report a generic field called simply `normalized_information_score` without the formula, base, estimator, and normalization convention.

## 11. Information theory and causal inference

Mutual information and conditional mutual information are measures of statistical dependence, not causal effects. Causal interpretation requires a causal model, assumptions about confounding and selection, and an identification strategy.

## 12. Production tiers

**Core:** discrete entropy, joint/conditional entropy for supported discrete tables, mutual information with clearly specified estimators, cross-entropy/log loss for predictive models.

**Advanced:** continuous mutual-information estimators, conditional mutual information, normalized information measures, and information-theoretic feature screening with validation safeguards.

**Specialized:** high-dimensional information estimation, complex mixed-type variables, and causal information decomposition.

Production validation must include known independent and dependent distributions, estimator bias simulations, sample-size sensitivity, invariance checks where theoretically expected, and reproducibility across random seeds.
