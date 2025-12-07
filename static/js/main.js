// TRANSLATION SYSTEM
let translations = {};
let currentLanguage = localStorage.getItem('language') || 'no';

async function initializeLanguage() {
    try {
        const response = await fetch(`/api/translations/${currentLanguage}`);
        translations = await response.json();
        applyTranslations();
    } catch (error) {
        console.error('Error loading translations:', error);
    }
}

function applyTranslations() {
    // Update navigation buttons
    const navMap = {
        'nav-menu': 'menu_title',
        'nav-table': 'table_title',
        'nav-teams': 'teams_title',
        'nav-fixtures': 'fixtures_title',
        'nav-results': 'results_title',
        'nav-players': 'player_title'
    };
    
    Object.entries(navMap).forEach(([elementId, translationKey]) => {
        const el = document.getElementById(elementId);
        if (el && translations[translationKey]) {
            el.textContent = translations[translationKey];
        }
    });
    
    // Update menu buttons
    const menuMap = {
        'menu-title': 'menu_title',
        'menu-view-table': 'menu_view_table',
        'menu-view-teams': 'menu_view_teams',
        'menu-view-fixtures': 'menu_view_fixtures',
        'menu-view-results': 'menu_view_results',
        'menu-view-players': 'menu_view_players',
        'menu-play-round': 'menu_play_round'
    };
    
    Object.entries(menuMap).forEach(([elementId, translationKey]) => {
        const el = document.getElementById(elementId);
        if (el && translations[translationKey]) {
            el.textContent = translations[translationKey];
        }
    });
    
    // Update table headers
    const tableMap = {
        'table-pos': 'table_pos',
        'table-team': 'table_team',
        'table-matches': 'table_matches',
        'table-points': 'table_points',
        'table-gf': 'table_gf',
        'table-ga': 'table_ga',
        'table-gd': 'table_gd'
    };
    
    Object.entries(tableMap).forEach(([elementId, translationKey]) => {
        const el = document.getElementById(elementId);
        if (el && translations[translationKey]) {
            el.textContent = translations[translationKey];
        }
    });
    
    // Update screen titles
    const titleMap = {
        'teams-title': 'teams_title',
        'fixtures-title': 'fixtures_title',
        'results-title': 'results_title',
        'players-title': 'player_title',
        'team-details-title': 'team_details_title'
    };
    
    Object.entries(titleMap).forEach(([elementId, translationKey]) => {
        const el = document.getElementById(elementId);
        if (el && translations[translationKey]) {
            el.textContent = translations[translationKey];
        }
    });
    
    // Update footer
    const footerTitle = document.getElementById('footer-title');
    const footerSubtitle = document.getElementById('footer-subtitle');
    if (footerTitle && translations['footer_title']) {
        footerTitle.textContent = translations['footer_title'];
    }
    if (footerSubtitle && translations['footer_subtitle']) {
        footerSubtitle.textContent = translations['footer_subtitle'];
    }
    // Update header title/subtitle
    const appTitle = document.getElementById('app-title');
    const headerSubtitle = document.getElementById('header-subtitle');
    if (appTitle && translations['app_title']) {
        appTitle.textContent = translations['app_title'];
    }
    if (headerSubtitle && translations['app_subtitle']) {
        headerSubtitle.textContent = translations['app_subtitle'];
    }
}

function t(key) {
    return translations[key] || key;
}

async function setLanguage(language) {
    currentLanguage = language;
    localStorage.setItem('language', language);
    
    // Update language buttons
    document.querySelectorAll('.btn-lang').forEach(btn => {
        btn.classList.remove('active');
    });
    document.getElementById('lang-' + language).classList.add('active');
    
    // Reload translations
    await initializeLanguage();
    
    // Reload current screen data
    const activeScreen = document.querySelector('.screen.active');
    if (activeScreen) {
        const screenName = activeScreen.id.replace('-screen', '');
        if (screenName === 'table') {
            loadTable();
            loadSeasonInfo();
        } else if (screenName === 'teams') {
            loadTeams();
        } else if (screenName === 'fixtures') {
            loadFixtures();
        } else if (screenName === 'results') {
            loadResults();
        } else if (screenName === 'players') {
            loadPlayers();
        }
    }
}

// NAVIGATION HISTORY
let navigationHistory = ['menu']; // Start with menu as the first screen
let isPopState = false; // Flag to prevent double-adding to history on back button

// SCREEN MANAGEMENT
function showScreen(screenName) {
    // Don't add to history if we're going back to the same screen
    const currentScreen = document.querySelector('.screen.active');
    const currentScreenName = currentScreen ? currentScreen.id.replace('-screen', '') : 'menu';
    
    if (screenName !== currentScreenName) {
        // Add to history only if not already the last item (prevent duplicates)
        if (navigationHistory[navigationHistory.length - 1] !== screenName) {
            navigationHistory.push(screenName);
            
            // Push to browser history if not from a popstate event
            if (!isPopState) {
                window.history.pushState({ screen: screenName }, '', `?screen=${screenName}`);
            }
        }
    }
    
    // Hide all screens
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });

    // Show selected screen
    document.getElementById(screenName + '-screen').classList.add('active');

    // Load data when switching to data screens
    if (screenName === 'table') {
        loadTable();
        loadSeasonInfo();
    } else if (screenName === 'teams') {
        loadTeams();
    } else if (screenName === 'fixtures') {
        loadFixtures();
    } else if (screenName === 'results') {
        loadResults();
    } else if (screenName === 'players') {
        loadPlayers();
    }
}

// Handle browser back/forward buttons
window.addEventListener('popstate', (event) => {
    isPopState = true;
    
    if (event.state && event.state.screen) {
        // Going back/forward to a specific screen
        const screenName = event.state.screen;
        
        // Update navigation history to match
        const currentScreen = document.querySelector('.screen.active');
        const currentScreenName = currentScreen ? currentScreen.id.replace('-screen', '') : 'menu';
        
        if (screenName !== currentScreenName) {
            // Find the screen in history and adjust the history array
            const screenIndex = navigationHistory.indexOf(screenName);
            if (screenIndex !== -1) {
                navigationHistory = navigationHistory.slice(0, screenIndex + 1);
            }
            
            // Hide all screens
            document.querySelectorAll('.screen').forEach(screen => {
                screen.classList.remove('active');
            });

            // Show the screen
            document.getElementById(screenName + '-screen').classList.add('active');

            // Load data
            if (screenName === 'table') {
                loadTable();
                loadSeasonInfo();
            } else if (screenName === 'teams') {
                loadTeams();
            } else if (screenName === 'fixtures') {
                loadFixtures();
            } else if (screenName === 'results') {
                loadResults();
            } else if (screenName === 'players') {
                loadPlayers();
            }
        }
    }
    
    isPopState = false;
});

function goBack() {
    console.log('goBack() called. Navigation history:', navigationHistory);
    
    // If we have more than one screen in history, go back to the previous one
    if (navigationHistory.length > 1) {
        navigationHistory.pop();
        const previousScreen = navigationHistory[navigationHistory.length - 1];
        console.log('Navigating back to:', previousScreen);
        
        // Use browser back button to trigger popstate event
        window.history.back();
    } else {
        // Already on menu, show menu screen
        console.log('Already at root of history, showing menu');
        const currentScreen = document.querySelector('.screen.active');
        const currentScreenName = currentScreen ? currentScreen.id.replace('-screen', '') : 'menu';
        
        if (currentScreenName !== 'menu') {
            document.querySelectorAll('.screen').forEach(screen => {
                screen.classList.remove('active');
            });
            document.getElementById('menu-screen').classList.add('active');
        }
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

async function loadFixtures() {
    try {
        const response = await fetch('/api/fixtures');
        const data = await response.json();
        displayFixtures(data);
    } catch (error) {
        console.error('Error loading fixtures:', error);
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

async function loadPlayers() {
    try {
        const response = await fetch('/api/all_players');
        const data = await response.json();
        displayPlayers(data);
    } catch (error) {
        console.error('Error loading players:', error);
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
        // Instead of immediately playing the round, fetch season info + fixtures
        // and show a modal with the matches for the next round so the user can
        // press "Play matches" to initiate the server-side play.
        const seasonResp = await fetch('/api/season_info');
        const season = await seasonResp.json();

            if (season.season_over) {
            alert(t('season_over'));
            return;
        }

        const nextRound = season.current_round + 1;

        const fixturesResp = await fetch('/api/fixtures');
        const fixtures = await fixturesResp.json();

        const roundMatches = fixtures.filter(f => Number(f.round) === Number(nextRound));
        // Only show upcoming matches in the play round modal
        const upcomingMatches = roundMatches.filter(m => m.status === 'upcoming');

        if (!upcomingMatches || upcomingMatches.length === 0) {
            alert(t('no_matches_for_next_round'));
            return;
        }

        openPlayRoundModal(nextRound, upcomingMatches);
    } catch (error) {
        console.error('Error preparing round modal:', error);
    }
}

function openPlayRoundModal(roundNum, matches) {
    const modal = document.getElementById('play-round-modal');
    const content = document.getElementById('play-round-modal-content');
    content.innerHTML = '';

    const header = document.createElement('div');
    header.className = 'play-round-header';
    header.textContent = `${t('table_round')} ${roundNum}`;
    content.appendChild(header);

    const list = document.createElement('div');
    list.className = 'play-round-list';

    matches.forEach((m, idx) => {
        const item = document.createElement('div');
        item.className = 'play-round-item';
        item.dataset.index = idx;

        const teams = document.createElement('div');
        teams.className = 'teams';
        teams.textContent = `${m.home_team} vs ${m.away_team}`;

        const status = document.createElement('div');
        status.className = 'status';
        status.innerHTML = 'READY';

        item.appendChild(teams);
        item.appendChild(status);
        list.appendChild(item);
    });

    content.appendChild(list);

    const playBtn = document.createElement('button');
    playBtn.className = 'btn-play-round';
    playBtn.textContent = t('play_matches');
    playBtn.onclick = () => playMatchesFromModal(playBtn, matches.length);
    content.appendChild(playBtn);

    modal.style.display = 'block';
}

function closePlayRoundModal() {
    document.getElementById('play-round-modal').style.display = 'none';
}

async function playMatchesFromModal(button, matchCount) {
    try {
        button.disabled = true;
        button.textContent = t('playing');

        // show spinner for each match
        const items = Array.from(document.querySelectorAll('.play-round-item'));
        items.forEach(it => {
            const st = it.querySelector('.status');
            st.innerHTML = `<span class="spinner" aria-hidden="true"></span> ${t('playing')}`;
            st.classList.remove('score-reveal');
        });

        // initial wait before reveal
        await new Promise(r => setTimeout(r, 2000));

        // Call server to actually play the round
        const resp = await fetch('/api/play_round', { method: 'POST' });
        const data = await resp.json();

        if (!data.success) {
            alert(t('season_over'));
            button.disabled = false;
            button.textContent = t('play_matches');
            return;
        }

        // Reveal results one by one with small delay
        const reveals = data.matches || [];
        for (let i = 0; i < reveals.length; i++) {
            const match = reveals[i];
            const item = document.querySelector(`.play-round-item[data-index='${i}']`);
            if (item) {
                const status = item.querySelector('.status');
                // small reveal animation: replace spinner with score
                status.innerHTML = `<span class="score-reveal">${match.home_score} - ${match.away_score}</span>`;
                // no goalscorers shown in modal — only reveal the score
            }

            // wait a short time before revealing next
            await new Promise(r => setTimeout(r, 600));
        }

        // update UI after all reveals: refresh lists
        setTimeout(() => {
            loadTable();
            loadResults();
            loadSeasonInfo();
            loadFixtures();
        }, 500);

        // keep modal open — add a button for the user to view results
        try {
            // hide original play button and show 'VIEW RESULTS'
            button.style.display = 'none';
            const viewBtn = document.createElement('button');
            viewBtn.className = 'btn-play-round';
            viewBtn.textContent = t('view_results');
            viewBtn.onclick = () => {
                // close modal and navigate to results screen
                closePlayRoundModal();
                showScreen('results');
            };
            const content = document.getElementById('play-round-modal-content');
            content.appendChild(viewBtn);
        } catch (e) {
            console.error('Error adding view results button:', e);
        }

    } catch (error) {
        console.error('Error playing matches from modal:', error);
        button.disabled = false;
        button.textContent = t('play_matches');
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
    // Render compact team cards without squad. Click a card to open team details.
    teamsData.forEach(team => {
        const card = document.createElement('div');
        card.className = 'team-card';
        card.tabIndex = 0;
        card.setAttribute('role', 'button');
        card.onclick = () => showTeamDetails(team.name);
        card.onkeypress = (e) => { if (e.key === 'Enter') showTeamDetails(team.name); };

        card.innerHTML = `
            <h3>${team.name}</h3>
            <div class="team-stats">
                <div class="stat"><span>${t('stat_pts')}</span> <span>${team.points}</span></div>
                <div class="stat"><span>${t('stat_matches')}</span> <span>${team.matches_played}</span></div>
                <div class="stat"><span>${t('stat_gf')}</span> <span>${team.goals_for}</span></div>
                <div class="stat"><span>${t('stat_ga')}</span> <span>${team.goals_against}</span></div>
                <div class="stat"><span>${t('stat_gd')}</span> <span>${team.goal_difference}</span></div>
            </div>
            <div class="team-card-actions">
                <button class="btn-small" onclick="event.stopPropagation(); showTeamDetails('${team.name.replace(/'/g, "\\'")}')">${t('view_details')}</button>
            </div>
        `;

        grid.appendChild(card);
    });
}

// Show full team details, including the squad
async function showTeamDetails(teamName) {
    try {
        // Ensure we navigate to the details screen (this will push history)
        showScreen('team-details');

        const resp = await fetch('/api/team');
        const teams = await resp.json();
        const team = teams.find(t => t.name === teamName);

        const container = document.getElementById('team-details-container');
        if (!team) {
            container.innerHTML = `<p class=\"no-matches-message\">Team not found</p>`;
            return;
        }

        // Render team header and stats
        const headerHtml = `
            <div class="team-details-header">
                <h3>${team.name}</h3>
                <div class="team-stats">
                    <div class="stat"><span>${t('stat_pts')}</span> <span>${team.points}</span></div>
                    <div class="stat"><span>${t('stat_matches')}</span> <span>${team.matches_played}</span></div>
                    <div class="stat"><span>${t('stat_gf')}</span> <span>${team.goals_for}</span></div>
                    <div class="stat"><span>${t('stat_ga')}</span> <span>${team.goals_against}</span></div>
                    <div class="stat"><span>${t('stat_gd')}</span> <span>${team.goal_difference}</span></div>
                </div>
            </div>
        `;

        // Squad list
        const squadHtml = `
            <h4 class="squad-label">${t('squad_label')}</h4>
            <div class="players-list-compact">
                ${team.players.map(p => `
                    <div class=\"player-row-compact\" data-player-id=\"${p.player_id}\">
                        <div class=\"player-name\">${p.name}</div>
                        <div class=\"player-pos\">${p.position}</div>
                    </div>
                `).join('')}
            </div>
        `;

        container.innerHTML = headerHtml + squadHtml;

        // Attach click listeners to squad rows (they include data-player-id)
        container.querySelectorAll('.player-row-compact').forEach(el => {
            const id = el.getAttribute('data-player-id');
            if (id) {
                el.addEventListener('click', (e) => { e.stopPropagation(); showPlayerModal(Number(id)); });
            }
        });
    } catch (error) {
        console.error('Error loading team details:', error);
    }
}

function displayFixtures(fixturesData) {
    const container = document.getElementById('fixtures-container');
    container.innerHTML = '';

    if (fixturesData.length === 0) {
        container.innerHTML = `<p class="no-matches-message">${t('fixtures_no_fixtures')}</p>`;
        return;
    }

    // Group by round
    const byRound = {};
    fixturesData.forEach(fixture => {
        if (!byRound[fixture.round]) {
            byRound[fixture.round] = [];
        }
        byRound[fixture.round].push(fixture);
    });

    const currentRound = window.seasonInfo ? window.seasonInfo.current_round + 1 : null;
    Object.keys(byRound).sort((a, b) => a - b).forEach(roundNum => {
        const roundDiv = document.createElement('div');
        roundDiv.className = 'fixtures-round';

        // Header for round
        const roundHeader = document.createElement('div');
        roundHeader.className = 'round-header-flex';

        const roundLabel = document.createElement('h3');
        roundLabel.className = 'round-label';
        roundLabel.textContent = `${t('table_round')} ${roundNum}`;
        roundHeader.appendChild(roundLabel);

        // Add Play Round button for next round only
        if (currentRound && Number(roundNum) === Number(currentRound)) {
            const playBtn = document.createElement('button');
            playBtn.className = 'btn-play-round';
            playBtn.textContent = t('play_matches');
            playBtn.onclick = () => playRound();
            roundHeader.appendChild(playBtn);
        }
        roundDiv.appendChild(roundHeader);

        byRound[roundNum].forEach((fixture, idx) => {
            const fixtureDiv = document.createElement('div');
            fixtureDiv.className = 'fixture-item';
            fixtureDiv.setAttribute('data-round', roundNum);
            fixtureDiv.setAttribute('data-match-idx', idx);
            
            // Show score only if match is played with non-zero scores, otherwise show teams with 'vs'
            if (fixture.status === 'played' && (fixture.home_score > 0 || fixture.away_score > 0)) {
                fixtureDiv.classList.add('match-played');
                fixtureDiv.innerHTML = `
                    <div class="fixture-teams">
                        <span class="fixture-home">${fixture.home_team}</span>
                        <span class="fixture-score">${fixture.home_score} - ${fixture.away_score}</span>
                        <span class="fixture-away">${fixture.away_team}</span>
                    </div>
                `;
            } else {
                fixtureDiv.innerHTML = `
                    <div class="fixture-teams">
                        <span class="fixture-home">${fixture.home_team}</span>
                        <span class="fixture-vs">vs</span>
                        <span class="fixture-away">${fixture.away_team}</span>
                    </div>
                `;
            }
            
            // Add simulate icon for upcoming matches only
            if (fixture.status === 'upcoming' && Number(roundNum) === Number(currentRound)) {
                const simBtn = document.createElement('button');
                simBtn.className = 'btn-sim-match';
                simBtn.title = t('simulate_match');
                simBtn.innerHTML = '<span class="sim-icon">⚡</span>';
                simBtn.onclick = () => simulateSingleMatch(roundNum, idx);
                fixtureDiv.appendChild(simBtn);
            }
            roundDiv.appendChild(fixtureDiv);
        });

        container.appendChild(roundDiv);
    });
}

// Helper to keep season info up to date for fixture rendering
async function updateSeasonInfoForFixtures() {
    try {
        const response = await fetch('/api/season_info');
        window.seasonInfo = await response.json();
    } catch (error) {
        window.seasonInfo = null;
    }
}

// Call this before rendering fixtures
async function loadFixtures() {
    await updateSeasonInfoForFixtures();
    try {
        const response = await fetch('/api/fixtures');
        const data = await response.json();
        displayFixtures(data);
    } catch (error) {
        console.error('Error loading fixtures:', error);
    }
}

// Simulate a single match API call with immediate UI feedback
async function simulateSingleMatch(roundNum, matchIdx) {
    try {
        // Find and disable the simulate button for this match
        const simBtn = document.querySelector(
            `.fixture-item[data-round="${roundNum}"][data-match-idx="${matchIdx}"] .btn-sim-match`
        );
        if (simBtn) {
            simBtn.disabled = true;
            simBtn.style.opacity = '0.5';
            simBtn.style.cursor = 'not-allowed';
        }

        // Call API to simulate the match
        const resp = await fetch(`/api/simulate_match/${roundNum}/${matchIdx}`, { method: 'POST' });
        const data = await resp.json();

        if (data.success) {
            // Immediately show loading state and score placeholder
            const fixtureItem = document.querySelector(
                `.fixture-item[data-round="${roundNum}"][data-match-idx="${matchIdx}"]`
            );
            if (fixtureItem) {
                // Add a played state class for styling (e.g., greyed out or icon change)
                fixtureItem.classList.add('match-played');
            }

            // Refresh UI after a short delay for visual feedback
            await new Promise(r => setTimeout(r, 800));
            loadTable();
            loadResults();
            loadSeasonInfo();
            loadFixtures();
        } else {
            alert(data.message || 'Simulation failed');
            // Re-enable button on error
            if (simBtn) {
                simBtn.disabled = false;
                simBtn.style.opacity = '1';
                simBtn.style.cursor = 'pointer';
            }
        }
    } catch (error) {
        console.error('Simulation error:', error);
        alert('Simulation error');
    }
}
function displayResults(resultsData) {
    const container = document.getElementById('results-container');
    container.innerHTML = '';

    // Filter to only show matches that have been played (non-zero scores)
    const playedMatches = resultsData.filter(match => match.home_score > 0 || match.away_score > 0);

    if (playedMatches.length === 0) {
        container.innerHTML = `<p class="no-matches-message">${t('results_no_results')}</p>`;
        return;
    }

    playedMatches.forEach((match, index) => {
        const matchDiv = document.createElement('div');
        matchDiv.className = 'match-result';
        matchDiv.innerHTML = `
            <div class="match-header">${t('table_round')} ${match.round}</div>
            <div class="match-teams">
                <span>${match.home_team}</span>
                <span>vs</span>
                <span>${match.away_team}</span>
            </div>
            <div class="match-score">${match.home_score} - ${match.away_score}</div>
            <div class="match-stats-link">
                <button class="btn-small" onclick="showMatchStatsModal(${match.round}, ${index})">STATS</button>
            </div>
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

function displayPlayers(playersData) {
    const container = document.getElementById('players-container');
    container.innerHTML = '';

    if (playersData.length === 0) {
        container.innerHTML = `<p class="no-matches-message">${t('no_players_found')}</p>`;
        return;
    }

    // Group by team and render a compact list: only name and position
    const byTeam = {};
    playersData.forEach(player => {
        if (!byTeam[player.team]) {
            byTeam[player.team] = [];
        }
        byTeam[player.team].push(player);
    });

    Object.keys(byTeam).sort().forEach(teamName => {
        const teamDiv = document.createElement('div');
        teamDiv.className = 'players-team-section';

        const teamTitle = document.createElement('h3');
        teamTitle.className = 'team-title';
        teamTitle.textContent = teamName;
        teamDiv.appendChild(teamTitle);

        const playersList = document.createElement('div');
        playersList.className = 'players-list-compact';

        byTeam[teamName].forEach(player => {
            const playerRow = document.createElement('div');
            playerRow.className = 'player-row-compact';
            // Attach click handler with stopPropagation to avoid parent handlers
            playerRow.addEventListener('click', (e) => { e.stopPropagation(); showPlayerModal(player.player_id); });
            playerRow.innerHTML = `
                <div class="player-name">${player.name}</div>
                <div class="player-pos">${player.position}</div>
            `;
            playersList.appendChild(playerRow);
        });

        teamDiv.appendChild(playersList);
        container.appendChild(teamDiv);
    });
}

function updateSeasonInfo(seasonInfo) {
    const roundInfo = document.getElementById('round-info');
    const progressFill = document.getElementById('progress-fill');

    roundInfo.textContent = `${t('table_round')}: ${seasonInfo.current_round} / ${seasonInfo.total_rounds}`;

    if (seasonInfo.total_rounds > 0) {
        const percentage = (seasonInfo.current_round / seasonInfo.total_rounds) * 100;
        progressFill.style.width = percentage + '%';
    }

    if (seasonInfo.season_over) {
        roundInfo.innerHTML += '<div class="season-complete">SEASON COMPLETE!</div>';
    }
}

function showRoundResults(roundData) {
    const matchSummary = roundData.matches.map(m => 
        `${m.home_team} ${m.home_score} - ${m.away_score} ${m.away_team}`
    ).join('\n');
    
    alert(`${t('table_round')} ${roundData.current_round} COMPLETE!\n\n${matchSummary}`);
}

// MODAL FUNCTIONS
async function showPlayerModal(playerId) {
    console.log('showPlayerModal called for', playerId);
    try {
        const response = await fetch(`/api/player/${playerId}`);
        const player = await response.json();

        const modalContent = document.getElementById('player-modal-content');
        modalContent.innerHTML = `
            <h2>${player.name}</h2>
            <div class="player-modal-info">
                <div class="info-row">
                    <span>${t('player_age')}:</span>
                    <span>${player.age}</span>
                </div>
                <div class="info-row">
                    <span>${t('player_position')}:</span>
                    <span>${player.position}</span>
                </div>
                <div class="info-row">
                    <span>${t('player_team')}:</span>
                    <span>${player.team}</span>
                </div>
            </div>
            <div class="player-modal-stats">
                <h3>${t('player_stat')}</h3>
                <div class="stat-row">
                    <span>${t('player_shooting')}:</span>
                    <div class="stat-bar">
                        <div class="stat-fill" style="width: ${player.shooting}%"></div>
                    </div>
                    <span>${player.shooting}</span>
                </div>
                <div class="stat-row">
                    <span>${t('player_tackling')}:</span>
                    <div class="stat-bar">
                        <div class="stat-fill" style="width: ${player.tackling}%"></div>
                    </div>
                    <span>${player.tackling}</span>
                </div>
                <div class="stat-row">
                    <span>${t('player_passing')}:</span>
                    <div class="stat-bar">
                        <div class="stat-fill" style="width: ${player.passing}%"></div>
                    </div>
                    <span>${player.passing}</span>
                </div>
                <div class="stat-row">
                    <span>${t('player_goalkeeping') || 'Goalkeeping'}:</span>
                    <div class="stat-bar">
                        <div class="stat-fill" style="width: ${player.goalkeeping}%"></div>
                    </div>
                    <span>${player.goalkeeping}</span>
                </div>
            </div>
        `;

        document.getElementById('player-modal').style.display = 'block';
    } catch (error) {
        console.error('Error loading player:', error);
    }
}

function closePlayerModal() {
    document.getElementById('player-modal').style.display = 'none';
}

async function showMatchStatsModal(roundNum, matchIndex) {
    try {
        const response = await fetch(`/api/match_stats/${roundNum}/${matchIndex}`);
        const stats = await response.json();

        const modalContent = document.getElementById('match-stats-modal-content');
        modalContent.innerHTML = `
            <h2>${t('match_stats_title')}</h2>
            <div class="match-stats-container">
                <div class="team-stats home-stats">
                    <h3>${stats.home.team}</h3>
                    <div class="stat-item">
                        <span>${t('match_stats_score')}:</span>
                        <span class="stat-value">${stats.home.score}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_possession')}:</span>
                        <span class="stat-value">${stats.home.possession}%</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_shots')}:</span>
                        <span class="stat-value">${stats.home.shots}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_shots_on_target')}:</span>
                        <span class="stat-value">${stats.home.shots_on_target}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_passes')}:</span>
                        <span class="stat-value">${stats.home.passes}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_tackles')}:</span>
                        <span class="stat-value">${stats.home.tackles}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_fouls')}:</span>
                        <span class="stat-value">${stats.home.fouls}</span>
                    </div>
                </div>
                <div class="team-stats away-stats">
                    <h3>${stats.away.team}</h3>
                    <div class="stat-item">
                        <span>${t('match_stats_score')}:</span>
                        <span class="stat-value">${stats.away.score}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_possession')}:</span>
                        <span class="stat-value">${stats.away.possession}%</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_shots')}:</span>
                        <span class="stat-value">${stats.away.shots}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_shots_on_target')}:</span>
                        <span class="stat-value">${stats.away.shots_on_target}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_passes')}:</span>
                        <span class="stat-value">${stats.away.passes}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_tackles')}:</span>
                        <span class="stat-value">${stats.away.tackles}</span>
                    </div>
                    <div class="stat-item">
                        <span>${t('match_stats_fouls')}:</span>
                        <span class="stat-value">${stats.away.fouls}</span>
                    </div>
                </div>
            </div>
        `;

        document.getElementById('match-stats-modal').style.display = 'block';
    } catch (error) {
        console.error('Error loading match stats:', error);
    }
}

function closeMatchStatsModal() {
    document.getElementById('match-stats-modal').style.display = 'none';
}

// Modal close on outside click
window.onclick = function(event) {
    const playerModal = document.getElementById('player-modal');
    const statsModal = document.getElementById('match-stats-modal');
    
    if (event.target === playerModal) {
        playerModal.style.display = 'none';
    }
    if (event.target === statsModal) {
        statsModal.style.display = 'none';
    }
}

// Initialize on page load
window.addEventListener('DOMContentLoaded', () => {
    // Set initial history state
    window.history.replaceState({ screen: 'menu' }, '', '?screen=menu');
    
    initializeLanguage().then(() => {
        loadTable();
        loadSeasonInfo();
        
        // Set correct language button state
        document.querySelectorAll('.btn-lang').forEach(btn => {
            btn.classList.remove('active');
        });
        document.getElementById('lang-' + currentLanguage).classList.add('active');
    });
});
