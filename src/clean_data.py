import pandas as pd

# Dataset inlezen
df = pd.read_csv("data/raw/premier_league_2024_2025.csv")

# Relevante kolommen selecteren
df = df[[
    "Date",
    "HomeTeam",
    "AwayTeam",
    "FTHG",
    "FTAG",
    "FTR",
    "HS",
    "AS",
    "HST",
    "AST",
    "HC",
    "AC"
]]

# Kolommen hernoemen
df = df.rename(columns={
    "Date": "date",
    "HomeTeam": "home_team",
    "AwayTeam": "away_team",
    "FTHG": "home_goals",
    "FTAG": "away_goals",
    "FTR": "result",
    "HS": "home_shots",
    "AS": "away_shots",
    "HST": "home_shots_on_target",
    "AST": "away_shots_on_target",
    "HC": "home_corners",
    "AC": "away_corners"
})

# Datum converteren
df["date"] = pd.to_datetime(
    df["date"],
    dayfirst=True
)

# Ontbrekende waarden controleren
print("Missing values:")
print(df.isnull().sum())

# Dubbele rijen controleren
print("\nDuplicates:")
print(df.duplicated().sum())

# Aantal rijen en kolommen controleren
print("\nDataset shape:")
print(df.shape)

# Datatypes controleren
print("\nData types:")
print(df.dtypes)

# Eerste vijf wedstrijden tonen
print("\nDataset preview:")
print(df.head())
df.to_csv("data/processed/matches_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")