# Causal Estimands and Identification

## 1. Purpose and boundary

This specification defines how the toolkit may represent causal questions while preventing ordinary association or prediction from being mislabeled as causal evidence.

Causal inference is not a test selected from variable types. It is a combination of a well-defined intervention or exposure contrast, a target population, an outcome, a time horizon, an estimand, an identification strategy, and assumptions supported by design and subject-matter knowledge.

The toolkit should support transparent causal-analysis plans and validated estimators. It must not infer causal identification from observational data alone.

## 2. Association, prediction, and causation

Keep three tasks distinct:

- **Association:** describe statistical relationships in observed data.
- **Prediction:** estimate outcomes for new or held-out cases.
- **Causal inference:** estimate outcomes under specified interventions or exposure assignments.

A regression coefficient, correlation, mutual information score, feature importance, or predictive improvement does not by itself identify a causal effect.

## 3. Causal estimand contract

A causal plan must declare:

- target population and eligibility;
- treatment, exposure, or intervention definition;
- comparator or alternative intervention;
- outcome and measurement protocol;
- time zero, follow-up horizon, and censoring strategy;
- assignment or treatment regime;
- causal estimand;
- target-trial or other design description;
- identification strategy and assumptions;
- estimator and uncertainty method;
- sensitivity analyses and limitations.

Potential outcomes provide one common notation. For binary treatment \(A\), let \(Y(1)\) and \(Y(0)\) denote potential outcomes under treatment and control. The average treatment effect is:

\[
ATE=E[Y(1)-Y(0)].
\]

The average treatment effect among treated units is:

\[
ATT=E[Y(1)-Y(0)\mid A=1].
\]

These are different estimands. Other settings may require conditional, marginal, per-protocol, intention-to-treat, instrumental-variable, or policy effects.

## 4. Identification assumptions

For common observational identification using measured covariates, assumptions may include:

- consistency and well-defined treatment versions;
- conditional exchangeability / no unmeasured confounding given specified covariates;
- positivity / overlap;
- correct temporal ordering;
- appropriate handling of interference;
- valid measurement of treatment, outcome, and confounders;
- appropriate selection and censoring assumptions.

These assumptions are not generally testable from observed data alone. Diagnostics can reveal violations or lack of support, but cannot prove exchangeability or absence of unmeasured confounding.

Randomization supports a different identification argument, but still requires attention to noncompliance, attrition, interference, treatment definition, and the estimand implied by the analysis.

## 5. Design and method families

Possible methods include randomized-trial estimators, standardization / g-computation, inverse-probability weighting, doubly robust estimators, matching, instrumental-variable methods, regression discontinuity, difference-in-differences, and synthetic controls.

These methods are not interchangeable. Each has design-specific assumptions, estimands, diagnostics, and failure modes. A method must be unavailable when its required design information is absent.

## 6. Confounding and post-treatment variables

The plan must distinguish pre-treatment confounders, mediators, colliders, instruments, and post-treatment variables where the causal structure is relevant. Automatic covariate inclusion based solely on predictive association is unsafe: conditioning on some variables can introduce bias or change the estimand.

Causal diagrams may document assumptions but do not prove them. The toolkit may store a DAG or equivalent structured causal model with provenance and review status.

## 7. Diagnostics and sensitivity

Include overlap and positivity diagnostics, covariate balance where relevant, weight distribution and influence, model diagnostics, negative-control analyses where justified, alternative specifications, unmeasured-confounding sensitivity analysis, and sensitivity to missingness and measurement error.

Balance after weighting or matching is a diagnostic, not proof that all confounding has been removed.

## 8. Reporting

Report the causal question, estimand, target population, design, identification assumptions, estimator, diagnostics, sensitivity analyses, uncertainty, and limits on generalization. Clearly label assumptions that are supplied by the analyst rather than verified by data.

## 9. Production boundary

Causal methods require explicit opt-in and a reviewed causal analysis plan. If intervention, time ordering, target population, or identification assumptions are unspecified, the toolkit may report associations and request clarification but must not generate causal conclusions. A causal method result must not be promoted solely because the estimator converged or produced a narrow interval.
