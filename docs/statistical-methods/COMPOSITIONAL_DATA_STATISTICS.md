# Compositional Data Statistics

## 1. Purpose

Compositional data represent parts of a whole. Their components are constrained by a constant sum or total and therefore do not behave like unconstrained Euclidean measurements.

Examples include proportions of a budget, microbial relative abundances, mineral composition, time allocation, and mixtures. Treating components as ordinary independent variables can produce spurious correlations and misleading comparisons.

## 2. Simplex geometry

A D-part composition can be represented as:

\[
\mathbf{x}=(x_1,\ldots,x_D),\qquad x_i\geq 0,\qquad \sum_{i=1}^{D}x_i=1.
\]

The sample space is the simplex, not the full unconstrained real vector space. Multiplying all parts by a common positive constant does not change the composition after closure.

The closure operator is:

\[
C(\mathbf{a})=\left(\frac{a_1}{\sum_j a_j},\ldots,\frac{a_D}{\sum_j a_j}\right).
\]

The toolkit must preserve original totals and denominators when they carry substantive meaning. Relative composition alone may discard information about absolute abundance or scale.

## 3. Log-ratio coordinates

For strictly positive compositions, log-ratio methods represent relative information.

The centered log-ratio transform is:

\[
clr(x_i)=\log\frac{x_i}{g(\mathbf{x})},
\]

where \(g(\mathbf{x})\) is the geometric mean of the components. CLR coordinates sum to zero and have a singular covariance structure.

The isometric log-ratio transform maps compositions into D−1 orthonormal coordinates using a specified sequential binary partition or basis. The chosen basis affects coordinate interpretation even when the underlying geometry is preserved.

Aitchison distance is the Euclidean distance between suitable log-ratio representations and respects relative geometry. It is not the same as raw Euclidean distance between proportions.

## 4. Zeros

Zeros can mean structural absence, sampling zeros, rounded values below detection, or missing/unobserved components. These meanings are not interchangeable.

Log-ratio transforms require positive components. Zero replacement or multiplicative replacement must be explicit, justified, and subjected to sensitivity analysis. Structural zeros may require a separate model rather than arbitrary pseudocounts.

## 5. Comparison targets

Possible questions include:
- difference in relative composition;
- distance between compositions;
- group differences in log-ratio coordinates;
- changes in balances or predeclared component ratios;
- association between compositions and covariates;
- differences in absolute abundance when totals are available.

A component-wise proportion test ignores the closure constraint and may require a joint or compositional model. Component-level follow-ups require multiplicity control.

## 6. Models and inference

Candidate methods include log-ratio transformed regression, compositional ANOVA, balance-based models, Dirichlet and logistic-normal models, and compositional distance methods. Each has distinct distributional assumptions and zero-handling requirements.

For group comparisons, resampling must preserve the sampling design and compositional unit. Permutations require exchangeability at the correct unit and may need restrictions for blocks or repeated measures.

## 7. Metadata contract

Record component definitions, denominator or total, whether totals are fixed or observed, measurement units, detection limits, zero meanings, component inclusion/exclusion, aggregation rules, and any subcomposition selection.

Subcomposition selection changes the information represented and may change the scientific question. Record it as a transformation, not a harmless filter.

## 8. Validation and reporting

Validate closure invariance, scale invariance where appropriate, log-ratio calculations, zero handling, basis transformations, and simulated compositions with known contrasts. Report the geometry, transformation, basis, zero policy, components, denominator, and sensitivity to preprocessing.

## 9. Production boundary

Compositional methods must be explicitly selected or identified with strong metadata evidence. A vector of percentages is not automatically a valid composition: the common denominator, component universe, and interpretation must be established. Do not apply ordinary Euclidean methods without stating why that geometry is appropriate.
