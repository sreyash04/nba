import pandas as pd


def add_pregame_ratings(
    stats: pd.DataFrame,
    window: int = 25,
    min_periods: int = 3,
) -> pd.DataFrame:
    stats = stats.sort_values(["team", "date"]).copy()

    stats["pregame_offensive_rating"] = (
        stats.groupby("team")["nba_offensive_rating"]
        .transform(
            lambda ratings: (
                ratings.shift(1)
                .rolling(window=window, min_periods=min_periods)
                .mean()
            )
        )
    )

    stats["pregame_defensive_rating"] = (
        stats.groupby("team")["nba_defensive_rating"]
        .transform(
            lambda ratings: (
                ratings.shift(1)
                .rolling(window=window, min_periods=min_periods)
                .mean()
            )
        )
    )

    return stats


if __name__ == "__main__":
    stats = pd.read_csv(
        "data/team_game_stats.csv",
        parse_dates=["date"],
    )
    featured = add_pregame_ratings(stats)
    home=featured[featured["is_home"]==True].copy()
    away=featured[featured["is_home"]==False].copy()
    print("Home rows",len(home))
    print("Away rows:", len(away))

    boston = featured[featured["team"] == "BOS"]

    print(
        boston[
            [
                "date",
                "opponent",
                "nba_offensive_rating",
                "pregame_offensive_rating",
                "nba_defensive_rating",
                "pregame_defensive_rating",
            ]
        ]
        .head(10)
        .to_string(index=False)
    )
