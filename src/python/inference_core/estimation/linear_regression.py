def gram_matrix(x):
    return x.T @ x

def least_squares(x,y, gram_inv):
    return gram_inv @ (x.T @ y)
