# Issue #10 — Research: Multiple Linear Regression

[GitHub](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/10) · Open

## Objective
Study and experimentally verify multiple linear regression following Larry Wasserman, *All of Statistics*, §13.5, Theorem 13.13.

## Statistics Map
Estimation · Uncertainty Quantification · Hypothesis Testing · Prediction

## Experimental Model
`Y = 5 + 2X₁ + 3X₂ + ε`, with `ε ~ N(0,1)`. Initial sample: 100 observations.

## Research Tasks
- [x] Generate synthetic observations.
- [x] Construct the design matrix.
- [x] Compute the Gram matrix.
- [x] Compute and verify its inverse.
- [ ] Compute the least squares estimator.
- [ ] Investigate the mathematical foundations of the matrix formulation.
- [ ] Estimate residual variance.
- [ ] Compute the covariance matrix of the estimators.
- [ ] Construct confidence intervals.
- [ ] Perform hypothesis testing.
- [ ] Construct and experimentally verify prediction intervals.

## Engineering Tasks
- [ ] Generalize the existing Python estimation tools.
- [ ] Investigate numerical stability and matrix decomposition methods.
- [ ] Formalize method applicability conditions for CLIPS.

## Expected Result
A mathematically understood and experimentally verified multiple linear regression method.

## RU
Изучить множественную линейную регрессию по Вассерману и проверить её на синтетике. Собрал матрицу наблюдений, Gram и обратную. Дальше — МНК, основания матричной записи, дисперсия остатков, ковариация, интервалы, тесты и прогноз. Инженерная часть: обобщить Python-инструменты, проверить устойчивость и разложения, сформулировать условия применимости для CLIPS.

## First run

**EN:** Ran the first 100-observation stand. The design matrix is 100×3; the Gram matrix times its inverse is identity up to rounding. Next: compute the OLS coefficients.

**RU:** Прогнал первый стенд на 100 наблюдениях. Матрица 100×3; Gram на обратную даёт единичную с точностью до округления. Дальше — коэффициенты МНК.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/10#issuecomment-7689590544)

## Research update — 2026-12-15

**EN:** Extracted helpers for OLS, residual noise variance and coefficient covariance. The synthetic 100×3 stand now computes all three. Grouped research scripts by topic and replaced numbered names with descriptive ones. Next: standard errors and coefficient intervals.

**RU:** Вынес МНК, оценку дисперсии шума по остаткам и ковариацию коэффициентов. Стенд на 100 наблюдениях с тремя коэффициентами считает всё это. Разложил стенды по темам и заменил номера в именах на смысл. Дальше — стандартные ошибки и интервалы коэффициентов.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/10#issuecomment-7725034858)
