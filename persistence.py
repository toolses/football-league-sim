import json
import os
from typing import Optional

import fotball_logikk
from fotball_logikk import Player, Team, Season


def season_to_dict(season: Season) -> dict:
    return {
        "current_round": season.current_round,
        "teams": [
            {
                "name": team.name,
                "points": team.points,
                "goals_for": team.goals_for,
                "goals_against": team.goals_against,
                "matches_played": team.matches_played,
                "players": [
                    {
                        "player_id": p.player_id,
                        "name": p.name,
                        "age": p.age,
                        "position": p.position,
                        "shooting": p.shooting,
                        "tackling": p.tackling,
                        "passing": p.passing,
                        "goalkeeping": p.goalkeeping,
                    }
                    for p in team.players
                ],
            }
            for team in season.teams
        ],
        "rounds": [
            {
                "round_number": r.round_number,
                "matches": [
                    {
                        "home_team": m.home_team.name,
                        "away_team": m.away_team.name,
                        "home_score": m.home_score,
                        "away_score": m.away_score,
                        "home_goalscorers": m.home_goalscorers,
                        "away_goalscorers": m.away_goalscorers,
                        "round_number": m.round_number,
                    }
                    for m in r.matches
                ],
            }
            for r in season.rounds
        ],
    }


def dict_to_season(data: dict) -> Season:
    teams = []
    for team_data in data["teams"]:
        players = []
        for p in team_data["players"]:
            # Create with explicit player_id (non-zero) so __post_init__
            # won't increment the global counter, then override stats to
            # avoid re-randomisation (0 would trigger the fallback branch).
            player = Player(
                player_id=p["player_id"],
                name=p["name"],
                age=p["age"],
                position=p["position"],
            )
            player.shooting = p["shooting"]
            player.tackling = p["tackling"]
            player.passing = p["passing"]
            player.goalkeeping = p["goalkeeping"]
            players.append(player)

        team = Team(
            name=team_data["name"],
            players=players,
            points=team_data["points"],
            goals_for=team_data["goals_for"],
            goals_against=team_data["goals_against"],
            matches_played=team_data["matches_played"],
        )
        teams.append(team)

    # Season.__init__ regenerates the fixture list deterministically from
    # team order, so the pairing structure matches what was saved.
    season = Season(teams)
    season.current_round = data["current_round"]

    # Restore match scores onto the freshly-generated Match objects.
    for saved_round, round_obj in zip(data["rounds"], season.rounds):
        for saved_match, match in zip(saved_round["matches"], round_obj.matches):
            match.home_score = saved_match["home_score"]
            match.away_score = saved_match["away_score"]
            match.home_goalscorers = saved_match["home_goalscorers"]
            match.away_goalscorers = saved_match["away_goalscorers"]

    # Keep the global ID counter above every loaded ID so new players won't collide.
    all_ids = [p.player_id for team in teams for p in team.players]
    if all_ids:
        fotball_logikk._player_id_counter = max(
            fotball_logikk._player_id_counter, max(all_ids)
        )

    return season


def save_season(season: Season, path: str) -> None:
    data = season_to_dict(season)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_season(path: str) -> Optional[Season]:
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return dict_to_season(data)
    except (json.JSONDecodeError, KeyError, ValueError):
        return None
