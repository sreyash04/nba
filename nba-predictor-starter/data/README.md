# Historical game data

`games_historical.csv` contains 6,350 completed NBA regular-season and playoff
games from the 2020-21 through 2024-25 seasons. It uses the exact schema expected
by `src.backtest`:

```text
date,home_team,away_team,home_score,away_score
```

Source: Eoin Moore's public [NBA Database (1947-Present)](https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores),
downloaded August 8, 2026. The source dataset derives its NBA game records from
NBA.com.

The extracted file includes only rows where:

- `gameType` is `Regular Season` or `Playoffs`;
- the date is from December 22, 2020 through June 22, 2025; and
- both final scores are greater than zero.

Team IDs were converted to the NBA's standard three-letter abbreviations. The
original `games.csv` remains the small tutorial dataset.

## Team box scores

`team_game_stats.csv` contains 12,904 team-game rows for 6,452 games over the
same five seasons. Every game has exactly two rows: one for each team. It
includes the raw fields needed to estimate possessions (`field_goal_attempts`,
`offensive_rebounds`, `turnovers`, and `free_throw_attempts`) as well as NBA.com's
per-game offensive rating, defensive rating, and pace for comparison.

Source: Chris Munch's public [NBA Box Score Statistics, Team-Level](https://www.kaggle.com/datasets/chrismunch/nba-game-team-statistics),
downloaded August 8, 2026. The dataset is sourced from NBA.com and is licensed
CC0. Rows include regular-season, play-in, and playoff games. No rolling or
pregame features have been calculated yet.

Run the larger backtest from the project root with:

```python
from src.backtest import backtest

predictions, metrics = backtest("data/games_historical.csv")
print(metrics)
```
