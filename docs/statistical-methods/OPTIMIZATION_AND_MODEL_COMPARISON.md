# Mathematical Optimization and Model Comparison

## 1. Purpose

Optimization methods estimate parameters, select models, tune hyperparameters, and identify solutions under constraints. Model comparison evaluates fit, predictive performance, complexity, or decision utility. These are related but distinct tasks.

The toolkit must state the objective being optimized and the target used to compare models. A numerically optimal solution is not necessarily statistically valid, identifiable, stable, interpretable, or useful.

## 2. Objective functions

A general optimization problem is

\[
\min_{\theta\in\Theta} L(\theta;D)
\]

subject to constraints \(g_j(\theta)\leq 0\) and \(h_k(\theta)=0\). The objective L, feasible set Θ, constraints, data, and optimization algorithm must be recorded.

Common objectives include negative log-likelihood, least-squares loss, absolute loss, regularized loss, and predictive scoring rules. Their scales and interpretations differ.

## 3. Parameter estimation

Maximum likelihood estimates are

\[
\widehat\theta_{MLE}=\arg\max_\theta p(D|\theta).
\]

Least squares minimizes residual sum of squares under a specified model. Robust estimators may use alternative loss functions. The method registry must distinguish objective minimization from inferential uncertainty about the resulting estimate.

Optimization convergence does not establish identifiability, correct model specification, or unbiased estimation.

## 4. Regularization

A regularized objective may be written

\[
\widehat\theta=\arg\min_\theta
\left[L(\theta;D)+\lambda\Omega(\theta)\right],
\]

where Ω is a penalty and λ controls its strength. Examples include L1, L2, elastic-net, and structured penalties.

Regularization changes the estimation target and introduces tuning choices. Report penalty form, λ selection procedure, scaling, and stability. Post-selection inference requires special treatment.

## 5. Model fit versus predictive performance

In-sample fit generally improves as model flexibility increases. It is not a reliable standalone measure of generalization. Predictive comparisons should use appropriate held-out data, cross-validation, or other design-valid evaluation.

For temporal, clustered, grouped, or repeated data, random row-wise splitting may leak information. The validation split must match the intended deployment/generalization target.

## 6. Model comparison criteria

Possible criteria include:
- likelihood-ratio tests for nested models under their conditions;
- AIC and BIC with their respective interpretations and assumptions;
- cross-validation estimates of predictive performance;
- proper scoring rules such as log loss or Brier score;
- Bayesian predictive criteria such as WAIC and LOO;
- domain-specific utility or loss.

These criteria answer different questions. AIC is not a hypothesis test; BIC is not a universal measure of truth; cross-validation estimates depend on the split design; predictive scores do not establish causal validity.

## 7. Nested and non-nested comparisons

Likelihood-ratio tests require suitable nested models and regularity conditions; boundary parameters and nonstandard cases require special calibration. Non-nested models may be compared by predictive performance, information criteria where justified, or specialized procedures.

The system must verify whether models are nested rather than infer nesting from similar names or parameter counts.

## 8. Hyperparameter optimization

Hyperparameter tuning may use grid, random, Bayesian, evolutionary, or gradient-based optimization. The search space, objective, budget, random seed, stopping criteria, and validation protocol must be stored.

If the same data are used for tuning and final performance reporting, the estimate may be optimistically biased. Nested cross-validation or a final untouched test set may be required.

## 9. Multi-objective optimization

Model selection may involve competing goals: predictive performance, interpretability, runtime, memory, fairness constraints, robustness, and cost. A scalar weighted objective requires explicit weights and units. Pareto-frontier reporting can preserve trade-offs without concealing them in an arbitrary composite score.

The toolkit should not imply a unique best model when multiple solutions are non-dominated.

## 10. Constrained and robust optimization

Constraints may encode parameter bounds, monotonicity, sparsity, resource budgets, or domain requirements. Robust optimization addresses uncertainty in inputs or model assumptions, but its uncertainty set and conservatism must be specified.

Feasibility, constraint violations, solver tolerances, and optimality gaps should be reported.

## 11. Numerical optimization diagnostics

Record:
- algorithm and implementation version;
- initialization and random seed;
- stopping criteria and tolerances;
- convergence status;
- gradient or residual diagnostics;
- iteration count and objective trace;
- constraint violations;
- sensitivity to initialization;
- local versus global optimality claims.

For non-convex objectives, convergence to a stationary point does not establish a global optimum.

## 12. Uncertainty after optimization

Standard errors and confidence intervals depend on estimator properties and regularity conditions. Bootstrap procedures must repeat the relevant fitting and selection steps when those steps contribute to uncertainty. Ignoring model selection or tuning can understate uncertainty.

For machine-learning models, predictive uncertainty and parameter uncertainty are distinct and should be labeled separately.

## 13. Comparing fitted models across datasets

A model fitted to dataset A and another fitted to dataset B are comparable only when outcome definitions, predictors, units, preprocessing, target populations, and evaluation protocols are sufficiently aligned.

Possible comparisons include:
- parameter differences on common scales;
- predictive performance on a common evaluation population;
- calibration differences;
- residual distribution differences;
- stability and sensitivity;
- decision utility under a common loss function.

Different models may have incomparable parameterizations. In that case, compare predictions or other common estimands rather than raw coefficients.

## 14. Production tiers

**Core:** least squares and likelihood-based estimation for supported models, reproducible cross-validation, standard predictive scores, and transparent optimization diagnostics.

**Advanced:** regularized estimation, nested model tests, hyperparameter search, Bayesian optimization, multi-objective analysis, and robust optimization.

**Specialized:** large-scale non-convex optimization, constrained domain-specific solvers, distributionally robust optimization, and post-selection inference.

Production acceptance requires reference problems, numerical tolerance tests, adversarial/ill-conditioned cases, reproducibility checks, leakage tests, and performance benchmarks.
