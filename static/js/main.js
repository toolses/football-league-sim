// SCREEN MANAGEMENT
function showScreen(screenName) {
    // Hide all screens
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });

    // Show selected screen
    document.getElementById(screenName + '-screen').classList.add('active');

    // Update nav buttons
    document.querySelectorAll('.btn-pixel').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');

    // Load data when switching to data screens
    if (screenName === 'table') {
        loadTable();
        loadSeasonInfo();
    } else if (screenName === 'teams') {
        loadTeams();
    } else if (screenName === 'results') {
        loadResults();
    }
}

// API CALLS
async function loadTable() {
    try {
        const response = await fetch('/api/table');
        const data = await response.json();
        displayTable(data);
    } catch (error) {
        console.error('Error loading table:', error);
    }
}

async function loadTeams() {
    try {
        const response = await fetch('/api/team');
        const data = await response.json();
        displayTeams(data);
    } catch (error) {
        console.error('Error loading teams:', error);
    }
}

async function loadResults() {
    try {
        const response = await fetch('/api/results');
        const data = await response.json();
        displayResults(data);
    } catch (error) {
        console.error('Error loading results:', error);
    }
}

async function loadSeasonInfo() {
    try {
        const response = await fetch('/api/season_info');
        const data = await response.json();
        updateSeasonInfo(data);
    } catch (error) {
        console.error('Error loading season info:', error);
    }
}

async function playRound() {
    try {
        const button = event.target;
        button.textContent = 'PLAYING...';
        button.classList.add('loading');

        const response = await fetch('/api/play_round', { method: 'POST' });
        const data = await response.json();

        button.classList.remove('loading');
        button.textContent = 'PLAY NEXT ROUND';

        if (data.success) {
            // Show results of the round
            showRoundResults(data);
            // Refresh all data
            setTimeout(() => {
                loadTable();
                loadResults();
                loadSeasonInfo();
            }, 1000);
        } else {
            alert('SEASON IS OVER!');
        }
    } catch (error) {
        console.error('Error playing round:', error);
    }
}

// DISPLAY FUNCTIONS
function displayTable(tableData) {
    const tbody = document.getElementById('table-body');
    tbody.innerHTML = '';

    tableData.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${row.position}</td>
            <td>${row.team_name}</td>
            <td>${row.matches_played}</td>
            <td>${row.points}</td>
            <td>${row.goals_for}</td>
            <td>${row.goals_against}</td>
            <td>${row.goal_difference}</td>
        `;
        tbody.appendChild(tr);
    });
}

function displayTeams(teamsData) {
    const grid = document.getElementById('teams-grid');
    grid.innerHTML = '';

    teamsData.forEach(team => {
        const card = document.createElement('div');
        card.className = 'team-card';
        card.innerHTML = `
            <h3>${team.name}</h3>
            <div class="team-stats">
                <div class="stat"><span>PTS:</span> <span>${team.points}</span></div>
                <div class="stat"><span>P:</span> <span>${team.matches_played}</span></div>
                <div class="stat"><span>GF:</span> <span>${team.goals_for}</span></div>
                <div class="stat"><span>GA:</span> <span>${team.goals_against}</span></div>
                <div class="stat"><span>GD:</span> <span>${team.goal_difference}</span></div>
            </div>
            <h4 class="squad-label">SQUAD</h4>
            <div class="players-list">
                ${team.players.map(p => `
                    <div class="player-entry">
                        <span><span class="player-position">[${p.position.substring(0, 1)}]</span>${p.name}</span>
                        <span>${p.age}</span>
                    </div>
                `).join('')}
            </div>
        `;
        grid.appendChild(card);
    });
}

function displayResults(resultsData) {
    const container = document.getElementById('results-container');
    container.innerHTML = '';

    if (resultsData.length === 0) {
        container.innerHTML = '<p class="no-matches-message">NO MATCHES PLAYED YET</p>';
        return;
    }

    resultsData.forEach(match => {
        const matchDiv = document.createElement('div');
        matchDiv.className = 'match-result';
        matchDiv.innerHTML = `
            <div class="match-header">ROUND ${match.round}</div>
            <div class="match-teams">
                <span>${match.home_team}</span>
                <span>vs</span>
                <span>${match.away_team}</span>
            </div>
            <div class="match-score">${match.home_score} - ${match.away_score}</div>
            <div class="goalscorers">
                <div class="goalscorers-label">${match.home_team}:</div>
                ${match.home_goalscorers.length > 0 
                    ? match.home_goalscorers.map(g => `<div>⚽ ${g}</div>`).join('') 
                    : '<div>(NO GOALS)</div>'}
                <br>
                <div class="goalscorers-label">${match.away_team}:</div>
                ${match.away_goalscorers.length > 0 
                    ? match.away_goalscorers.map(g => `<div>⚽ ${g}</div>`).join('') 
                    : '<div>(NO GOALS)</div>'}
            </div>
        `;
        container.appendChild(matchDiv);
    });
}

function updateSeasonInfo(seasonInfo) {
    const roundInfo = document.getElementById('round-info');
    const progressFill = document.getElementById('progress-fill');

    roundInfo.textContent = `ROUND: ${seasonInfo.current_round} / ${seasonInfo.total_rounds}`;

    if (seasonInfo.total_rounds > 0) {
        const percentage = (seasonInfo.current_round / seasonInfo.total_rounds) * 100;
        progressFill.style.width = percentage + '%';
    }

    if (seasonInfo.season_over) {
        roundInfo.innerHTML += '<div class="season-complete">SEASON COMPLETE!</div>';
    }
}

function showRoundResults(roundData) {
    alert(`ROUND ${roundData.current_round} COMPLETE!\n\n${roundData.matches.map(m => 
        `${m.home_team} ${m.home_score} - ${m.away_score} ${m.away_team}`
    ).join('\n')}`);
}

// Load initial data
window.addEventListener('DOMContentLoaded', () => {
    loadTable();
    loadSeasonInfo();
});
