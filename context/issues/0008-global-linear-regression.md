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

## Research update — 2026-12-08

**EN:** Ran 10,000 Monte Carlo replications at fixed x. Checked the variance of the OLS slope against theory with known noise variance. In a separate experiment with fresh x, estimated noise variance from residuals (n−2) and standard errors for the slope and intercept.

**RU:** Прогнал 10 000 репликаций при фиксированных x и сверил дисперсию наклона с теорией при известной дисперсии шума. Отдельно на новой выборке оценил дисперсию шума по остаткам (n−2) и стандартные ошибки наклона и свободного члена.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/8#issuecomment-7508202665)

## Research update — 2026-12-09

**EN:** Added approximate 95% intervals for both OLS coefficients and the Wald statistic for the slope against 2. Next: finish var_y and clarify mean-response uncertainty versus prediction uncertainty. Separate tooling follow-up: generate the CLIPS completion dictionary and test Tab in rlwrap.

**RU:** Добавил приближённые 95%-е интервалы для обоих коэффициентов МНК и Вальда для наклона против 2. Дальше: добить var_y и развести неопределённость среднего отклика и нового наблюдения. Отдельно по инструментам: собрать словарь CLIPS и проверить Tab в rlwrap.

[GitHub comment](https://github.com/kshakirov/Agnostic-Inference-Engine/issues/8#issuecomment-7542323361)
