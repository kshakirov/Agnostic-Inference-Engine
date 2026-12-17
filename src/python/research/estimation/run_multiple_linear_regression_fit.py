import numpy as np

from inference_core.estimation.linear_regression_tools import simple_linear_regression
from inference_core.utils import prep_data
from inference_core.uncertainty_quantification.linear_regression import estimate_noise_variance, covariance_matrix

from inference_core.estimation.linear_regression import gram_matrix, least_squares
from inference_core.uncertainty_quantification.wald_test_conf_interval import wald_statistic, confidence_inerval_only

from math import sqrt


size =100
rng_normal = np.random.default_rng()
x_1 = rng_normal.integers(low=0,high=1000,size=100)
x_2 = rng_normal.integers(low=0,high=1000,size=100)

e = rng_normal
#y = np.array([2., 3., 5., 4.])



y = 2*x_1 + 3*x_2 + 5 + rng_normal.standard_normal(size=size)


n3_matrix = np.array((np.full(100,1), x_1,x_2)).T
#print(n3_matrix)
#print(n3_matrix.T)
#n3_matrix_gramm=  n3_matrix.T @ n3_matrix
n3_matrix_gramm=  gram_matrix(n3_matrix)
print(n3_matrix_gramm)

n3_matrix_gramm_inv = np.linalg.inv(n3_matrix_gramm)
print("Gramm")
#print(n3_matrix_gramm_inv)
print(n3_matrix_gramm @ n3_matrix_gramm_inv)


beta_hat = least_squares(n3_matrix, y, n3_matrix_gramm_inv)
print("beta")
print(beta_hat)

residuals = y - (n3_matrix @ beta_hat)
#print(rss)


noise_variance_hat = estimate_noise_variance(residuals, 3)
print(f"noise_variance_hat = {noise_variance_hat}")

covariance_m = covariance_matrix(n3_matrix_gramm_inv, noise_variance_hat)
print(f"covariance_matrix {covariance_m}")


print(f"SE for each just diag from covariance matrix ")
se_i = np.sqrt(np.diag(covariance_m))
print(se_i)

print(f"now confidence interval of coefficients")

conf_intrervals_plus  = beta_hat + 1.96  * se_i
conf_intrervals_minus  = beta_hat - 1.96  * se_i

print(conf_intrervals_plus)
print(conf_intrervals_minus)
print("hipothesis X1 vs 0")
wald_stats = wald_statistic(beta_hat[1], se_i[1])
print(wald_stats)

print("hipothesis X1 vs 2")
wald_stats = wald_statistic(beta_hat[1], se_i[1], theta_0=2)
print(wald_stats)


print("prediction")

x_asterix = np.array([1,200,300])

prediction = x_asterix.T @ beta_hat
print(f"prediction is {prediction}")




prediction_var = x_asterix.T @ covariance_m @ x_asterix
prediction_var_with_noise_var = prediction_var + noise_variance_hat
print(f"prediction var {prediction_var} and plus noise variance hat {prediction_var_with_noise_var}")
se = sqrt(prediction_var_with_noise_var)
conf_interval_l, conf_interval_r = confidence_inerval_only(prediction, se)
print(f"confidence interval is {conf_interval_l}:{conf_interval_r}")


prediction = x_asterix.T @ beta_hat
print(f"checking prediction fits interval {prediction}")
