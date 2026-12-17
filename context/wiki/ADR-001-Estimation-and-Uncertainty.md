# ADR-001 — Separation of Estimation and Uncertainty Quantification

**Status:** Accepted · **Date:** 2026-11-26 · **Track:** Engineering / Architecture

**Reference:** [Statistics Map](STATISTICS_MAP.md), stages 2 and 3

## 1. Context

Statistical inference has two distinct computational tasks: estimating unknown properties of an observed process and investigating the statistical properties of the estimator. An estimate from a finite sample is subject to uncertainty. A point estimate alone is not enough for a justified decision.

## 2. Decision

Separate estimation and uncertainty quantification into two functional subsystems:

- **Estimation** estimates unknown quantities, distributions, and dependencies from observations. Examples: MLE, least squares, KDE, kernel regression, and machine learning estimators.
- **Uncertainty quantification** investigates properties of estimators and their results, including bias, variance, covariance, standard errors, and confidence intervals. Bootstrap is one mechanism for doing so.

## 3. Computational model

```text
estimate(data) → estimate_result
evaluate(estimator, sampling_context) → uncertainty_result
```

Estimation is a first-order operation. Uncertainty quantification can be a higher-order operation and may invoke the estimator repeatedly. Generic mechanisms should not depend on the estimator's internals where mathematically possible. Estimator-specific analytical methods are also permitted.

## 4. Principles and consequences

Uncertainty quantification is a first-class stage. Estimators are replaceable, including machine learning estimators, and applicable uncertainty mechanisms are reusable. The two subsystems can evolve separately; analytical and experimental approaches can coexist. Every uncertainty assessment states its assumptions and sampling context. Estimator uncertainty and model adequacy are separate questions.

## 5. Implementation status

Accepted as a functional decomposition only. Interfaces, data representation, numerical algorithms, physical layout, and CLIPS integration remain open.

## 6. Rationale

Estimation produces a claim about the object. Uncertainty quantification investigates the limits of that claim, giving comparisons, predictions, and engineering decisions a firmer basis.

---

# ADR-001 — Разделение оценивания и оценки неопределённости

**Статус:** принято · **Дата:** 2026-11-26 · **Направление:** инженерия / архитектура

**Основание:** [Statistics Map](STATISTICS_MAP.md), этапы 2 и 3

## 1. Контекст

В статистическом выводе две разные вычислительные задачи: оценить неизвестные свойства наблюдаемого процесса и исследовать статистические свойства самой процедуры оценивания. Оценка по конечной выборке несёт неопределённость. Одного числа недостаточно для обоснованного решения.

## 2. Решение

Разделить эти задачи на две функциональные подсистемы:

- **Оценивание** получает из наблюдений оценки неизвестных величин, распределений и зависимостей. Примеры: MLE, МНК, KDE, ядерная регрессия и методы машинного обучения.
- **Оценка неопределённости** исследует свойства процедур и их результатов: смещение, дисперсию, ковариацию, стандартные ошибки и доверительные интервалы. Bootstrap — один из инструментов этой подсистемы.

## 3. Вычислительная модель

```text
estimate(data) → estimate_result
evaluate(estimator, sampling_context) → uncertainty_result
```

Оценивание — операция первого порядка. Оценку неопределённости можно выразить операцией высшего порядка: она принимает оцениватель и при необходимости вызывает его многократно. Общие механизмы не должны зависеть от внутреннего устройства оценивателя, когда это математически возможно. Аналитические методы, специфичные для оценивателя, допустимы.

## 4. Принципы и последствия

Оценка неопределённости — самостоятельный этап. Оцениватели, в том числе методы ML, заменяемы, а подходящие механизмы оценки неопределённости можно использовать повторно. Подсистемы могут развиваться независимо; аналитические и экспериментальные подходы сосуществуют. Для каждой оценки неопределённости явно указываются предположения и условия получения выборки. Неопределённость оценки и пригодность модели — разные вопросы.

## 5. Статус реализации

Утверждено только функциональное разделение. Интерфейсы, представление данных, численные алгоритмы, физическая раскладка и интеграция с CLIPS остаются открытыми.

## 6. Смысл

Оценивание даёт утверждение об объекте. Оценка неопределённости показывает границы этого утверждения — и даёт более прочное основание для сравнений, прогнозов и инженерных решений.
