import pandas as pd
                
# Load the cleaned dataset before exporting it.
try:
    df = pd.read_csv("data/processed/matches_cleaned.csv")
except (FileNotFoundError, pd.errors.EmptyDataError):
    df = pd.DataFrame()

df.to_csv("data/processed/matches_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")