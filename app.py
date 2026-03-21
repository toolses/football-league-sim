import os
from flask import Flask, render_template, jsonify, request
from fotball_logikk import create_demo_season, Season
from translations import TranslationManager
from persistence import save_season, load_season

app = Flask(__name__)

SAVE_PATH = os.environ.get("SEASON_SAVE_PATH", "season.json")

# Load persisted season, or create a new demo season on first run.
season = load_season(SAVE_PATH)
if season is None:
    season = create_demo_season()
    save_season(season, SAVE_PATH)

# Translation manager - default to Norwegian
translation_manager = TranslationManager('no')


@app.route('/')
def index():
    """Serve the main HTML page."""
    return render_template('index.html')


@app.route('/api/language', methods=['GET', 'POST'])
def api_language():
    """Get or set the current language."""
    if request.method == 'POST':
        data = request.json
        language = data.get('language', 'no')
        translation_manager.set_language(language)
        return jsonify({
            'success': True,
            'language': translation_manager.current_language
        })
    
    # GET request
    return jsonify({
        'language': translation_manager.current_language,
        'translations': translation_manager.get_all_translations()
    })


@app.route('/api/translations/<language>')
def api_translations(language: str):
    """Get all translations for a specific language."""
    return jsonify(translation_manager.get_all_translations(language))


@app.route('/api/table')
def api_table():
    """Return the current league table."""
    return jsonify(season.get_table())


@app.route('/api/team')
def api_team():
    """Return all team details and rosters."""
    teams_data = []
    for team in season.teams:
        team_data = {
            'name': team.name,
            'points': team.points,
            'matches_played': team.matches_played,
            'goals_for': team.goals_for,
            'goals_against': team.goals_against,
            'goal_difference': team.goal_difference(),
            'players': [
                {
                    'name': p.name,
                    'player_id': p.player_id,
                    'position': p.position,
                    'age': p.age,
                    'shooting': p.shooting,
                    'tackling': p.tackling,
                    'passing': p.passing,
                    'goalkeeping': getattr(p, 'goalkeeping', 0)
                }
                for p in team.players
            ]
        }
        teams_data.append(team_data)
    return jsonify(teams_data)


@app.route('/api/results')
def api_results():
    """Return all match results."""
    return jsonify(season.get_results())


@app.route('/api/fixtures')
def api_fixtures():
    """Return upcoming fixtures."""
    return jsonify(season.get_fixtures())


@app.route('/api/match_stats/<int:round_num>/<int:match_index>')
def api_match_stats(round_num: int, match_index: int):
    """Return detailed statistics for a specific match."""
    if round_num < 1 or round_num > len(season.rounds):
        return jsonify({'error': translation_manager.get('invalid_round')}), 404
    
    round_obj = season.rounds[round_num - 1]
    if match_index < 0 or match_index >= len(round_obj.matches):
        return jsonify({'error': translation_manager.get('invalid_match')}), 404
    
    match = round_obj.matches[match_index]
    
    # Calculate statistics for both teams
    home_stats = {
        'team': match.home_team.name,
        'score': match.home_score,
        'possession': round(50 + (match.home_team.get_midfielders()[0].passing if match.home_team.get_midfielders() else 50) / 2, 1) if match.home_score > 0 or match.away_score > 0 else 50,
        'shots': match.home_score + max(0, 5 - match.home_score),
        'shots_on_target': match.home_score + max(0, 2 - match.home_score),
        'passes': sum(p.passing for p in match.home_team.players) // len(match.home_team.players) * 8,
        'tackles': sum(p.tackling for p in match.home_team.get_defenders()) // len(match.home_team.get_defenders()) if match.home_team.get_defenders() else 50,
        'fouls': max(0, 8 - match.home_score)
    }
    
    away_stats = {
        'team': match.away_team.name,
        'score': match.away_score,
        'possession': 100 - home_stats['possession'] if match.home_score > 0 or match.away_score > 0 else 50,
        'shots': match.away_score + max(0, 5 - match.away_score),
        'shots_on_target': match.away_score + max(0, 2 - match.away_score),
        'passes': sum(p.passing for p in match.away_team.players) // len(match.away_team.players) * 8,
        'tackles': sum(p.tackling for p in match.away_team.get_defenders()) // len(match.away_team.get_defenders()) if match.away_team.get_defenders() else 50,
        'fouls': max(0, 8 - match.away_score)
    }
    
    return jsonify({
        'round': round_num,
        'home': home_stats,
        'away': away_stats,
        'home_goalscorers': match.home_goalscorers,
        'away_goalscorers': match.away_goalscorers
    })


@app.route('/api/player/<int:player_id>')
def api_player(player_id: int):
    """Return detailed information about a player."""
    player, team = season.get_player_by_id(player_id)
    
    if player is None:
        return jsonify({'error': translation_manager.get('player_not_found')}), 404
    
    return jsonify({
        'player_id': player.player_id,
        'name': player.name,
        'age': player.age,
        'position': player.position,
        'team': team.name,
        'shooting': player.shooting,
        'tackling': player.tackling,
        'passing': player.passing,
        'goalkeeping': getattr(player, 'goalkeeping', 0),
        'stats': {
            'average': (player.shooting + player.tackling + player.passing + getattr(player, 'goalkeeping', 0)) // 4
        }
    })


@app.route('/api/all_players')
def api_all_players():
    """Return all players with their teams."""
    players_data = []
    for team in season.teams:
        for player in team.players:
            players_data.append({
                'player_id': player.player_id,
                'name': player.name,
                'age': player.age,
                'position': player.position,
                'team': team.name,
                'shooting': player.shooting,
                'tackling': player.tackling,
                'passing': player.passing,
                'goalkeeping': getattr(player, 'goalkeeping', 0)
            })
    return jsonify(players_data)


@app.route('/api/play_round', methods=['POST'])
def api_play_round():
    """Simulate the next round of matches."""
    success = season.play_next_round()
    
    if success:
        save_season(season, SAVE_PATH)
        current_round = season.current_round
        round_results = []

        if current_round <= len(season.rounds):
            for match in season.rounds[current_round - 1].matches:
                round_results.append({
                    'home_team': match.home_team.name,
                    'away_team': match.away_team.name,
                    'home_score': match.home_score,
                    'away_score': match.away_score,
                    'home_goalscorers': match.home_goalscorers,
                    'away_goalscorers': match.away_goalscorers
                })

        return jsonify({
            'success': True,
            'current_round': current_round,
            'matches': round_results
        })
    else:
        return jsonify({
            'success': False,
            'message': translation_manager.get('season_over')
        })


@app.route('/api/season_info')
def api_season_info():
    """Return season information."""
    return jsonify({
        'current_round': season.current_round,
        'total_rounds': len(season.rounds),
        'season_over': season.current_round >= len(season.rounds)
    })


@app.route('/api/simulate_match/<int:round_num>/<int:match_idx>', methods=['POST'])
def api_simulate_match(round_num: int, match_idx: int):
    """Simulate a single match in a round."""
    if round_num < 1 or round_num > len(season.rounds):
        return jsonify({'success': False, 'message': translation_manager.get('invalid_round')}), 404
    round_obj = season.rounds[round_num - 1]
    if match_idx < 0 or match_idx >= len(round_obj.matches):
        return jsonify({'success': False, 'message': translation_manager.get('invalid_match')}), 404
    match = round_obj.matches[match_idx]
    # Only simulate if not already played
    if match.home_score == 0 and match.away_score == 0 and match.home_team.matches_played < round_num:
        match.simulate()
        save_season(season, SAVE_PATH)
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'message': 'Match already played'})


@app.route('/api/new_season', methods=['POST'])
def api_new_season():
    """Reset the season by generating a new demo season and persisting it."""
    global season
    season = create_demo_season()
    save_season(season, SAVE_PATH)
    return jsonify({'success': True})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
