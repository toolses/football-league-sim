"""Translation system for Retro Football League Simulator."""

TRANSLATIONS = {
    'no': {            
        # Main Menu
        'menu_title': 'HOVEDMENY',
        'menu_view_table': 'LIGATABELL',
        'menu_view_teams': 'LAG',
        'menu_view_results': 'RESULTATER',
        'menu_view_fixtures': 'KOMMENDE KAMPER',
        'menu_view_players': 'SPILLERE',
        'menu_play_round': 'SPILL NESTE RUNDE',
        
        # Table Screen
        'table_title': 'LIGATABELL',
        'table_pos': 'PLASS',
        'table_team': 'LAG',
        'table_matches': 'K',
        'table_points': 'POENG',
        'table_gf': 'MS',
        'table_ga': 'MIM',
        'table_gd': 'MF',
        'table_round': 'Runde',
        'table_of': 'av',
        
        # Teams Screen
        'teams_title': 'LAG ROKERINGER',
        'teams_age': 'Alder',
        'teams_shoot': 'Skyt',
        'teams_tackle': 'Takkl',
        'teams_pass': 'Pass',
        'teams_position_keeper': 'Keeper',
        'teams_position_defender': 'Forsvarer',
        'teams_position_midfielder': 'Midtfield',
        'teams_position_striker': 'Spiss',
        
        # Results Screen
        'results_title': 'KAMPRESULTATER',
        'results_round': 'Runde',
        'results_vs': 'mot',
        'results_goals': 'Mål',
        'results_goalscorers': 'Målscorere',
        'results_no_results': 'Ingen kamper spilt ennå',
        
        # Fixtures Screen
        'fixtures_title': 'KOMMENDE KAMPER',
        'fixtures_upcoming': 'Kommende',
        'fixtures_no_fixtures': 'Alle kamper er spilt',
        
        # Match Stats Screen
        'match_stats_title': 'KAMPSTATISTIKK',
        'match_stats_home': 'HJEMME',
        'match_stats_away': 'BORTE',
        'match_stats_score': 'Resultat',
        'match_stats_possession': 'Ballbesittelse',
        'match_stats_shots': 'Skudd',
        'match_stats_shots_on_target': 'Skudd på mål',
        'match_stats_passes': 'Pasninger',
        'match_stats_tackles': 'Takleringer',
        'match_stats_fouls': 'Overtredelser',
        
        # Player Card Screen
        'player_title': 'SPILLERKORT',
        'player_age': 'Alder',
        'player_position': 'Posisjon',
        'player_team': 'Lag',
        'player_shooting': 'Skuddstyrke',
        'player_tackling': 'Takklingsstyrke',
        'player_passing': 'Passingsstyrke',
        'player_stat': 'Statistikk',
        'player_goalkeeping': 'Målvaktsferdighet',
        'play_matches': 'SPILL KAMPER',
        'playing': 'SPILLER...',
        'view_results': 'SE RESULTATER',
        'view_details': 'VIS DETALJER',
        'no_players_found': 'INGEN SPILLERE FUNNET',
        'squad_label': 'TROPP',
        'season_over': 'SESONGEN ER OVER!',
        'team_details_title': 'LAGDETALJER',
        'app_title': 'RETRO FOOTBALL LEAGUE',
        'app_subtitle': '~ FOTBALLSESONG SIMULATOR ~',
        # Stat labels
        'stat_pts': 'POENG:',
        'stat_matches': 'K:',
        'stat_gf': 'MS:',
        'stat_ga': 'MIM:',
        'stat_gd': 'MF:',
        # Fixture status
        'fixtures_status_played': 'Spilt',
        'fixtures_status_upcoming': 'Kommende',
        # Errors and messages
        'player_not_found': 'Spiller ikke funnet',
        'invalid_round': 'Ugyldig runde',
        'invalid_match': 'Ugyldig kamp',
        'no_matches_for_next_round': 'Ingen kamper funnet for neste runde',
        
        # Footer
        'footer_title': '~ RETRO FOTBALLLIG SIMULATOR ~',
        'footer_subtitle': 'Laget med Flask & Kjærlighet',
    },
    'en': {
        # Navigation
        'nav_main_menu': 'MAIN MENU',
        'nav_table': 'TABLE',
        'nav_teams': 'TEAMS',
        'nav_results': 'RESULTS',
        'nav_fixtures': 'FIXTURES',
        'nav_players': 'PLAYERS',
        
        # Main Menu
        'menu_title': 'MAIN MENU',
        'menu_view_table': 'LEAGUE TABLE',
        'menu_view_teams': 'TEAMS',
        'menu_view_results': 'RESULTS',
        'menu_view_fixtures': 'FIXTURES',
        'menu_view_players': 'PLAYERS',
        'menu_play_round': 'PLAY NEXT ROUND',
        
        # Table Screen
        'table_title': 'LEAGUE TABLE',
        'table_pos': 'POS',
        'table_team': 'TEAM',
        'table_matches': 'P',
        'table_points': 'PTS',
        'table_gf': 'GF',
        'table_ga': 'GA',
        'table_gd': 'GD',
        'table_round': 'Round',
        'table_of': 'of',
        
        # Teams Screen
        'teams_title': 'TEAM ROSTERS',
        'teams_age': 'Age',
        'teams_shoot': 'Shoot',
        'teams_tackle': 'Tackle',
        'teams_pass': 'Pass',
        'teams_position_keeper': 'Keeper',
        'teams_position_defender': 'Defender',
        'teams_position_midfielder': 'Midfielder',
        'teams_position_striker': 'Striker',
        
        # Results Screen
        'results_title': 'MATCH RESULTS',
        'results_round': 'Round',
        'results_vs': 'vs',
        'results_goals': 'Goals',
        'results_goalscorers': 'Goalscorers',
        'results_no_results': 'No matches played yet',
        
        # Fixtures Screen
        'fixtures_title': 'FIXTURES',
        'fixtures_upcoming': 'Upcoming',
        'fixtures_no_fixtures': 'All fixtures played',
        
        # Match Stats Screen
        'match_stats_title': 'MATCH STATISTICS',
        'match_stats_home': 'HOME',
        'match_stats_away': 'AWAY',
        'match_stats_score': 'Score',
        'match_stats_possession': 'Possession',
        'match_stats_shots': 'Shots',
        'match_stats_shots_on_target': 'Shots on Target',
        'match_stats_passes': 'Passes',
        'match_stats_tackles': 'Tackles',
        'match_stats_fouls': 'Fouls',
        
        # Player Card Screen
        'player_title': 'PLAYER CARD',
        'player_age': 'Age',
        'player_position': 'Position',
        'player_team': 'Team',
        'player_shooting': 'Shooting',
        'player_tackling': 'Tackling',
        'player_passing': 'Passing',
        'player_stat': 'Stat',
        'player_goalkeeping': 'Goalkeeping',
        'play_matches': 'PLAY MATCHES',
        'simulate_match': 'Simulate this match',
        'playing': 'PLAYING...',
        'view_results': 'VIEW RESULTS',
        'view_details': 'VIEW DETAILS',
        'no_players_found': 'NO PLAYERS FOUND',
        'squad_label': 'SQUAD',
        'season_over': 'SEASON IS OVER!',
        'team_details_title': 'TEAM DETAILS',
        'app_title': 'RETRO FOOTBALL LEAGUE',
        'app_subtitle': '~ FOOTBALL SEASON SIMULATOR ~',
        # Stat labels
        'stat_pts': 'PTS:',
        'stat_matches': 'P:',
        'stat_gf': 'GF:',
        'stat_ga': 'GA:',
        'stat_gd': 'GD:',
        # Fixture status
        'fixtures_status_played': 'Played',
        'fixtures_status_upcoming': 'Upcoming',
        # Errors and messages
        'player_not_found': 'Player not found',
        'invalid_round': 'Invalid round',
        'invalid_match': 'Invalid match',
        'no_matches_for_next_round': 'No matches found for next round',
        
        # Footer
        'footer_title': '~ RETRO FOOTBALL LEAGUE SIMULATOR ~',
        'footer_subtitle': 'Built with Flask & Love',
    }
}

class TranslationManager:
    """Manage translations for the application."""
    
    def __init__(self, language: str = 'no'):
        """Initialize with a language code ('no' or 'en')."""
        self.current_language = language if language in TRANSLATIONS else 'no'
    
    def get(self, key: str, language: str = None) -> str:
        """Get a translation key. Returns the key itself if not found."""
        lang = language if language else self.current_language
        if lang not in TRANSLATIONS:
            lang = 'no'
        return TRANSLATIONS[lang].get(key, key)
    
    def get_all_translations(self, language: str = None) -> dict:
        """Get all translations for a language."""
        lang = language if language else self.current_language
        if lang not in TRANSLATIONS:
            lang = 'no'
        return TRANSLATIONS[lang]
    
    def set_language(self, language: str):
        """Set the current language."""
        if language in TRANSLATIONS:
            self.current_language = language
