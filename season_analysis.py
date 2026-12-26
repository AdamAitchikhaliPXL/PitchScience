goals = [1, 0, 2, 0, 1, 3, 0, 1, 0, 2]
assists = [0, 1, 0, 2, 0, 1, 0, 1, 0, 1]
minutes = [90, 75, 90, 60, 85, 90, 45, 90, 70, 90]

total_matches = len(goals)
total_goals = sum(goals)
total_assists = sum(assists)
total_minutes = sum(minutes)
avg_goals_per_match = total_goals / total_matches
highest_goals_in_a_match = max(goals)
match_without_goals = goals.count(0)
goals_per_90 = (total_goals / total_minutes) * 90 if total_minutes > 0 else 0
matches_with_goals = total_matches - match_without_goals
scoring_percentage = (matches_with_goals / total_matches) * 100
for match, goal in enumerate(goals, start=1):
    if goal >= 2:
        print(f"Match {match}: {goal} goals")
