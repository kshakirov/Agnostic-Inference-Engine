# Agnostic Inference Engine — Statistics Map

## The object

There is an unknown process $P$.

It generates observations:

```math
P \longrightarrow X_1,\ldots,X_n
```

We observe only a finite sample.

The general goal of statistics is to infer something about the unknown process $P$ from these observations.

---

## 1. Describe observations

What did we actually observe?

- mean
- variance
- standard deviation
- empirical CDF
- histogram
- quantiles

```math
X_1,\ldots,X_n
\longrightarrow
\text{empirical description}
```

---

## 2. Estimate unknown quantities

The unknown object may be a parameter:

```math
\mu,\quad \sigma^2,\quad \theta
```

a distribution or density:

```math
F,\quad f
```

or a dependency:

```math
m(x)=E[Y\mid X=x]
```

General form:

```math
\text{sample}
\longrightarrow
\text{estimator}
\longrightarrow
\text{unknown object}
```

---

## 3. Estimate uncertainty

An estimate obtained from a finite sample is itself uncertain.

Tools include:

- SE
- confidence intervals
- bootstrap
- bias
- variance

Central question:

> How much could our estimate change if the experiment were repeated?

---

## 4. Test hypotheses

Make a claim about the unknown process and ask whether the observations are compatible with it.

```math
H_0 \quad \text{vs} \quad H_1
```

Tools include:

- test statistic
- p-value
- confidence interval
- power

---

## 5. Compare and select models or methods

Several explanations, models, estimators, or hyperparameters may compete.

Tools include:

- likelihood
- goodness-of-fit
- KS distance / KS test
- cross-validation
- model comparison

General form:

```math
\text{candidates}
\longrightarrow
\text{criterion}
\longrightarrow
\text{comparison / selection}
```

---

## 6. Predict new observations

Use observations to predict something not yet observed.

Examples:

- regression
- classification
- predictive distributions

For regression:

```math
m(x)=E[Y\mid X=x]
```

This branch leads toward one of the central research questions of the project:

```math
\text{Statistics}
\longrightarrow
?
\longrightarrow
\text{Machine Learning}
```

What does Machine Learning actually add to statistical inference?

---

# Current experimental tools

## Normal / MLE / Bootstrap / KS

Purpose:

- propose a parametric distribution;
- estimate its parameters;
- compare model and empirical distribution;
- test whether observed discrepancy is reproducible under the model.

Pipeline:

```math
\text{data}
\rightarrow
\text{Normal model}
\rightarrow
\text{MLE}
\rightarrow
\text{KS}
\rightarrow
\text{bootstrap}
```

---

## Wald / CI / p-value / Power

Purpose:

- estimate differences;
- quantify uncertainty;
- test hypotheses;
- measure the ability of an experiment to detect an effect.

Core structure:

```math
\text{estimate} + SE
\rightarrow
\text{Wald / p-value / CI / Power}
```

---

## KDE

Nonparametric density estimation:

```math
\hat f_h(x)
=
\frac{1}{nh}
\sum_{i=1}^{n}
K\left(\frac{x-X_i}{h}\right)
```

Purpose:

> Estimate the unknown density $f$ without assuming a parametric family.

Bandwidth $h$ controls locality and can be selected using leave-one-out cross-validation.

---

## Kernel Regression

Target:

```math
m(x)=E[Y\mid X=x]
```

Estimator:

```math
\hat m_h(x)
=
\frac{
\sum_i K((x-X_i)/h)Y_i
}{
\sum_i K((x-X_i)/h)
}
```

Purpose:

> Estimate how $Y$ depends on $X$ without specifying the functional form in advance.

Bandwidth $h$ controls locality.

Leave-one-out cross-validation can select $h$ using prediction error.

Current status: research stage.

---

# Cross-validation

Cross-validation is a general selection mechanism, not something specific to KDE or regression.

Conceptually:

```text
hide a known observation
        |
        v
build using the remaining observations
        |
        v
reconstruct / predict the hidden observation
        |
        v
measure the error or score
        |
        v
repeat
        |
        v
compare candidates
```

For KDE we maximize leave-one-out log-likelihood:

```math
\max_h
\frac{1}{n}
\sum_i
\log \hat f_{-i,h}(X_i)
```

For kernel regression we minimize leave-one-out prediction error:

```math
\min_h
\frac{1}{n}
\sum_i
\left(Y_i-\hat m_{-i,h}(X_i)\right)^2
```

---

# Bias–Variance

For prediction:

```math
MSE
=
Bias^2
+
Variance
+
\sigma^2
```

For bandwidth-based smoothing:

```text
small h
  -> more local
  -> lower bias
  -> higher variance

large h
  -> less local
  -> higher bias
  -> lower variance
```

Cross-validation gives us a practical way to search for a useful compromise without knowing the true underlying function.

---

# Project rule

Whenever a new statistical method appears, first ask:

> Which problem on this map does it solve?

Then ask:

> What does it add that our existing tools cannot already do?

Do not collect statistical techniques as isolated recipes.

The project studies the structure of statistical inference itself.

---

# Research axis

```text
Object
  -> Experiment
  -> Observation
  -> Empirical Evidence
  -> Hypothesis
  -> Model
  -> Inference
  -> Prediction
  -> Falsification
```

Central research question:

```math
\text{Statistics}
\longrightarrow
?
\longrightarrow
\text{Machine Learning}
```

Models and methods are hypotheses and instruments, not assumed truths.