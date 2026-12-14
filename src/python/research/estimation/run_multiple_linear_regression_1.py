import numpy as np

from inference_core.estimation.linear_regression_tools import simple_linear_regression
from inference_core.utils import prep_data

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
n3_matrix_gramm=  n3_matrix.T @ n3_matrix
print(n3_matrix_gramm)

n3_matrix_gramm_inv = np.linalg.inv(n3_matrix_gramm)
print(n3_matrix_gramm_inv)
print(n3_matrix_gramm @ n3_matrix_gramm_inv)
