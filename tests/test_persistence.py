import json
import os
import pytest

from fotball_logikk import Player, Team, Season
from persistence import save_season, load_season, season_to_dict, dict_to_season


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_season(n: int = 4) -> Season:
    teams = []
    for i in range(n):
        team = Team(name=f"Team {i + 1}")
        for _ in range(2):
            team.players.append(Player(name=f"K{i}", age=25, position="Keeper"))
        for _ in range(4):
            team.players.append(Player(name=f"D{i}", age=25, position="Defender"))
        for _ in range(4):
            team.players.append(Player(name=f"M{i}", age=25, position="Midfielder"))
        for _ in range(2):
            team.players.append(Player(name=f"S{i}", age=25, position="Striker"))
        teams.append(team)
    return Season(teams)


# ---------------------------------------------------------------------------
# season_to_dict / dict_to_season (round-trip, no I/O)
# ---------------------------------------------------------------------------

class TestRoundTrip:
    def test_team_count_preserved(self):
        season = make_season(4)
        loaded = dict_to_season(season_to_dict(season))
        assert len(loaded.teams) == 4

    def test_team_names_preserved(self):
        season = make_season(4)
        original_names = [t.name for t in season.teams]
        loaded = dict_to_season(season_to_dict(season))
        assert [t.name for t in loaded.teams] == original_names

    def test_player_ids_preserved(self):
        season = make_season(4)
        original_ids = {p.player_id for t in season.teams for p in t.players}
        loaded = dict_to_season(season_to_dict(season))
        loaded_ids = {p.player_id for t in loaded.teams for p in t.players}
        assert original_ids == loaded_ids

    def test_player_stats_preserved(self):
        season = make_season(4)
        original = season.teams[0].players[0]
        loaded = dict_to_season(season_to_dict(season))
        restored = loaded.teams[0].players[0]
        assert restored.shooting == original.shooting
        assert restored.tackling == original.tackling
        assert restored.passing == original.passing
        assert restored.goalkeeping == original.goalkeeping

    def test_current_round_preserved(self):
        season = make_season(4)
        season.play_next_round()
        season.play_next_round()
        loaded = dict_to_season(season_to_dict(season))
        assert loaded.current_round == 2

    def test_team_stats_preserved_after_play(self):
        season = make_season(4)
        season.play_next_round()
        loaded = dict_to_season(season_to_dict(season))
        for orig_team, loaded_team in zip(season.teams, loaded.teams):
            assert loaded_team.points == orig_team.points
            assert loaded_team.goals_for == orig_team.goals_for
            assert loaded_team.goals_against == orig_team.goals_against
            assert loaded_team.matches_played == orig_team.matches_played

    def test_match_scores_preserved(self):
        season = make_season(4)
        season.play_next_round()
        loaded = dict_to_season(season_to_dict(season))
        for orig_round, loaded_round in zip(season.rounds, loaded.rounds):
            for orig_match, loaded_match in zip(orig_round.matches, loaded_round.matches):
                assert loaded_match.home_score == orig_match.home_score
                assert loaded_match.away_score == orig_match.away_score

    def test_goalscorers_preserved(self):
        season = make_season(4)
        season.play_next_round()
        loaded = dict_to_season(season_to_dict(season))
        orig_match = season.rounds[0].matches[0]
        loaded_match = loaded.rounds[0].matches[0]
        assert loaded_match.home_goalscorers == orig_match.home_goalscorers
        assert loaded_match.away_goalscorers == orig_match.away_goalscorers

    def test_table_identical_after_full_season(self):
        season = make_season(4)
        for _ in range(3):
            season.play_next_round()
        loaded = dict_to_season(season_to_dict(season))
        orig_table = {row["team_name"]: row["points"] for row in season.get_table()}
        loaded_table = {row["team_name"]: row["points"] for row in loaded.get_table()}
        assert orig_table == loaded_table

    def test_unplayed_matches_stay_zero(self):
        season = make_season(4)
        data = season_to_dict(season)
        assert all(
            m["home_score"] == 0 and m["away_score"] == 0
            for r in data["rounds"]
            for m in r["matches"]
        )


# ---------------------------------------------------------------------------
# save_season / load_season (file I/O)
# ---------------------------------------------------------------------------

class TestFileIO:
    def test_save_creates_file(self, tmp_path):
        season = make_season(4)
        path = str(tmp_path / "season.json")
        assert not os.path.exists(path)
        save_season(season, path)
        assert os.path.exists(path)

    def test_saved_file_is_valid_json(self, tmp_path):
        season = make_season(4)
        path = str(tmp_path / "season.json")
        save_season(season, path)
        with open(path) as f:
            data = json.load(f)
        assert "teams" in data and "rounds" in data

    def test_load_returns_none_for_missing_file(self, tmp_path):
        result = load_season(str(tmp_path / "nonexistent.json"))
        assert result is None

    def test_load_returns_none_for_corrupt_json(self, tmp_path):
        path = str(tmp_path / "bad.json")
        with open(path, "w") as f:
            f.write("{ not valid json }")
        assert load_season(path) is None

    def test_load_returns_season(self, tmp_path):
        season = make_season(4)
        path = str(tmp_path / "season.json")
        save_season(season, path)
        loaded = load_season(path)
        assert loaded is not None
        assert len(loaded.teams) == 4

    def test_save_load_empty_season(self, tmp_path):
        season = make_season(4)
        path = str(tmp_path / "season.json")
        save_season(season, path)
        loaded = load_season(path)
        assert loaded.current_round == 0
        assert loaded.get_results() == []

    def test_save_load_mid_season(self, tmp_path):
        season = make_season(4)
        season.play_next_round()
        path = str(tmp_path / "season.json")
        save_season(season, path)
        loaded = load_season(path)
        assert loaded.current_round == 1
        assert len(loaded.get_results()) == len(season.get_results())

    def test_save_load_complete_season(self, tmp_path):
        season = make_season(4)
        for _ in range(3):
            season.play_next_round()
        path = str(tmp_path / "season.json")
        save_season(season, path)
        loaded = load_season(path)
        assert loaded.current_round == 3
        assert loaded.play_next_round() is False

    def test_multiple_saves_overwrite(self, tmp_path):
        season = make_season(4)
        path = str(tmp_path / "season.json")
        save_season(season, path)
        season.play_next_round()
        save_season(season, path)
        loaded = load_season(path)
        assert loaded.current_round == 1
