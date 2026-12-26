import pandas as pd
import numpy as np

df = pd.read_csv("data/processed/matches_features.csv")

home_points_per_team = df.groupby("home_team")["home_points"].sum().sort_values(ascending=False)

away_points_per_team = df.groupby("away_team")["away_points"].sum().sort_values(ascending=False)

total_points_per_team = home_points_per_team.add(away_points_per_team, fill_value=0).sort_values(ascending=False)

total_goals_per_team = df.groupby("home_team")["home_goals"].sum().add(df.groupby("away_team")["away_goals"].sum(), fill_value=0).sort_values(ascending=False)

total_tegen_goals_per_team = df.groupby("home_team")["away_goals"].sum().add(df.groupby("away_team")["home_goals"].sum(), fill_value=0).sort_values(ascending=False)

doelsaldo_per_team = total_goals_per_team - total_tegen_goals_per_team
league_table = pd.DataFrame({
    "points": total_points_per_team,
    "goals_scored": total_goals_per_team,
    "goals_conceded": total_tegen_goals_per_team,
    "goal_difference": doelsaldo_per_team
})

league_table.index.name = "team"

league_table = league_table.reset_index()

league_table = league_table.sort_values(
    by=["points", "goal_difference", "goals_scored"],
    ascending=False
).reset_index(drop=True)

print("Number of teams:", len(league_table))
print("Total goals scored:", league_table["goals_scored"].sum())
print("Total goals conceded:", league_table["goals_conceded"].sum())
print("Total goal difference:", league_table["goal_difference"].sum())

print("League table:")
print(league_table)


league_table.to_csv(
    "data/processed/league_table.csv",
    index=False
)