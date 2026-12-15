from inference_core.estimation.linear_regression_tools import simple_linear_regression
import numpy as np
from math import sqrt
from inference_core.uncertainty_quantification.wald_test_conf_interval import wald_statistic
rng = np.random.default_rng()
x = rng.integers(low=0, high=1000, size=100)   # 10 целых в [0, 100)

n_repititions = 100
rng_normal = np.random.default_rng()
v = rng_normal.standard_normal(size=100)   # N(0, 1), 10 элементов
y = 2*x + 5 + v
A,B = simple_linear_regression(x, y)

    #print(f"A = {A},B={B}")
#print(y)
print(f"A ={A},B ={B}")

print("Generating another 100 observations")
rng_normal = np.random.default_rng()
v = rng_normal.standard_normal(size=100)   # N(0, 1), 10 элементов
y_hat = 2*x + 5 + v
#print(y_hat)

e_i = np.subtract(y_hat, A*x +B)
#print(e_i)
me = np.mean(e_i)
print(f"ME mean of error {me}")

mse = np.mean(np.square(e_i))
print(f"MSE mean  squared error {mse}")


e = y - (A*x + B)
sigma_square = np.sum(np.square(e)) / (len(y) -2)
print(f"The  estimatied error variance {sigma_square}")

x_mean = np.mean(x)
s_square = np.sum(np.square(x - x_mean)) / len(x )
se_A = sqrt(sigma_square / (s_square * len(x)))
se_B = se_A * sqrt(np.sum(np.square(x)) / len(x))
covAB = se_A ** 2  * ( - x_mean)
print(f"The estimated standard error for A is  {se_A} for B is {se_B} cov(A,B) is {covAB}")

prediction_variance = np.square(x) * se_A ** 2 + se_B ** 2 + 2 * x * covAB
prediction_se =np.sqrt(prediction_variance + sigma_square)

print(f"Prediction se is {prediction_se}")


l_i = (A*x + B) - 1.96 * prediction_se
r_i = (A*x +B)  + 1.96 * prediction_se

print(f"Prediction interval is for 1 onlye [{l_i[0]},{r_i[0]}]")

counts =0
for i in range(len(y_hat)):
    if y_hat[i] >= l_i[i] and y_hat[i] <=  r_i[i]:
        counts += 1

print(f"{counts} y fall into interval")
