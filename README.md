# FIFA World Cup Statistics Dashboard

A small Python program that reads FIFA World Cup match data from a CSV
file and prints a summary "dashboard" of key statistics — total matches,
total goals, average goals per match, the highest-scoring match, the
country with the most wins, and the top all-time goal scorer.

## Example Output

```
FIFA World Cup Statistics Dashboard
--------------------------------------
Total Matches: 22
Total Goals: 83
Average Goals per Match: 3.77

Highest Scoring Match:
  Germany 7-1 Brazil (2014)

Country with Most Wins:
  Brazil (5 wins)

Top Goal Scorer:
  Kylian Mbappe (France) - 22 goals
```

Matches decided by a penalty shootout print the shootout score too, e.g.:

```
Argentina 3-3 France (Argentina won on penalties 4-2) (2022)
```

## Getting Started

No external dependencies are required — the project only uses the Python
standard library (Python 3.9+).

```bash
git clone https://github.com/<your-username>/fifa-world-cup-dashboard.git
cd fifa-world-cup-dashboard
python3 fifa_dashboard.py
```

To point it at a different CSV file:

```bash
python3 fifa_dashboard.py --matches data/matches.csv --scorers data/goalscorers.csv
```

## Data Format

**`data/matches.csv`**

| column | description                                                        |
|--------|---------------------------------------------------------------------|
| year   | Year the World Cup was held                                        |
| stage  | Tournament stage (e.g. "Final", "Semifinal")                        |
| team1  | First team's name                                                  |
| team2  | Second team's name                                                 |
| score1 | Goals scored by team1 in normal + extra time                       |
| score2 | Goals scored by team2 in normal + extra time                       |
| winner | Winning team's name, or "Draw"                                     |
| decided_by_penalties | "true" if the match went to a penalty shootout, "false" otherwise |
| penalty_score1 | team1's penalty shootout score (blank if not applicable)   |
| penalty_score2 | team2's penalty shootout score (blank if not applicable)   |

Penalty shootout goals are **not** included in `score1`/`score2` or in the
Total Goals / Average Goals stats — that matches official FIFA convention,
where shootout goals don't count toward a team's or player's goal tally.

**`data/goalscorers.csv`**

| column  | description               |
|---------|----------------------------|
| player  | Player's name              |
| country | Player's country           |
| goals   | Career World Cup goal tally|

## Sample Data

The `data/` folder ships with a small, hand-picked sample (every World Cup
final from 1930–2026, plus the 2014 Germany 7–1 Brazil semifinal, and a
list of the all-time top scorers) so the script runs out of the box.
Matches decided by a shootout (1994, 2006, 2022) include the penalty score.

The scorer list reflects the record set at the 2026 World Cup: Kylian
Mbappé became the all-time World Cup top scorer with 22 goals, becoming
the first player to win the Golden Boot twice, with Lionel Messi second
on 21.

To practice with the **full** match-by-match dataset (every tournament,
every game — not just finals), swap in one of these free datasets and
adjust the column names in `fifa_dashboard.py` if needed:

- Kaggle — [FIFA World Cup 1930-2022 All Match Dataset](https://www.kaggle.com/datasets/jahaidulislam/fifa-world-cup-1930-2022-all-match-dataset)
- Kaggle — [FIFA World Cup All Goals 1930-2022 Dataset](https://www.kaggle.com/datasets/jahaidulislam/fifa-world-cup-all-goals-1930-2022-dataset) (per-goal, useful for computing top scorers)
- [Fjelstul World Cup Database](https://datahub.io/football/worldcup) — 27 linked CSV tables covering matches, goals, squads, and more

## Project Structure

```
fifa-world-cup-dashboard/
├── fifa_dashboard.py     # main program
├── data/
│   ├── matches.csv       # sample match data
│   └── goalscorers.csv   # sample top-scorer data
└── README.md
```

## Ideas for Extending This

- Add more stats: most goals conceded, biggest upset, average attendance
- Break stats down by tournament year
- Add unit tests (`pytest`) for each stat function
- Load the full Kaggle dataset and re-run the dashboard on real data
- Turn it into a simple web app with Flask or a CLI with rich formatting
