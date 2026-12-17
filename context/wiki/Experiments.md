# Experiments

Experiments connect the mathematical instrument to a reproducible object.
This section indexes experimental protocols and results; reusable algorithms
belong to Architecture, and general conclusions belong to Research.

## Synthetic Ground Truth

See [test data generation](generate-test-data.md) and the [Fisher information experiment](STAT-MLE-001.md).

- Controlled Gaussian samples for MLE, Fisher information, and estimator
  sampling distributions.
- Small manual samples for ECDF, bootstrap, KDE, and regression mechanics.

## Real Server Latency

- Vegeta GET baseline with preserved individual latency observations.
- POST latency over multiple request-body sizes.
- Model checking against Normal, Lognormal, Gamma, and Weibull candidates.
- KDE and regression over real latency data.

The active protocol is documented in
[PLAN-LATENCY-001](PLAN-LATENCY-001.md).

## Regression Stands

- kernel regression;
- local linear regression;
- weighted local linear regression;
- global linear regression as the current baseline.

## Minimum experiment record

Every durable experiment should state:

- question and competing versions;
- data source and acquisition conditions;
- raw-data location;
- transformation and units;
- method and assumptions;
- result and uncertainty;
- disconfirming evidence;
- reproducible code entry point.
