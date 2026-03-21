// Simulate the navigation system
let navigationHistory = ['menu'];

function showScreen(screenName) {
    const currentScreenName = navigationHistory[navigationHistory.length - 1];
    
    if (screenName !== currentScreenName) {
        if (navigationHistory[navigationHistory.length - 1] !== screenName) {
            navigationHistory.push(screenName);
        }
    }
    
    console.log('After showScreen("' + screenName + '"):', navigationHistory);
}

function goBack() {
    if (navigationHistory.length > 1) {
        navigationHistory.pop();
        const previousScreen = navigationHistory[navigationHistory.length - 1];
        console.log('Going back to:', previousScreen, 'History:', navigationHistory);
    } else {
        console.log('Already at menu, staying on menu. History:', navigationHistory);
    }
}

// Test sequence
console.log('Initial history:', navigationHistory);
showScreen('table');
console.log('---');
goBack();
console.log('---');
showScreen('teams');
console.log('---');
goBack();
