from inference_core.estimation.linear_regression_tools import simple_linear_regression
from inference_core.uncertainty_quantification.linear_regression import estimate_noise_variance
import numpy as np
from math import sqrt
from inference_core.uncertainty_quantification.wald_test_conf_interval import wald_statistic
rng = np.random.default_rng()
x = rng.integers(low=0, high=1000, size=100)   # 10 целых в [0, 100)

n_repititions = 10000
y_i = np.zeros(n_repititions)
a_hat =np.zeros(n_repititions)
b_hat = np.zeros(n_repititions)
for i in range(n_repititions):
    rng_normal = np.random.default_rng()
    v = rng_normal.standard_normal(size=100)   # N(0, 1), 10 элементов
    y = 2*x + 5 + v
    A,B = simple_linear_regression(x, y)
    a_hat[i]= A
    b_hat[i] =B
    #print(f"A = {A},B={B}")

bias_a = np.mean(a_hat) - 2
bias_b = np.mean(b_hat ) - 5

var_a = np.var(a_hat,ddof=1)
var_b = np.var(b_hat,ddof=1)


print(f"bias A = {bias_a}, bias B={bias_b}")
print(f"var A={var_a}, var B = {var_b}")

cov= np.cov(a_hat,b_hat)

print(f"ковариация = {cov}")

x_mean = np.mean(x)
x_diffs = 1.0 / np.sum(np.square(x - x_mean))

print(f"Theoretical variance is  {x_diffs} ")




rng = np.random.default_rng()
x = rng.integers(low=0, high=1000, size=100)   # 10 целых в [0, 100)
v = rng_normal.standard_normal(size=100)   # N(0, 1), 10 элементов
y = 2*x + 5 + v
A,B = simple_linear_regression(x, y)

e = y - (A*x + B)
#sigma_square = np.sum(np.square(e)) / (len(y) -2)
noise_variance_hat = estimate_noise_variance(e, 2)
print(f"The  estimatied error variance {noise_variance_hat}")

x_mean = np.mean(x)
s_square = np.sum(np.square(x - x_mean)) / len(x )
A_e = sqrt(noise_variance_hat / (s_square * len(x)))
B_e = A_e * sqrt(np.sum(np.square(x)) / len(x))
print(f"The estimated standard error for A is  {A_e} for B is {B_e}")


A_conf_interval = 1.96 * A_e
B_conf_interval = 1.96 * B_e

print(f"A interval = [{ A - A_conf_interval}:{A + A_conf_interval}], B interval = [{B - B_conf_interval}:{B + B_conf_interval}]")


print(f" Wald Statistics {wald_statistic(A, A_e, theta_0=2)}")

# variance of Y started
def var_y(x_fixed):
    x_fixed **2
