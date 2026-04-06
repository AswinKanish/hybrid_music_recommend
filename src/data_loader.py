import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def inspect_data(df):
    print("\nFirst 5 rows:\n", df.head())
    print("\nColumns:\n", df.columns)
    print("\nInfo:\n")
    print(df.info())