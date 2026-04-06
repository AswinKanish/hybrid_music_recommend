import pandas as pd

def preprocess_data(df):
    # Select required columns
    df = df[[
        'song_name',
        'singer',
        'language',
        'danceability',
        'energy',
        'valence',
        'tempo'
    ]]

    # Drop missing values
    df = df.dropna()

    # Remove duplicates
    df = df.drop_duplicates(subset=['song_name', 'singer'])

    # Reset index
    df = df.reset_index(drop=True)

    return df