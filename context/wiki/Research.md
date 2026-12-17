# Research

This page is the public index of reproducible research results. It summarizes
stable findings; unfinished derivations and working notes remain in the
[Russian lab](Research-RU.md).

## Parametric Inference

- Maximum-likelihood estimation and sampling distributions of estimators.
- Fisher information as the local resolution of a parametric experiment.
- Wald statistics, standard errors, confidence intervals, and power.

## Model Checking

- Empirical CDF as the data-side reference.
- KS distance as a discrepancy measure.
- Parametric bootstrap as the calibration procedure when parameters are fitted
  from the same sample.
- Real latency result: the Gaussian model failed because its symmetric left
  tail contradicted the observed lower boundary and right skew.

## Nonparametric Estimation

- Empirical CDF and plug-in quantiles.
- Empirical bootstrap.
- Gaussian KDE with leave-one-out bandwidth selection.

## Regression

- Kernel regression over request body size and latency.
- Local linear regression, including weighted local fits.
- Global linear regression as the current baseline and algebraic reference.
- Research tickets: [local linear regression (#7)](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/7), [global linear regression (#8)](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/8).

## Systems and PostgreSQL

- Server latency as the main experimental object.
- PostgreSQL planner statistics as a future model-compression case.
- A thin PostgreSQL extension around a future Rust/C++ inference core.

Public pages will be added here only after the corresponding result is
reproducible and its assumptions are explicit.
