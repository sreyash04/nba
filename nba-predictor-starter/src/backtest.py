"""Walk chronologically through past NBA games and test Elo predictions."""
from __future__ import annotations
from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, brier_score_loss, log_loss

from src.elo import EloModel

REQUIRED_COLUMNS = {
    "date",
    "home_team",
    "away_team",
    "home_score",
    "away_score",
}


def backtest(csv_path: str | Path) -> tuple[pd.DataFrame, dict[str, float]]:
    games = pd.read_csv(csv_path)
    missing = REQUIRED_COLUMNS - set(games.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    games["date"] = pd.to_datetime(games["date"])
    games = games.sort_values("date").reset_index(drop=True)

    model = EloModel()
    rows = []

    for game in games.itertuples(index=False):
        # 1) Predict BEFORE seeing this game's result.
        p_home = model.home_win_probability(game.home_team, game.away_team)
        predicted_home_win = p_home >= 0.5

        # 2) Now reveal the historical result.
        actual_home_win = game.home_score > game.away_score

        rows.append(
            {
                "date": game.date,
                "home_team": game.home_team,
                "away_team": game.away_team,
                "p_home_win": p_home,
                "predicted_winner": game.home_team if predicted_home_win else game.away_team,
                "actual_winner": game.home_team if actual_home_win else game.away_team,
                "correct": predicted_home_win == actual_home_win,
            }
        )

        # 3) Only AFTER scoring the prediction do we update Elo.
        model.update(game.home_team, game.away_team, actual_home_win)

    predictions = pd.DataFrame(rows)
    y_true = (games["home_score"] > games["away_score"]).astype(int)
    y_prob = predictions["p_home_win"]

    metrics = {
        "games": float(len(games)),
        "accuracy": float(accuracy_score(y_true, y_prob >= 0.5)),
        "brier_score": float(brier_score_loss(y_true, y_prob)),
        "log_loss": float(log_loss(y_true, y_prob, labels=[0, 1])),
    }
    return predictions, metrics


if __name__ == "__main__":
    predictions, metrics = backtest("data/games.csv")
    print("\n=== Elo Backtest ===")
    for name, value in metrics.items():
        if name == "games":
            print(f"{name:12}: {int(value)}")
        else:
            print(f"{name:12}: {value:.4f}")

    print("\nPredictions:")
    print(predictions.to_string(index=False))
