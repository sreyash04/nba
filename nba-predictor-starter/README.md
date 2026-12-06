# NBA Predictor — Milestone 1

Goal: test whether a simple Elo model can predict historical NBA game winners.

## What this starter does

For each game in chronological order:

1. Read the teams.
2. Predict the home team's win probability using Elo.
3. Compare the prediction with the actual historical winner.
4. Record whether the model was correct.
5. Update both teams' Elo ratings only **after** the prediction is scored.

That ordering prevents using the current game's result to predict itself.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activation is:

```powershell
.venv\Scripts\Activate.ps1
```

## Run the backtest

From the project root:

```bash
python -m src.backtest
```

## Run tests

```bash
pytest
```

## Data format

`data/games.csv` expects:

```text
date,home_team,away_team,home_score,away_score
```

The included CSV is deliberately tiny so you can understand the pipeline first. Replace it with multiple NBA seasons once the code makes sense.

## Next milestones

1. Replace the tiny CSV with 5+ seasons of real game data.
2. Split results by season and evaluate out-of-sample performance.
3. Tune Elo K-factor and home-court advantage using training seasons only.
4. Add team rolling statistics without data leakage.
5. Train logistic regression and compare it with Elo.
6. Add a dashboard.
7. Later: injuries/news + LLM extraction.
