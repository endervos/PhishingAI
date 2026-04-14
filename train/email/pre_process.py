import pandas as pd


def preprocess_data(df):
    X = df.drop(columns=['label'])
    y = df['label']
    return X, y


def load_data(csv_path):
    df = pd.read_csv(csv_path)
    return df
