import unittest

from src.daily_report import build_reports, standings, summarize


def match(day=1, home=1, away=0):
    return dict(date=f"2024-09-{day:02}", home_team="A", away_team=f"B{day}",
                home_goals=home, away_goals=away, home_shots=4, away_shots=0,
                home_shots_on_target=2, away_shots_on_target=0,
                home_corners=3, away_corners=0)


class ReportTests(unittest.TestCase):
    def test_both_perspectives(self):
        report = build_reports([match()])["form"]
        self.assertIn("| A | W | 3 | 1 | 50.0% |", report)
        self.assertIn("| B1 | L | 0 | 0 | N/A |", report)

    def test_recent_window_is_chronological(self):
        games = [match(day) for day in range(1, 6)] + [match(6, 0, 0)]
        result = build_reports(games)
        self.assertEqual(result, build_reports(reversed(games)))
        self.assertIn("| A | WWWWD | 13 | 6 |", result["form"])
        self.assertIn("| A | 6 | 5 | 0.83 | 0.80 |", result["goals"])

    def test_invalid_fixtures(self):
        for rows in ([], [match(), match()], [match(home=-1)],
                     [dict(match(), home_shots_on_target=5)],
                     [dict(match(), away_team="A")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                summarize(rows)

    def test_standings_include_away_points_and_break_ties(self):
        games = [match(1, 0, 1), match(2, 1, 3), match(3, 1, 2), match(4, 0, 0)]
        self.assertEqual(standings(summarize(games)), [
            ("B2", 1, 3, 2, 3, 1),
            ("B3", 1, 3, 1, 2, 1),
            ("B1", 1, 3, 1, 1, 0),
            ("B4", 1, 1, 0, 0, 0),
            ("A", 4, 1, -4, 2, 6),
        ])
