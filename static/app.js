/**
 * Socratic Dialogue Tutor - Frontend Application
 * Handles all client-side interactions and API communication
 */

// Configuration
const API_BASE = window.location.origin;
const API = {
    topics: `${API_BASE}/api/topics`,
    startSession: `${API_BASE}/api/session/start`,
    respond: (sessionId) => `${API_BASE}/api/session/${sessionId}/respond`,
    summary: (sessionId) => `${API_BASE}/api/session/${sessionId}/summary`,
    history: (sessionId) => `${API_BASE}/api/session/${sessionId}/history`
};

// State Management
const state = {
    currentScreen: 'welcome',
    sessionId: null,
    currentTopic: null,
    messageCount: 0,
    topics: []
};

// ===========================
// Screen Navigation
// ===========================

function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });
    document.getElementById(`${screenId}-screen`).classList.add('active');
    state.currentScreen = screenId;
}

function showTopics() {
    loadTopics();
}

function showAbout() {
    document.getElementById('about-modal').classList.add('active');
}

function closeModal() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.classList.remove('active');
    });
}

// ===========================
// Topic Management
// ===========================

async function loadTopics() {
    showLoading();
    
    try {
        const response = await fetch(API.topics);
        const data = await response.json();
        state.topics = data.topics;
        
        renderTopics(data.topics);
        showScreen('topic');
    } catch (error) {
        console.error('Error loading topics:', error);
        showError('Failed to load topics. Please check your connection and try again.');
    } finally {
        hideLoading();
    }
}

function renderTopics(topics) {
    const grid = document.getElementById('topics-grid');
    grid.innerHTML = '';
    
    topics.forEach(topic => {
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.onclick = () => startTopic(topic);
        
        card.innerHTML = `
            <div class="topic-header">
                <div>
                    <h3>${topic.title}</h3>
                    <span class="difficulty-badge difficulty-${topic.difficulty}">
                        ${topic.difficulty}
                    </span>
                </div>
            </div>
            <p>${topic.description}</p>
            <div class="topic-meta">
                <span>⏱️ ${topic.estimated_time}</span>
            </div>
        `;
        
        grid.appendChild(card);
    });
}

async function startTopic(topic) {
    showLoading();
    
    try {
        const response = await fetch(API.startSession, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                topic_id: topic.id
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            state.sessionId = data.session_id;
            state.currentTopic = topic;
            state.messageCount = 0;
            
            initializeDialogue(topic, data.message);
            showScreen('dialogue');
        } else {
            throw new Error(data.error || 'Failed to start session');
        }
    } catch (error) {
        console.error('Error starting topic:', error);
        showError('Failed to start dialogue. Please try again.');
    } finally {
        hideLoading();
    }
}

// ===========================
// Dialogue Management
// ===========================

function initializeDialogue(topic, openingMessage) {
    // Update topic display
    document.getElementById('topic-title').textContent = topic.title;
    document.getElementById('topic-description').textContent = topic.description;
    
    // Clear chat
    const chatMessages = document.getElementById('chat-messages');
    chatMessages.innerHTML = '';
    
    // Reset stats
    updateStats({
        turnCount: 0,
        depthLevel: '—',
        assumptionsCount: 0
    });
    
    // Add opening message
    addMessage('tutor', openingMessage);
    
    // Focus input
    document.getElementById('message-input').focus();
}

async function sendMessage() {
    const input = document.getElementById('message-input');
    const message = input.value.trim();
    
    if (!message || !state.sessionId) return;
    
    // Add student message to chat
    addMessage('student', message);
    
    // Clear input
    input.value = '';
    input.disabled = true;
    document.getElementById('send-btn').disabled = true;
    
    showLoading();
    
    try {
        const response = await fetch(API.respond(state.sessionId), {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Add tutor response
            addMessage('tutor', data.message, data.insight);
            
            // Update stats
            state.messageCount++;
            updateStats({
                turnCount: state.messageCount,
                depthLevel: data.progress?.depth_trend || '—',
                assumptionsCount: data.progress?.assumptions_identified || 0
            });
            
            // Show fallacy notification if detected
            if (data.fallacies_detected) {
                showNotification('The tutor noticed some logical patterns worth examining', 'info');
            }
        } else {
            throw new Error(data.error || 'Failed to send message');
        }
    } catch (error) {
        console.error('Error sending message:', error);
        showError('Failed to send message. Please try again.');
    } finally {
        input.disabled = false;
        document.getElementById('send-btn').disabled = false;
        input.focus();
        hideLoading();
    }
}

function addMessage(role, content, insight = null) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    const avatar = role === 'tutor' ? '🎓' : '👤';
    const author = role === 'tutor' ? 'Socratic Tutor' : 'You';
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    let insightHTML = '';
    if (insight) {
        insightHTML = `
            <div class="message-insight">
                💡 <strong>Targeting:</strong> ${insight}
            </div>
        `;
    }
    
    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">
            <div class="message-header">
                <span class="message-author">${author}</span>
                <span class="message-time">${time}</span>
            </div>
            <div class="message-text">${escapeHtml(content)}</div>
            ${insightHTML}
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function updateStats(stats) {
    if (stats.turnCount !== undefined) {
        document.getElementById('turn-count').textContent = stats.turnCount;
    }
    if (stats.depthLevel !== undefined) {
        document.getElementById('depth-level').textContent = 
            formatDepthLevel(stats.depthLevel);
    }
    if (stats.assumptionsCount !== undefined) {
        document.getElementById('assumptions-count').textContent = stats.assumptionsCount;
    }
}

function formatDepthLevel(level) {
    const levels = {
        'starting': '🌱',
        'steady': '📊',
        'improving': '📈',
        'deep': '🎯',
        'moderate': '📊',
        'surface': '🌱'
    };
    return levels[level] || level;
}

// ===========================
// Summary Management
// ===========================

async function endDialogue() {
    if (!state.sessionId) return;
    
    if (!confirm('Are you ready to end this dialogue and see your feedback?')) {
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(API.summary(state.sessionId));
        const data = await response.json();
        
        if (response.ok) {
            renderSummary(data);
            showScreen('summary');
        } else {
            throw new Error(data.error || 'Failed to generate summary');
        }
    } catch (error) {
        console.error('Error getting summary:', error);
        showError('Failed to generate summary. Please try again.');
    } finally {
        hideLoading();
    }
}

function renderSummary(summary) {
    const container = document.getElementById('summary-content');
    
    const sections = [
        {
            title: '📈 Argument Evolution',
            content: summary.argument_evolution,
            icon: '📈'
        },
        {
            title: '💪 Strengths',
            content: summary.strengths,
            icon: '💪'
        },
        {
            title: '🎯 Key Insights',
            content: summary.key_insights,
            icon: '🎯'
        },
        {
            title: '🔍 Logical Issues Explored',
            content: summary.logical_issues,
            icon: '🔍'
        },
        {
            title: '💭 Unstated Assumptions',
            content: summary.assumptions,
            icon: '💭'
        },
        {
            title: '🌱 Areas for Growth',
            content: summary.growth_areas,
            icon: '🌱'
        },
        {
            title: '➡️ Next Steps',
            content: summary.next_steps,
            icon: '➡️'
        }
    ];
    
    let html = '';
    
    // Add metrics
    if (summary.metrics) {
        html += `
            <div class="metrics-grid">
                <div class="metric-card">
                    <span class="metric-value">${summary.metrics.total_turns}</span>
                    <span class="metric-label">Total Exchanges</span>
                </div>
                <div class="metric-card">
                    <span class="metric-value">${Math.round(summary.metrics.depth_progression * 100)}%</span>
                    <span class="metric-label">Depth Score</span>
                </div>
                <div class="metric-card">
                    <span class="metric-value">${summary.metrics.assumptions_identified}</span>
                    <span class="metric-label">Assumptions Found</span>
                </div>
                <div class="metric-card">
                    <span class="metric-value">${summary.metrics.contradictions_explored}</span>
                    <span class="metric-label">Contradictions Explored</span>
                </div>
            </div>
        `;
    }
    
    // Add sections
    sections.forEach(section => {
        if (section.content) {
            html += `
                <div class="summary-section">
                    <h3>${section.icon} ${section.title}</h3>
                    ${formatSummaryContent(section.content)}
                </div>
            `;
        }
    });
    
    container.innerHTML = html;
}

function formatSummaryContent(content) {
    if (typeof content === 'string') {
        // Split by newlines and create paragraphs
        const paragraphs = content.split('\n').filter(p => p.trim());
        return paragraphs.map(p => {
            if (p.trim().startsWith('-')) {
                return `<li>${escapeHtml(p.trim().substring(1).trim())}</li>`;
            }
            return `<p>${escapeHtml(p)}</p>`;
        }).join('');
    }
    return `<p>${escapeHtml(String(content))}</p>`;
}

function downloadSummary() {
    const summaryContent = document.getElementById('summary-content');
    const text = summaryContent.innerText;
    
    const blob = new Blob([text], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `socratic-dialogue-summary-${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// ===========================
// UI Helpers
// ===========================

function showLoading() {
    document.getElementById('loading-overlay').classList.add('active');
}

function hideLoading() {
    document.getElementById('loading-overlay').classList.remove('active');
}

function showError(message) {
    alert(message); // In production, use a better notification system
}

function showNotification(message, type = 'info') {
    // Simple notification - in production, use a toast library
    console.log(`[${type.toUpperCase()}] ${message}`);
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function newDialogue() {
    state.sessionId = null;
    state.currentTopic = null;
    state.messageCount = 0;
    loadTopics();
}

// ===========================
// Event Listeners
// ===========================

document.addEventListener('DOMContentLoaded', () => {
    // Enter key to send message
    const messageInput = document.getElementById('message-input');
    messageInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    // Close modal on background click
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeModal();
            }
        });
    });
    
    // Initial screen
    showScreen('welcome');
});

// ===========================
// Keyboard Shortcuts
// ===========================

document.addEventListener('keydown', (e) => {
    // Escape to close modal
    if (e.key === 'Escape') {
        closeModal();
    }
});
