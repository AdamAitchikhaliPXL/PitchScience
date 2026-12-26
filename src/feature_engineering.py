import pandas as pd
import numpy as np

df = pd.read_csv("data/processed/matches_cleaned.csv")

df["home_goal_difference"] = df["home_goals"] - df["away_goals"]

df["home_shot_accuracy"] = (
    df["home_shots_on_target"] / df["home_shots"]
) * 100

df["away_goal_difference"] = df["away_goals"] - df["home_goals"]

df["away_shot_accuracy"] = (
    df["away_shots_on_target"] / df["away_shots"]
) * 100


df["total_goals"] = df["home_goals"] + df["away_goals"]

df["total_shots"] = df["home_shots"] + df["away_shots"]

df["home_conversion_rate"] = (
    df["home_goals"] / df["home_shots_on_target"]
) * 100

df["away_conversion_rate"] = (
    df["away_goals"] / df["away_shots_on_target"]
) * 100

df["home_points"] = np.where(df["home_goals"] > df["away_goals"], 3, np.where(df["home_goals"] == df["away_goals"], 1, 0))
df["away_points"] = np.where(df["away_goals"] > df["home_goals"], 3, np.where(df["away_goals"] == df["home_goals"], 1, 0))


print(df.shape)

df.to_csv(
    "data/processed/matches_features.csv",
    index=False
)