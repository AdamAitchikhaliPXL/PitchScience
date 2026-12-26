import pandas as pd

df = pd.read_csv("data/raw/premier_league_2024_2025.csv")

print(df.head(10))
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
print(df.duplicated().sum())