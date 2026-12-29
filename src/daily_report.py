"""Rotate through historical Premier League fixtures once per Brussels day."""
import csv
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def generate(day):
    with open("data/processed/matches_cleaned.csv", encoding="utf-8") as source:
        games = list(csv.DictReader(source))
    game = games[day.toordinal() % len(games)]
    folder = Path("reports")
    folder.mkdir(exist_ok=True)
    # Stable on retries, with one to three topics per day.
    count = 1 + (day.toordinal() * 7 % 11) % 3
    for topic in ("goals", "shots", "corners")[:count]:
        home, away = (int(game[f"{side}_{topic}"]) for side in ("home", "away"))
        average = sum(int(row[f"{side}_{topic}"]) for row in games
                      for side in ("home", "away")) / len(games)
        report = (
            f"# Premier League 2024/25 | {topic.title()}\n\n"
            f"Automated analysis for {day} | Match played on {game['date']}\n\n"
            f"| Team | {topic.title()} |\n| --- | ---: |\n"
            f"| {game['home_team']} (home) | {home} |\n"
            f"| {game['away_team']} (away) | {away} |\n\n"
            f"Match total: **{home + away}**. Season average: {average:.2f} "
            f"per match ({home + away - average:+.2f} difference).\n"
        )
        (folder / f"{topic}.md").write_text(report, encoding="utf-8")


if __name__ == "__main__":
    generate(datetime.now(ZoneInfo("Europe/Brussels")).date())
