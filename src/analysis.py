import numpy as np
from statsmodels.stats.proportion import proportions_ztest

def run_ab_test(success_A, n_A, success_B, n_B):
    count = np.array([success_A, success_B])
    nobs = np.array([n_A, n_B])
    stat, pval = proportions_ztest(count, nobs)
    return stat, pval
