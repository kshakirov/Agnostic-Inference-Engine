# Engineering Decisions

This section records decisions that constrain future implementation. It is not
a changelog and does not turn every temporary experiment into architecture.

## ADR registry

- [ADR-001 — Separation of Estimation and Uncertainty Quantification](ADR-001-Estimation-and-Uncertainty.md) — Accepted, 2026-11-26.

## Candidate decisions (not yet accepted)

1. Python as Ground Truth, not the production runtime.
2. Pure statistical core separated from source adapters.
3. Preservation of raw observations until irreversible compression is
   justified.
4. Separate contracts for empirical bootstrap, parametric Monte Carlo, and
   real repeated experiments.

Each ADR must state:

- context and concrete problem;
- considered alternatives;
- decision;
- consequences and rejected trade-offs;
- evidence or experiment supporting it;
- status: proposed, accepted, superseded, or rejected.

The Russian investigation that produces these decisions remains in the
[рабочей лаборатории](Home-RU.md).
