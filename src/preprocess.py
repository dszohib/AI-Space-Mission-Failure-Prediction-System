import pandas as pd


def preprocess_data(df):
    df["launch_date"] = pd.to_datetime(df["launch_date"])

    df["launch_month"] = df["launch_date"].dt.month
    df["launch_day"] = df["launch_date"].dt.day
    df["launch_weekday"] = df["launch_date"].dt.weekday

    df.drop(columns=["launch_date"], inplace=True)

    return df
