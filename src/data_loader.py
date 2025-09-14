import pandas as pd

def load_data(path="data/ab_test_data_large.csv"):
    return pd.read_csv(path)
