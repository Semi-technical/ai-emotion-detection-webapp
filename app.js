/* ========================================================================
   EMOTION CLASSIFIER - FRONTEND APPLICATION LOGIC
   Vanilla JavaScript - No dependencies
   ======================================================================== */

/* ========================================================================
   1. CONFIGURATION & CONSTANTS
   ======================================================================== */

const CONFIG = {
    API_BASE_URL: 'http://localhost:5000/api',
    MAX_TEXT_LENGTH: 512,
    ANIMATION_DURATION: 300,
};

// Emotion emoji mapping
const EMOTION_EMOJIS = {
    joy: '😊',
    sadness: '😢',
    anger: '😠',
    fear: '😨',
    surprise: '😲',
    disgust: '🤢',
    neutral: '😐',
};

/* ========================================================================
   2. STATE MANAGEMENT
   ======================================================================== */

const state = {
    currentSection: 'home',
    lastAnalysisResult: null,
    history: [],
};

/* ========================================================================
   3. DOM ELEMENT SELECTORS
   ======================================================================== */

// Navigation
const navButtons = document.querySelectorAll('.nav-btn');
const sections = document.querySelectorAll('.section');

// Detect Emotion Section
const emotionInput = document.getElementById('emotion-input');
const charCount = document.getElementById('char-count');
const analyzeBtn = document.getElementById('analyze-btn');
const clearBtn = document.getElementById('clear-btn');
const loadingIndicator = document.getElementById('loading-indicator');
const errorMessage = document.getElementById('error-message');
const resultsContainer = document.getElementById('results-container');
const resultText = document.getElementById('result-text');
const emotionsGrid = document.getElementById('emotions-grid');
const confidenceBars = document.getElementById('confidence-bars');

// History Section
const historyContainer = document.getElementById('history-container');
const emptyHistory = document.getElementById('empty-history');
const historyLoading = document.getElementById('history-loading');
const clearHistoryBtn = document.getElementById('clear-history-btn');

/* ========================================================================
   4. EVENT LISTENERS - INITIALIZATION
   ======================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    console.log('[APP] Initializing Emotion Classifier...');

    // Navigation
    navButtons.forEach(btn => {
        btn.addEventListener('click', handleNavigation);
    });

    // Detect Emotion Form
    emotionInput.addEventListener('input', handleCharCountUpdate);
    analyzeBtn.addEventListener('click', handleAnalyze);
    clearBtn.addEventListener('click', handleClearInput);

    // History
    clearHistoryBtn.addEventListener('click', handleClearHistory);

    // Load history on app start
    loadHistory();

    console.log('[APP] Initialization complete');
});

/* ========================================================================
   5. NAVIGATION LOGIC
   ======================================================================== */

/**
 * Handle navigation between sections
 * @param {Event} event - Click event from nav button
 */
function handleNavigation(event) {
    const button = event.currentTarget;
    const sectionName = button.dataset.section;

    // Remove active class from all buttons
    navButtons.forEach(btn => btn.classList.remove('active'));
    sections.forEach(section => section.classList.remove('active'));

    // Add active class to clicked button and corresponding section
    button.classList.add('active');
    const section = document.getElementById(`section-${sectionName}`);
    if (section) {
        section.classList.add('active');
        state.currentSection = sectionName;

        // Load history when navigating to history section
        if (sectionName === 'history') {
            loadHistory();
        }

        console.log(`[NAV] Switched to section: ${sectionName}`);
    }
}

/* ========================================================================
   6. EMOTION ANALYSIS LOGIC
   ======================================================================== */

/**
 * Handle character count update
 */
function handleCharCountUpdate() {
    const length = emotionInput.value.length;
    charCount.textContent = Math.min(length, CONFIG.MAX_TEXT_LENGTH);

    if (length > CONFIG.MAX_TEXT_LENGTH) {
        emotionInput.value = emotionInput.value.substring(0, CONFIG.MAX_TEXT_LENGTH);
        charCount.textContent = CONFIG.MAX_TEXT_LENGTH;
    }
}

/**
 * Handle clear input button
 */
function handleClearInput() {
    emotionInput.value = '';
    charCount.textContent = '0';
    clearError();
    hideResults();
}

/**
 * Handle emotion analysis
 */
async function handleAnalyze() {
    const text = emotionInput.value.trim();

    // Validation
    if (!text) {
        showError('Please enter some text to analyze');
        return;
    }

    if (text.length < 3) {
        showError('Please enter at least 3 characters');
        return;
    }

    // Show loading state
    clearError();
    hideResults();
    showLoading();
    analyzeBtn.disabled = true;

    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text }),
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            showError(data.error || 'Failed to analyze emotion');
            return;
        }

        // Store result and display
        state.lastAnalysisResult = {
            text,
            emotions: data.emotions,
        };

        displayResults(data.emotions, text);
        console.log('[ANALYSIS] Success:', data.emotions);
    } catch (error) {
        console.error('[ERROR] Analysis failed:', error);
        showError('Failed to connect to server. Make sure the Flask backend is running.');
    } finally {
        hideLoading();
        analyzeBtn.disabled = false;
    }
}

/**
 * Display analysis results
 * @param {Array} emotions - Array of emotion objects
 * @param {string} text - Original input text
 */
function displayResults(emotions, text) {
    // Display input text
    resultText.textContent = text;

    // Clear previous results
    emotionsGrid.innerHTML = '';
    confidenceBars.innerHTML = '';

    // Display emotion badges
    emotions.forEach((emotion, index) => {
        const badge = createEmotionBadge(emotion, index);
        emotionsGrid.appendChild(badge);
    });

    // Display confidence bars
    emotions.forEach((emotion, index) => {
        const bar = createConfidenceBar(emotion, index);
        confidenceBars.appendChild(bar);
    });

    // Show results with animation
    showResults();
}

/**
 * Create emotion badge element
 * @param {Object} emotion - Emotion data
 * @param {number} index - Index for animation delay
 * @returns {HTMLElement}
 */
function createEmotionBadge(emotion, index) {
    const badge = document.createElement('div');
    badge.className = 'emotion-result';
    badge.style.animationDelay = `${index * 100}ms`;

    const emoji = document.createElement('div');
    emoji.className = 'emotion-result-emoji';
    emoji.textContent = emotion.emoji;

    const name = document.createElement('div');
    name.className = 'emotion-result-name';
    name.textContent = emotion.emotion;

    const confidence = document.createElement('div');
    confidence.className = 'emotion-result-confidence';
    confidence.textContent = `${emotion.confidence.toFixed(1)}%`;

    badge.appendChild(emoji);
    badge.appendChild(name);
    badge.appendChild(confidence);

    // Add hover animation
    badge.addEventListener('mouseenter', () => {
        emoji.style.animation = 'bounce-emoji 600ms ease-out';
    });

    return badge;
}

/**
 * Create confidence bar element
 * @param {Object} emotion - Emotion data
 * @param {number} index - Index for animation delay
 * @returns {HTMLElement}
 */
function createConfidenceBar(emotion, index) {
    const barContainer = document.createElement('div');
    barContainer.className = 'confidence-bar';
    barContainer.style.animationDelay = `${index * 100}ms`;

    const label = document.createElement('div');
    label.className = 'bar-label';
    label.textContent = emotion.emotion;

    const chartContainer = document.createElement('div');
    chartContainer.className = 'bar-container';

    const fill = document.createElement('div');
    fill.className = 'bar-fill';
    fill.style.width = '0%';

    const percentage = document.createElement('span');
    percentage.className = 'bar-percentage';
    percentage.textContent = `${emotion.confidence.toFixed(1)}%`;

    fill.appendChild(percentage);
    chartContainer.appendChild(fill);

    barContainer.appendChild(label);
    barContainer.appendChild(chartContainer);

    // Animate bar fill
    setTimeout(() => {
        fill.style.width = `${emotion.confidence}%`;
    }, 100 + index * 100);

    return barContainer;
}

/* ========================================================================
   7. HISTORY MANAGEMENT
   ======================================================================== */

/**
 * Load history from backend
 */
async function loadHistory() {
    if (state.currentSection !== 'history') return;

    historyLoading.classList.remove('hidden');
    historyContainer.innerHTML = '';
    emptyHistory.classList.add('hidden');

    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/history`);
        const data = await response.json();

        if (!data.success) {
            showError('Failed to load history');
            return;
        }

        state.history = data.history;

        if (data.history.length === 0) {
            showEmptyHistory();
        } else {
            displayHistory(data.history);
        }

        console.log('[HISTORY] Loaded:', data.history.length, 'entries');
    } catch (error) {
        console.error('[ERROR] Failed to load history:', error);
        showError('Failed to load history');
    } finally {
        historyLoading.classList.add('hidden');
    }
}

/**
 * Display history cards
 * @param {Array} history - History entries
 */
function displayHistory(history) {
    emptyHistory.classList.add('hidden');
    historyContainer.innerHTML = '';

    history.forEach((entry, index) => {
        const card = createHistoryCard(entry, index);
        historyContainer.appendChild(card);
    });
}

/**
 * Create history card element
 * @param {Object} entry - History entry
 * @param {number} index - Index for animation delay
 * @returns {HTMLElement}
 */
function createHistoryCard(entry, index) {
    const card = document.createElement('div');
    card.className = 'history-card';
    card.style.animationDelay = `${index * 50}ms`;

    // Timestamp
    const timestamp = document.createElement('div');
    timestamp.className = 'card-timestamp';
    timestamp.textContent = formatDate(entry.created_at);

    // Text
    const text = document.createElement('div');
    text.className = 'card-text';
    text.textContent = truncateText(entry.sentence, 150);
    text.title = entry.sentence;

    // Emotions
    const emotionsContainer = document.createElement('div');
    emotionsContainer.className = 'card-emotions';

    entry.emotions.forEach((emotion, idx) => {
        const emotionEl = document.createElement('div');
        emotionEl.className = 'card-emotion';

        const emoji = document.createElement('span');
        emoji.className = 'card-emotion-emoji';
        emoji.textContent = entry.emojis[idx] || EMOTION_EMOJIS[emotion] || '😐';

        const name = document.createElement('span');
        name.textContent = emotion;

        emotionEl.appendChild(emoji);
        emotionEl.appendChild(name);
        emotionsContainer.appendChild(emotionEl);
    });

    card.appendChild(timestamp);
    card.appendChild(text);
    card.appendChild(emotionsContainer);

    return card;
}

/**
 * Show empty history state
 */
function showEmptyHistory() {
    historyContainer.innerHTML = '';
    emptyHistory.classList.remove('hidden');
}

/**
 * Handle clear history
 */
async function handleClearHistory() {
    if (!confirm('Are you sure you want to clear all history? This cannot be undone.')) {
        return;
    }

    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/clear-history`, {
            method: 'POST',
        });

        const data = await response.json();

        if (!data.success) {
            showError('Failed to clear history');
            return;
        }

        state.history = [];
        showEmptyHistory();
        console.log('[HISTORY] Cleared');
    } catch (error) {
        console.error('[ERROR] Failed to clear history:', error);
        showError('Failed to clear history');
    }
}

/* ========================================================================
   8. UI STATE HELPERS
   ======================================================================== */

/**
 * Show loading indicator
 */
function showLoading() {
    loadingIndicator.classList.remove('hidden');
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    loadingIndicator.classList.add('hidden');
}

/**
 * Show error message
 * @param {string} message - Error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
}

/**
 * Clear error message
 */
function clearError() {
    errorMessage.classList.add('hidden');
}

/**
 * Show results container
 */
function showResults() {
    resultsContainer.classList.remove('hidden');
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/**
 * Hide results container
 */
function hideResults() {
    resultsContainer.classList.add('hidden');
}

/* ========================================================================
   9. UTILITY FUNCTIONS
   ======================================================================== */

/**
 * Format date/time
 * @param {string} dateString - ISO date string
 * @returns {string}
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();

    // Calculate difference in hours
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMins / 60);
    const diffDays = Math.floor(diffHours / 24);

    if (diffMins < 1) return 'Just now';
    if (diffMins < 60) return `${diffMins}m ago`;
    if (diffHours < 24) return `${diffHours}h ago`;
    if (diffDays < 7) return `${diffDays}d ago`;

    // Format as date
    return date.toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
    });
}

/**
 * Truncate text to specified length
 * @param {string} text - Text to truncate
 * @param {number} length - Maximum length
 * @returns {string}
 */
function truncateText(text, length) {
    if (text.length <= length) return text;
    return text.substring(0, length) + '...';
}

/* ========================================================================
   10. LOGGING & DEBUG
   ======================================================================== */

console.log('%c✨ Emotion Classifier App Loaded ✨', 'color: #6366f1; font-weight: bold; font-size: 14px;');
console.log('%cAPI Base URL: ' + CONFIG.API_BASE_URL, 'color: #818cf8;');
console.log('%cReady to analyze emotions!', 'color: #10b981; font-weight: bold;');
