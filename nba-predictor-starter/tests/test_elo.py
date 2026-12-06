from src.elo import EloModel


def test_home_advantage_gives_home_team_edge_when_equal():
    model = EloModel()
    assert model.home_win_probability("BOS", "NYK") > 0.5


def test_winner_rating_increases():
    model = EloModel(home_advantage=0)
    before = model.rating("BOS")
    model.update("BOS", "NYK", home_won=True)
    assert model.rating("BOS") > before
