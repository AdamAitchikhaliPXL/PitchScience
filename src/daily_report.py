"""Build reproducible season reports from the cleaned Premier League fixtures."""
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


def summarize(rows):
    fixtures = set()
    totals = defaultdict(list)
    for row in sorted(rows, key=lambda match: date.fromisoformat(match["date"])):
        home, away = row["home_team"].strip(), row["away_team"].strip()
        if not home or not away or home == away or (home, away) in fixtures:
            raise ValueError(f"Invalid or duplicate fixture: {home} vs {away}")
        fixtures.add((home, away))
        for team, side, other in [(home, "home", "away"), (away, "away", "home")]:
            goals, shots, target, corners = (
                int(row[f"{side}_{key}"])
                for key in ("goals", "shots", "shots_on_target", "corners")
            )
            if min(goals, shots, target, corners) < 0 or target > shots:
                raise ValueError(f"Invalid statistics for {team} on {row['date']}")
            conceded = int(row[f"{other}_goals"])
            points = 3 if goals > conceded else int(goals == conceded)
            totals[team].append((points, goals, conceded, shots, target, corners))
    if not totals:
        raise ValueError("No matches found")
    return totals


def standings(teams):
    """Sort by points, goal difference and goals scored, then display ties by name."""
    table = []
    for team, games in teams.items():
        points = sum(game[0] for game in games)
        scored = sum(game[1] for game in games)
        conceded = sum(game[2] for game in games)
        table.append((team, len(games), points, scored - conceded, scored, conceded))
    return sorted(table, key=lambda row: (-row[2], -row[3], -row[4], row[0]))


def build_reports(rows):
    teams = summarize(rows)
    reports = {}
    for topic, index in [("goals", 1), ("shots", 3), ("corners", 5)]:
        lines = [f"# Premier League 2024/25 | {topic.title()}", "",
                 f"| Team | Played | Total {topic} | Per game | Last 5 per game |",
                 "| --- | ---: | ---: | ---: | ---: |"]
        for team, games in sorted(teams.items()):
            total = sum(game[index] for game in games)
            recent = games[-5:]
            rate = sum(game[index] for game in recent) / len(recent)
            lines.append(f"| {team} | {len(games)} | {total} | {total / len(games):.2f} | {rate:.2f} |")
        reports[topic] = "\n".join(lines) + "\n"

    lines = ["# Premier League 2024/25 | Team form", "",
             "Form runs from oldest to newest across the last five games available.",
             "Accuracy is shots on target divided by all shots across the season.", "",
             "| Team | Form | Form points | Season clean sheets | Accuracy |",
             "| --- | --- | ---: | ---: | ---: |"]
    for team, games in sorted(teams.items()):
        points = [game[0] for game in games[-5:]]
        form = "".join({3: "W", 1: "D", 0: "L"}[value] for value in points)
        clean = sum(game[2] == 0 for game in games)
        shots = sum(game[3] for game in games)
        target = sum(game[4] for game in games)
        accuracy = f"{target / shots:.1%}" if shots else "N/A"
        lines.append(f"| {team} | {form} | {sum(points)} | {clean} | {accuracy} |")
    reports["form"] = "\n".join(lines) + "\n"
    return reports


if __name__ == "__main__":
    with open("data/processed/matches_cleaned.csv", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    reports = build_reports(rows)
    folder = Path("reports")
    folder.mkdir(exist_ok=True)
    for topic, content in reports.items():
        (folder / f"{topic}.md").write_text(content, encoding="utf-8")
    with (folder / "standings.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["team", "played", "points", "goal_difference", "goals_for", "goals_against"])
        writer.writerows(standings(summarize(rows)))
