# Issue #9 — Engineering Spike: C++23 Mathematical Computing Foundations

[GitHub](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/9) · Open

**Track:** Engineering
**Component:** Numerical Computing Core
**Type:** Research / Spike

## Objective

Investigate the mathematical computing foundations of the Agnostic Inference Engine using C++23.

## Scope

- Eigen — vector and matrix operations, linear algebra.
- Boost.Math — probability distributions and special functions.
- C++23 STL — numerical algorithms and random number generation.
- Reproduce global linear regression (#8) using the selected mathematical primitives.
- Investigate numerical accuracy, memory allocation and computational efficiency.

## Expected outcome

Establish the mathematical foundation of the numerical computing core and prepare engineering decisions based on practical experiments.

## Out of scope

- CLIPS integration.
- Statistical method selection.
- Final engine architecture.

---

**Направление:** Engineering
**Компонент:** численное ядро
**Тип:** исследовательский спайк

## Цель

Разобраться, на чём строить математические вычисления Agnostic Inference Engine на C++23.

## Что проверяю

- Eigen — операции с векторами и матрицами, линейная алгебра.
- Boost.Math — распределения вероятностей и специальные функции.
- Стандартная библиотека C++23 — численные алгоритмы и генерация случайных чисел.
- Воспроизвожу глобальную линейную регрессию из #8 на выбранных примитивах.
- Проверяю численную точность, выделение памяти и вычислительную эффективность.

## Что должно выйти

Понять, какие примитивы подходят для численного ядра, и подготовить инженерные решения на основе практических экспериментов.

## За рамками

- Интеграция CLIPS.
- Выбор статистических методов.
- Финальная архитектура движка.

## Engineering Update — 2026-12-01

**EN.** Calculated sample variance in Eigen with Bessel's correction: mean(), array(), square(), sum(), divide by n−1. Next: covariance and the covariance matrix. Still pending: comparison with NumPy, allocation and performance measurements, and numerical interfaces. In progress.

**RU.** Посчитал выборочную дисперсию в Eigen: mean(), array(), square(), sum(), деление на n−1. Дальше — ковариация и ковариационная матрица. Сверка с NumPy, аллокации, замеры и интерфейсы ядра ещё впереди. В работе.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/9#issuecomment-7303053857)
