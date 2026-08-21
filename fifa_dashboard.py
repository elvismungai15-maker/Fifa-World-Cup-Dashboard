"""
FIFA World Cup Statistics Dashboard
====================================

Reads FIFA World Cup match data (and, optionally, top-scorer data) from
CSV files and prints a summary "dashboard" of key statistics:

    - Total matches played
    - Total goals scored
    - Average goals per match
    - The highest-scoring match
    - The country with the most wins
    - The top goal scorer

Usage
-----
    python fifa_dashboard.py
    python fifa_dashboard.py --matches data/matches.csv --scorers data/goalscorers.csv

Expected CSV formats
---------------------
matches.csv columns:
    year, stage, team1, team2, score1, score2, winner,
    decided_by_penalties, penalty_score1, penalty_score2

    - winner: the winning team's name, or "Draw" if there is no single
      winner recorded
    - decided_by_penalties: "true" if the match was level after normal
      time / extra time and was decided by a penalty shootout, "false"
      otherwise
    - penalty_score1 / penalty_score2: each team's penalty shootout
      score (leave blank if decided_by_penalties is "false")

    Note: score1/score2 are the goals scored in normal + extra time only.
    By FIFA convention, penalty shootout goals do NOT count toward a
    player's or team's official goal tally, so they're kept separate
    and excluded from total_goals().

goalscorers.csv columns:
    player, country, goals
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass


@dataclass
class Match:
    year: int
    stage: str
    team1: str
    team2: str
    score1: int
    score2: int
    winner: str
    decided_by_penalties: bool = False
    penalty_score1: int | None = None
    penalty_score2: int | None = None

    @property
    def total_goals(self) -> int:
        # Penalty shootout goals are excluded on purpose (see module docstring).
        return self.score1 + self.score2

    def __str__(self) -> str:
        result = f"{self.team1} {self.score1}-{self.score2} {self.team2}"
        if self.decided_by_penalties:
            result += f" ({self.winner} won on penalties"
            if self.penalty_score1 is not None and self.penalty_score2 is not None:
                result += f" {self.penalty_score1}-{self.penalty_score2}"
            result += ")"
        return f"{result} ({self.year})"


@dataclass
class Scorer:
    player: str
    country: str
    goals: int


def load_matches(filepath: str) -> list[Match]:
    """Load match data from a CSV file into a list of Match objects."""
    matches = []
    try:
        with open(filepath, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # .get(...) with a default keeps this working even on older
                # CSVs that don't have the penalty-shootout columns yet.
                pens_raw = (row.get("decided_by_penalties") or "").strip().lower()
                p1_raw = (row.get("penalty_score1") or "").strip()
                p2_raw = (row.get("penalty_score2") or "").strip()
                matches.append(
                    Match(
                        year=int(row["year"]),
                        stage=row["stage"].strip(),
                        team1=row["team1"].strip(),
                        team2=row["team2"].strip(),
                        score1=int(row["score1"]),
                        score2=int(row["score2"]),
                        winner=row["winner"].strip(),
                        decided_by_penalties=pens_raw in ("true", "yes", "1"),
                        penalty_score1=int(p1_raw) if p1_raw else None,
                        penalty_score2=int(p2_raw) if p2_raw else None,
                    )
                )
    except FileNotFoundError:
        raise SystemExit(f"Could not find matches file: {filepath}")
    except (KeyError, ValueError) as e:
        raise SystemExit(f"Matches CSV is malformed ({filepath}): {e}")
    return matches


def load_scorers(filepath: str) -> list[Scorer]:
    """Load goal-scorer data from a CSV file into a list of Scorer objects."""
    scorers = []
    try:
        with open(filepath, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                scorers.append(
                    Scorer(
                        player=row["player"].strip(),
                        country=row["country"].strip(),
                        goals=int(row["goals"]),
                    )
                )
    except FileNotFoundError:
        # Scorer data is optional, so just warn and continue without it.
        print(f"(Note: scorer file not found at {filepath}, skipping that stat.)\n")
    except (KeyError, ValueError) as e:
        raise SystemExit(f"Scorers CSV is malformed ({filepath}): {e}")
    return scorers


def total_matches(matches: list[Match]) -> int:
    return len(matches)


def total_goals(matches: list[Match]) -> int:
    return sum(m.total_goals for m in matches)


def average_goals_per_match(matches: list[Match]) -> float:
    if not matches:
        return 0.0
    return total_goals(matches) / total_matches(matches)


def highest_scoring_match(matches: list[Match]) -> Match | None:
    if not matches:
        return None
    return max(matches, key=lambda m: m.total_goals)


def country_with_most_wins(matches: list[Match]) -> tuple[str | None, int]:
    wins = Counter(
        m.winner for m in matches if m.winner and m.winner.lower() != "draw"
    )
    if not wins:
        return None, 0
    return wins.most_common(1)[0]


def top_goal_scorer(scorers: list[Scorer]) -> Scorer | None:
    if not scorers:
        return None
    return max(scorers, key=lambda s: s.goals)


def print_dashboard(matches: list[Match], scorers: list[Scorer]) -> None:
    print("FIFA World Cup Statistics Dashboard")
    print("-" * 38)

    if not matches:
        print("No match data loaded.")
        return

    print(f"Total Matches: {total_matches(matches)}")
    print(f"Total Goals: {total_goals(matches)}")
    print(f"Average Goals per Match: {average_goals_per_match(matches):.2f}")
    print()

    hsm = highest_scoring_match(matches)
    print("Highest Scoring Match:")
    print(f"  {hsm}")
    print()

    country, wins = country_with_most_wins(matches)
    print("Country with Most Wins:")
    print(f"  {country} ({wins} wins)" if country else "  N/A")
    print()

    top = top_goal_scorer(scorers)
    print("Top Goal Scorer:")
    print(f"  {top.player} ({top.country}) - {top.goals} goals" if top else "  N/A")


def main() -> None:
    parser = argparse.ArgumentParser(description="FIFA World Cup Statistics Dashboard")
    parser.add_argument(
        "--matches", default="data/matches.csv", help="Path to matches CSV file"
    )
    parser.add_argument(
        "--scorers", default="data/goalscorers.csv", help="Path to goal scorers CSV file"
    )
    args = parser.parse_args()

    matches = load_matches(args.matches)
    scorers = load_scorers(args.scorers)

    print_dashboard(matches, scorers)


if __name__ == "__main__":
    main()
