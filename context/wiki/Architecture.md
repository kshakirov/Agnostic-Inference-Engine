# Architecture

## Purpose

Agnostic-Inference-Engine separates statistical inference from the system that
produced the data. A server, database, or algorithm is a data source; the core
operates on explicit numeric contracts.

```text
raw observations
      |
      v
experiment-specific adapter
      |
      v
pure statistical core
      |
      v
estimates + uncertainty + diagnostics
```

## Inference Core

`src/python/inference_core` is the current Ground Truth implementation. The
core is moving toward pure stateless functions with explicit array-like inputs
and returned values.

Current areas:

- empirical CDF and plug-in functionals;
- empirical and parametric bootstrap;
- maximum-likelihood experiments;
- KS distance and model checking;
- Wald tests and confidence intervals;
- KDE, kernel regression, and linear regression.

The Python implementation is a prototype and executable specification, not the
final production architecture.

## Experimental Stands

Files named `run_*.py` are research stands. They may contain intermediate
values, prints, and deliberately direct implementations. A successful stand is
not automatically part of the public core.

A method enters the core only after its input, output, assumptions, units, and
verification procedure are understood.

## Data and Reproducibility

Raw observations are preserved when model checking may need information that
moments would destroy. Latency experiments keep individual observations and
their acquisition context. Compression into sufficient or streaming
statistics is allowed only when the current model contract justifies it.

## Intended Evolution

```text
Python Ground Truth
        |
        v
pure Rust/C++ core
        |
        +-- command-line and service adapters
        `-- thin PostgreSQL extension
```

The production core must remain independent of NumPy, pandas, PostgreSQL, and
any particular benchmark tool.

For the live Russian engineering notes, see [Русская лаборатория](Home-RU.md).
