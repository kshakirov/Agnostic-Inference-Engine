# Philosophy of Inference

The project keeps five layers separate:

```text
object
!= observations
!= model
!= parameter estimates
!= conclusion
```

A server does not "contain" a Gaussian distribution. It produces observable
responses under a particular request, load, configuration, and system state.
A probability model is a controlled description of those observations, not
the object itself.

The working discipline is:

```text
observe
-> formulate a version
-> state its assumptions
-> seek disconfirming evidence
-> test
-> delimit the conclusion
```

MaxEnt is used as a discipline against inventing unsupported structure.
Ockham's razor removes assumptions that do no explanatory work. Bayesian
probability is treated as extended logic under incomplete information, while
frequentist procedures describe the repeated behavior of estimators and tests.
These are answers to different questions, not competing slogans.

For the live Russian statement of the method, see
[Учёба как игра в различение](PROCESS-001.md).
