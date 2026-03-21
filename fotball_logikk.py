import random
from typing import List, Dict, Tuple
from dataclasses import dataclass, field
from datetime import datetime


_player_id_counter = 0

@dataclass
class Player:
    name: str
    age: int
    position: str  # Keeper, Defender, Midfielder, Striker
    shooting: int = 0
    tackling: int = 0
    passing: int = 0
    goalkeeping: int = 0
    player_id: int = 0
    
    def __post_init__(self):
        global _player_id_counter
        if self.player_id == 0:
            _player_id_counter += 1
            self.player_id = _player_id_counter
        # Set ability distributions biased by position
        pos = (self.position or '').lower()
        if pos == 'keeper' or pos == 'keeper':
            # Keepers: high goalkeeping, other stats typically lower
            if self.goalkeeping == 0:
                self.goalkeeping = random.randint(60, 99)
            if self.shooting == 0:
                self.shooting = random.randint(10, 55)
            if self.tackling == 0:
                self.tackling = random.randint(10, 65)
            if self.passing == 0:
                self.passing = random.randint(20, 70)
        elif pos == 'defender':
            # Defenders: high tackling
            if self.tackling == 0:
                self.tackling = random.randint(60, 99)
            if self.passing == 0:
                self.passing = random.randint(30, 75)
            if self.shooting == 0:
                self.shooting = random.randint(20, 65)
            if self.goalkeeping == 0:
                self.goalkeeping = random.randint(0, 25)
        elif pos == 'midfielder':
            # Midfielders: high passing
            if self.passing == 0:
                self.passing = random.randint(60, 99)
            if self.shooting == 0:
                self.shooting = random.randint(35, 85)
            if self.tackling == 0:
                self.tackling = random.randint(30, 75)
            if self.goalkeeping == 0:
                self.goalkeeping = random.randint(0, 25)
        elif pos == 'striker' or pos == 'attacker':
            # Strikers/Attackers: high shooting
            if self.shooting == 0:
                self.shooting = random.randint(60, 99)
            if self.passing == 0:
                self.passing = random.randint(30, 75)
            if self.tackling == 0:
                self.tackling = random.randint(20, 65)
            if self.goalkeeping == 0:
                self.goalkeeping = random.randint(0, 25)
        else:
            # Generic fallback
            if self.shooting == 0:
                self.shooting = random.randint(30, 99)
            if self.tackling == 0:
                self.tackling = random.randint(30, 99)
            if self.passing == 0:
                self.passing = random.randint(30, 99)
            if self.goalkeeping == 0:
                self.goalkeeping = random.randint(0, 25)


@dataclass
class Team:
    name: str
    players: List[Player] = field(default_factory=list)
    points: int = 0
    goals_for: int = 0
    goals_against: int = 0
    matches_played: int = 0
    
    def goal_difference(self) -> int:
        return self.goals_for - self.goals_against
    
    def get_strikers(self) -> List[Player]:
        return [p for p in self.players if p.position == "Striker"]
    
    def get_defenders(self) -> List[Player]:
        return [p for p in self.players if p.position == "Defender"]
    
    def get_midfielders(self) -> List[Player]:
        return [p for p in self.players if p.position == "Midfielder"]
    
    def get_keepers(self) -> List[Player]:
        return [p for p in self.players if p.position == "Keeper"]


@dataclass
class Match:
    home_team: Team
    away_team: Team
    home_score: int = 0
    away_score: int = 0
    home_goalscorers: List[str] = field(default_factory=list)
    away_goalscorers: List[str] = field(default_factory=list)
    round_number: int = 0
    
    def simulate(self):
        """Simulate a match and calculate goals and goalscorers."""
        # Get attacking and defensive stats for both teams
        home_attack = self._calculate_attack_strength(self.home_team)
        away_attack = self._calculate_attack_strength(self.away_team)
        
        home_defense = self._calculate_defense_strength(self.home_team)
        away_defense = self._calculate_defense_strength(self.away_team)
        
        # Calculate home team goals
        self.home_score = self._calculate_goals(home_attack, away_defense)
        
        # Calculate away team goals
        self.away_score = self._calculate_goals(away_attack, home_defense)
        
        # Assign goalscorers
        self.home_goalscorers = self._assign_goalscorers(self.home_team, self.home_score)
        self.away_goalscorers = self._assign_goalscorers(self.away_team, self.away_score)
        
        # Update team stats
        self.home_team.goals_for += self.home_score
        self.home_team.goals_against += self.away_score
        self.home_team.matches_played += 1
        
        self.away_team.goals_for += self.away_score
        self.away_team.goals_against += self.home_score
        self.away_team.matches_played += 1
        
        # Update points
        if self.home_score > self.away_score:
            self.home_team.points += 3
        elif self.away_score > self.home_score:
            self.away_team.points += 3
        else:
            self.home_team.points += 1
            self.away_team.points += 1
    
    def _calculate_attack_strength(self, team: Team) -> float:
        """Calculate average attacking strength based on strikers and midfielders."""
        attackers = team.get_strikers() + team.get_midfielders()
        if not attackers:
            return 50
        avg_shooting = sum(p.shooting for p in attackers) / len(attackers)
        avg_passing = sum(p.passing for p in attackers) / len(attackers)
        return (avg_shooting * 0.7 + avg_passing * 0.3)
    
    def _calculate_defense_strength(self, team: Team) -> float:
        """Calculate average defensive strength based on defenders and keepers."""
        defenders = team.get_defenders() + team.get_keepers()
        if not defenders:
            return 50
        avg_tackling = sum(p.tackling for p in defenders) / len(defenders)
        avg_passing = sum(p.passing for p in defenders) / len(defenders)
        return (avg_tackling * 0.7 + avg_passing * 0.3)
    
    def _calculate_goals(self, attack: float, defense: float) -> int:
        """Calculate number of goals scored."""
        # Scale between 0-5 goals
        goal_ratio = (attack / (attack + defense)) if (attack + defense) > 0 else 0.5
        base_goals = goal_ratio * 5
        
        # Add randomness
        goals = 0
        for _ in range(5):
            if random.random() < (base_goals / 5):
                goals += 1
        
        return min(goals, 6)  # Cap at 6 goals
    
    def _assign_goalscorers(self, team: Team, goals: int) -> List[str]:
        """Assign goalscorers based on player stats."""
        if goals == 0:
            return []
        
        strikers = team.get_strikers()
        if not strikers:
            # Fallback to any player
            strikers = team.players
        
        goalscorers = []
        for _ in range(goals):
            # Weight by shooting ability
            scorer = max(strikers, key=lambda p: p.shooting + random.randint(0, 30))
            goalscorers.append(scorer.name)
        
        return goalscorers


@dataclass
class Round:
    matches: List[Match] = field(default_factory=list)
    round_number: int = 0
    
    def simulate_all(self):
        """Simulate all matches in the round."""
        for match in self.matches:
            match.simulate()


class Season:
    def __init__(self, teams: List[Team]):
        self.teams = teams
        self.rounds: List[Round] = []
        self.current_round = 0
        self._generate_fixture_list()
    
    def _generate_fixture_list(self):
        """Generate a round-robin fixture list."""
        teams = self.teams[:]
        
        # Round-robin algorithm
        for round_num in range(len(teams) - 1):
            round_obj = Round(round_number=round_num + 1)
            
            for i in range(len(teams) // 2):
                home_team = teams[i]
                away_team = teams[-(i + 1)]
                
                # Home match
                match = Match(
                    home_team=home_team,
                    away_team=away_team,
                    round_number=round_num + 1
                )
                round_obj.matches.append(match)
            
            self.rounds.append(round_obj)
            
            # Rotate teams for next round
            teams = [teams[0]] + teams[-1:] + teams[1:-1]
    
    def play_next_round(self) -> bool:
        """Play the next round. Returns True if successful, False if season is over."""
        if self.current_round < len(self.rounds):
            self.rounds[self.current_round].simulate_all()
            self.current_round += 1
            return True
        return False
    
    def get_table(self) -> List[Dict]:
        """Get the current league table."""
        sorted_teams = sorted(
            self.teams,
            key=lambda t: (t.points, t.goal_difference()),
            reverse=True
        )
        
        table = []
        for idx, team in enumerate(sorted_teams, 1):
            table.append({
                'position': idx,
                'team_name': team.name,
                'matches_played': team.matches_played,
                'points': team.points,
                'goals_for': team.goals_for,
                'goals_against': team.goals_against,
                'goal_difference': team.goal_difference()
            })
        
        return table
    
    def get_results(self) -> List[Dict]:
        """Get all match results (including individually simulated matches)."""
        results = []
        for round_obj in self.rounds:
            for match in round_obj.matches:
                # Include match if it has been played (scores > 0 or both 0 but match_played count indicates a match)
                if match.home_score > 0 or match.away_score > 0 or (match.home_team.matches_played > 0 and match.away_team.matches_played > 0):
                    results.append({
                        'round': match.round_number,
                        'home_team': match.home_team.name,
                        'away_team': match.away_team.name,
                        'home_score': match.home_score,
                        'away_score': match.away_score,
                        'home_goalscorers': match.home_goalscorers,
                        'away_goalscorers': match.away_goalscorers
                    })
        return results
    
    def get_fixtures(self) -> List[Dict]:
        """Get upcoming fixtures (not yet played)."""
        fixtures = []
        for round_obj in self.rounds:
            for match in round_obj.matches:
                is_played = match.home_score > 0 or match.away_score > 0 or (match.home_score == 0 and match.away_score == 0 and match.home_team.matches_played > 0)
                fixtures.append({
                    'round': match.round_number,
                    'home_team': match.home_team.name,
                    'away_team': match.away_team.name,
                    'home_score': match.home_score,
                    'away_score': match.away_score,
                    'status': 'played' if is_played else 'upcoming'
                })
        return fixtures
    
    def get_player_by_id(self, player_id: int) -> Tuple:
        """Get player by ID. Returns tuple of (player, team) or (None, None)."""
        for team in self.teams:
            for player in team.players:
                if player.player_id == player_id:
                    return (player, team)
        return (None, None)


def create_demo_season() -> Season:
    """Create a demo season with 10 random fictional Norwegian teams and players."""
    # Generate random team names from Norwegian words and football terminology
    team_prefixes = [
        "Pixel", "Neon", "8-Bit", "Retro", "Glitch", "Arcade", "Vector", 
        "Binary", "Loop", "Cathode", "Sonic", "Digital", "Cyber", "Nova",
        "Storm", "Thunder", "Eagle", "Lion", "Dragon", "Titan"
    ]
    
    team_suffixes = [
        "FK", "IF", "IL", "United", "Vikings", "Rockets", "City", "Assassins",
        "Vipers", "Blasters", "Legends", "Rays", "Elite", "Pro", "Squad",
        "Crew", "Brigade", "Alliance", "Force", "Guard"
    ]
    
    # Generate 10 unique random team names
    team_names = []
    used_combinations = set()
    while len(team_names) < 10:
        prefix = random.choice(team_prefixes)
        suffix = random.choice(team_suffixes)
        combination = f"{prefix} {suffix}"
        if combination not in used_combinations:
            team_names.append(combination)
            used_combinations.add(combination)
    
    player_first_names = [
        "Per", "Ole", "Jørn", "Trond", "Stein", "Erik", "Knut", "Bjørn",
        "Rune", "Stig", "Harald", "Geir", "Espen", "Håvard", "Anders", "Frode"
    ]
    
    player_last_names = [
        "Hansen", "Pedersen", "Andersen", "Johansen", "Larsen", "Olsen", "Berg",
        "Strand", "Moen", "Holm", "Eriksen", "Bakke", "Svendsen", "Lund", "Hauge"
    ]
    
    teams = []
    
    for team_name in team_names:
        team = Team(name=team_name)
        
        # Add 2 keepers (ensure every team has two goalkeepers)
        for _ in range(2):
            team.players.append(Player(
                name=f"{random.choice(player_first_names)} {random.choice(player_last_names)}",
                age=random.randint(22, 35),
                position="Keeper"
            ))
        
        # Add 4 defenders
        for _ in range(4):
            team.players.append(Player(
                name=f"{random.choice(player_first_names)} {random.choice(player_last_names)}",
                age=random.randint(20, 32),
                position="Defender"
            ))
        
        # Add 4 midfielders
        for _ in range(4):
            team.players.append(Player(
                name=f"{random.choice(player_first_names)} {random.choice(player_last_names)}",
                age=random.randint(21, 33),
                position="Midfielder"
            ))
        
        # Add 2 strikers
        for _ in range(2):
            team.players.append(Player(
                name=f"{random.choice(player_first_names)} {random.choice(player_last_names)}",
                age=random.randint(19, 30),
                position="Striker"
            ))
        
        teams.append(team)
    
    return Season(teams)
