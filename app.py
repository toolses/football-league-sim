from flask import Flask, render_template, jsonify, request
from fotball_logikk import create_demo_season, Season

app = Flask(__name__)

# Create demo season on startup
season = create_demo_season()


@app.route('/')
def index():
    """Serve the main HTML page."""
    return render_template('index.html')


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
                    'position': p.position,
                    'age': p.age,
                    'shooting': p.shooting,
                    'tackling': p.tackling,
                    'passing': p.passing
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


@app.route('/api/play_round', methods=['POST'])
def api_play_round():
    """Simulate the next round of matches."""
    success = season.play_next_round()
    
    if success:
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
            'message': 'Season is over'
        })


@app.route('/api/season_info')
def api_season_info():
    """Return season information."""
    return jsonify({
        'current_round': season.current_round,
        'total_rounds': len(season.rounds),
        'season_over': season.current_round >= len(season.rounds)
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
