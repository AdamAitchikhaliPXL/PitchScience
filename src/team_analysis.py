import pandas as pd
import numpy as np

df = pd.read_csv("data/processed/matches_features.csv")

home_goals = df.groupby("home_team")["home_goals"].agg(["sum", "mean", "max", "std"])

home_points = df.groupby("home_team")["home_points"].sum().sort_values(ascending=False)
