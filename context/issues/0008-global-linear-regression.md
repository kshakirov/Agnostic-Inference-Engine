# Issue #8 — Global Linear Regression

[GitHub](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/8) · Open

## EN

Statistics Map: regression, then estimator uncertainty. OLS is implemented on a toy example; its connection to MLE and unbiasedness were discussed. Current theory: covariance of the coefficient estimates. Practice: fit one line to mean POST latency by body size from Sclerotix run-001, using raw bytes for the first pass. Check residuals and quantify coefficient uncertainty under explicit assumptions.

## RU

На карте: регрессия, затем неопределённость оценок. МНК собрал на ручном примере; связь с MLE и несмещённость разобрал. Сейчас — ковариационная матрица коэффициентов. Практика: беру те же POST-данные run-001, по одному среднему latency на размер. Первый прогон — в байтах, без log2. Смотрю на остатки и оцениваю неопределённость коэффициентов с явными предположениями. Это исследование, не тикет на реализацию.

## Research Update — 2026-12-01

**EN.** Statistics Map, stage 3; Wasserman, *All of Statistics*, §13.3. With fixed x and fresh simulated noise, I estimated OLS bias, variance, standard deviations, and the covariance matrix. This is Monte Carlo, not bootstrap. Reviewed Bessel's correction, degrees of freedom, and the difference between covariance and correlation. Recorded run: Var(A) = 1.61956e-07, Var(B) = 0.0487157, Cov(A,B) = −8.00927e-05, corr ≈ −0.902. Next: compare the empirical covariance matrix with the OLS theory. In progress.

**RU.** Этап 3 Statistics Map; Вассерман, §13.3. Зафиксировал x, на каждой репликации сгенерил новый шум — это Монте‑Карло, не bootstrap. Посчитал смещение, дисперсии, стандартные отклонения и ковариационную матрицу МНК. Разобрал поправку Бесселя, степени свободы и связь ковариации с корреляцией. В этом прогоне: Var(A) = 1.61956e-07, Var(B) = 0.0487157, Cov(A,B) = −8.00927e-05, corr ≈ −0.902. Следующий ход — сверить матрицу с теорией. В работе.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/8#issuecomment-7303053425)
