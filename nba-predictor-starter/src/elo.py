"""Simple NBA Elo model.

The key rule: every prediction must use only information available BEFORE that game.
"""

from dataclasses import dataclass, field


@dataclass
class EloModel:
    initial_rating: float = 1500.0
    k_factor: float = 20.0
    home_advantage: float = 100.0
    ratings: dict[str, float] = field(default_factory=dict)

    def rating(self, team: str) -> float:
        return self.ratings.get(team, self.initial_rating)

    def home_win_probability(self, home_team: str, away_team: str) -> float:
        home_rating = self.rating(home_team) + self.home_advantage
        away_rating = self.rating(away_team)
        return 1.0 / (1.0 + 10.0 ** ((away_rating - home_rating) / 400.0))

    def update(self, home_team: str, away_team: str, home_won: bool) -> None:
        # IMPORTANT: call this only AFTER making the prediction for the game.
        p_home = self.home_win_probability(home_team, away_team)
        actual_home = 1.0 if home_won else 0.0
        change = self.k_factor * (actual_home - p_home)

        self.ratings[home_team] = self.rating(home_team) + change
        self.ratings[away_team] = self.rating(away_team) - change
