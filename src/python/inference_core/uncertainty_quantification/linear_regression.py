import numpy as np
def estimate_noise_variance(e, freedom):
    return np.sum(np.square(e))/(len(e) - freedom)


def covariance_matrix(gram_inv, noise_variance):
    return noise_variance * gram_inv
