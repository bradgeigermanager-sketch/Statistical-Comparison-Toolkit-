# Measurement Error, Reliability, and Measurement Invariance

## 1. Purpose

This specification addresses whether observed values adequately represent the intended constructs and whether measurements are sufficiently reliable and comparable across instruments, raters, occasions, and populations.

Statistical comparison is only meaningful when the measurement process is understood. Two fields can share a name and unit yet differ in operational definition, calibration, error, or construct meaning.

## 2. Measurement model

A simple measurement-error model is:

\[
X_{obs}=X_{true}+\varepsilon,
\]

where \(\varepsilon\) is measurement error. This additive model is only one possibility; multiplicative, heteroscedastic, correlated, and systematic errors may require different models.

Distinguish:
- random error from systematic bias;
- repeatability from reproducibility;
- within-rater from between-rater variation;
- instrument calibration from construct validity;
- measurement precision from measurement accuracy.

Measurement error can attenuate associations, distort group contrasts, and change estimated variance. Differential error between groups can create or conceal differences.

## 3. Reliability

Reliability concerns the proportion or structure of variation attributable to stable signal under a defined measurement design. It is not one universal statistic.

Candidate approaches include test–retest reliability, inter-rater reliability, intraclass correlation coefficients, coefficient alpha and omega for suitable scales, generalizability theory, and repeatability coefficients.

Each method must specify:
- measurement design and source of repeated variation;
- target of reliability (consistency, absolute agreement, rank ordering);
- model and variance components;
- fixed or random raters and items;
- confidence interval method;
- assumptions and interpretation.

A high reliability coefficient does not establish validity. Reliability depends on population heterogeneity and measurement design.

## 4. Agreement and calibration

Correlation measures association, not agreement. Two instruments can correlate perfectly while differing by a constant offset or scale factor.

Agreement methods may include Bland–Altman analysis for suitable continuous paired measurements, concordance measures, ICC variants, calibration curves, and measurement-error models. Each answers a different question.

For paired measurement differences \(d_i=x_i-y_i\), a simple agreement analysis examines mean bias and limits of agreement, while checking whether differences vary with measurement magnitude. Limits of agreement are not automatically acceptable clinical or operational tolerances; tolerances must be specified by domain context.

## 5. Measurement invariance

When comparing latent constructs across groups or time, measurement invariance asks whether the measurement model operates comparably. In common factor-model settings, levels may include configural, metric, scalar, and stricter residual invariance.

The precise hierarchy and tests depend on the model and estimator. Failure of invariance can make latent mean or relationship comparisons misleading. Partial invariance and differential item functioning require explicit models and interpretation.

## 6. Data and metadata contract

Record instrument/version, item wording, scale range, unit, calibration, rater identity policy, occasion, administration conditions, scoring algorithm, language/translation version, population, and known measurement changes.

Semantic mapping must not declare two variables equivalent solely because names or units match. Mapping confidence should include measurement-definition compatibility.

## 7. Error correction and latent-variable methods

Possible methods include errors-in-variables regression, regression calibration, SIMEX, latent-variable models, item-response theory, and calibration correction. These methods require additional data or assumptions, such as validation samples, replicate measurements, known error variance, or an identifiable measurement model.

Do not “correct” measurements by an assumed reliability coefficient without documenting the model and uncertainty.

## 8. Validation and reporting

Validate with repeated-measure and rater designs, simulated known variance components, calibration standards, and known invariance scenarios. Report reliability target, model, estimate, interval, agreement limits where relevant, instrument details, invariance evidence, and unresolved limitations.

## 9. Production boundary

Measurement comparison methods require explicit measurement-design metadata and method-specific contracts. Correlation must never be automatically substituted for agreement, and reliability must never be presented as proof of construct validity or measurement invariance.
