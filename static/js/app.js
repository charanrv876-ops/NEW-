/**
 * AI-Powered Socratic Dialogue Tutor - Frontend Application
 */

class SocraticDialogueTutor {
    constructor() {
        this.currentSessionId = null;
        this.currentTopic = null;
        this.messageHistory = [];
        this.reasoningTrace = [];
        
        this.initializeApp();
        this.bindEvents();
    }

    initializeApp() {
        this.showWelcomeScreen();
        this.loadAvailableTopics();
    }

    bindEvents() {
        // Navigation events
        document.getElementById('helpBtn').addEventListener('click', () => this.showModal('helpModal'));
        document.getElementById('settingsBtn').addEventListener('click', () => this.showModal('settingsModal'));
        
        // Modal events
        document.querySelectorAll('.modal-close').forEach(btn => {
            btn.addEventListener('click', (e) => this.hideModal(e.target.closest('.modal').id));
        });
        
        // Click outside modal to close
        document.querySelectorAll('.modal').forEach(modal => {
            modal.addEventListener('click', (e) => {
                if (e.target === modal) {
                    this.hideModal(modal.id);
                }
            });
        });

        // Input events
        const messageInput = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        const charCount = document.getElementById('charCount');

        if (messageInput) {
            messageInput.addEventListener('input', () => {
                const length = messageInput.value.length;
                charCount.textContent = `${length}/2000`;
                sendBtn.disabled = length === 0 || length > 2000;
            });

            messageInput.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && !e.shiftKey && !sendBtn.disabled) {
                    e.preventDefault();
                    this.sendMessage();
                }
            });
        }

        if (sendBtn) {
            sendBtn.addEventListener('click', () => this.sendMessage());
        }

        // Session control events
        const endSessionBtn = document.getElementById('endSessionBtn');
        if (endSessionBtn) {
            endSessionBtn.addEventListener('click', () => this.endSession());
        }

        const insightsBtn = document.getElementById('insightsBtn');
        if (insightsBtn) {
            insightsBtn.addEventListener('click', () => this.toggleInsights());
        }

        // Feedback screen events
        const newSessionBtn = document.getElementById('newSessionBtn');
        if (newSessionBtn) {
            newSessionBtn.addEventListener('click', () => this.startNewSession());
        }

        const downloadReportBtn = document.getElementById('downloadReportBtn');
        if (downloadReportBtn) {
            downloadReportBtn.addEventListener('click', () => this.downloadReport());
        }
    }

    async loadAvailableTopics() {
        try {
            const response = await fetch('/api/topics');
            const data = await response.json();
            
            const topicsGrid = document.getElementById('topicsGrid');
            topicsGrid.innerHTML = '';

            data.topics.forEach(topic => {
                const topicCard = this.createTopicCard(topic);
                topicsGrid.appendChild(topicCard);
            });
        } catch (error) {
            console.error('Error loading topics:', error);
            this.showError('Failed to load topics. Please refresh the page.');
        }
    }

    createTopicCard(topic) {
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.innerHTML = `
            <h4>${topic.title}</h4>
            <p>${topic.description}</p>
            <div class="topic-meta">
                <span class="difficulty-badge difficulty-${topic.difficulty.toLowerCase()}">${topic.difficulty}</span>
                <span>${topic.estimated_time}</span>
            </div>
        `;
        
        card.addEventListener('click', () => this.startDialogue(topic));
        return card;
    }

    async startDialogue(topic) {
        try {
            this.showLoading('Starting dialogue...');
            
            const response = await fetch('/api/start-dialogue', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    topic: topic.id,
                    message: '' // Initial message is empty for start
                })
            });

            if (!response.ok) {
                throw new Error('Failed to start dialogue');
            }

            const data = await response.json();
            
            this.currentSessionId = data.session_id;
            this.currentTopic = topic;
            this.messageHistory = [];
            this.reasoningTrace = [];

            this.showDialogueInterface();
            this.addMessage('tutor', data.message, {
                reasoning: data.reasoning_insight,
                suggestions: data.suggestions
            });

            this.updateTopicInfo(topic);
            this.updateSuggestions(data.suggestions);

        } catch (error) {
            console.error('Error starting dialogue:', error);
            this.showError('Failed to start dialogue. Please try again.');
        } finally {
            this.hideLoading();
        }
    }

    async sendMessage() {
        const messageInput = document.getElementById('messageInput');
        const message = messageInput.value.trim();
        
        if (!message || !this.currentSessionId) return;

        try {
            // Add user message to UI immediately
            this.addMessage('student', message);
            messageInput.value = '';
            document.getElementById('charCount').textContent = '0/2000';
            document.getElementById('sendBtn').disabled = true;

            this.showLoading('Analyzing your response...');

            const response = await fetch('/api/continue-dialogue', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    session_id: this.currentSessionId,
                    message: message
                })
            });

            if (!response.ok) {
                throw new Error('Failed to continue dialogue');
            }

            const data = await response.json();

            // Add tutor response
            this.addMessage('tutor', data.message, {
                reasoning: data.reasoning_insight,
                suggestions: data.suggestions,
                fallacies: data.detected_fallacies,
                argumentStructure: data.argument_structure
            });

            // Update sidebar with insights
            this.updateReasoningTrace(data);
            this.updateInsights(data.detected_fallacies, data.argument_structure);
            this.updateSuggestions(data.suggestions);

        } catch (error) {
            console.error('Error sending message:', error);
            this.showError('Failed to send message. Please try again.');
        } finally {
            this.hideLoading();
        }
    }

    addMessage(role, content, metadata = {}) {
        const messagesContainer = document.getElementById('messagesContainer');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;

        const timestamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        
        messageDiv.innerHTML = `
            <div class="message-header">
                <div class="message-avatar ${role}">
                    ${role === 'tutor' ? 'AI' : 'You'}
                </div>
                <div class="message-meta">
                    <span class="message-role">${role === 'tutor' ? 'Socratic Tutor' : 'You'}</span>
                    <span class="message-time">${timestamp}</span>
                </div>
            </div>
            <div class="message-content">${this.formatMessageContent(content)}</div>
        `;

        // Add insights for tutor messages
        if (role === 'tutor' && metadata.reasoning) {
            const insightsDiv = document.createElement('div');
            insightsDiv.className = 'message-insights';
            insightsDiv.innerHTML = `
                <h5><i class="fas fa-lightbulb"></i> Reasoning Insight</h5>
                <p>${metadata.reasoning}</p>
            `;
            messageDiv.appendChild(insightsDiv);
        }

        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        // Store in message history
        this.messageHistory.push({
            role,
            content,
            timestamp: new Date().toISOString(),
            metadata
        });
    }

    formatMessageContent(content) {
        // Simple formatting for better readability
        return content
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>');
    }

    updateReasoningTrace(data) {
        const reasoningTrace = document.getElementById('reasoningTrace');
        
        // Create new trace entry
        const traceEntry = document.createElement('div');
        traceEntry.className = 'trace-entry';
        
        const score = data.reasoning_quality_score || 0.5;
        const scoreClass = score >= 0.7 ? 'score-high' : score >= 0.4 ? 'score-medium' : 'score-low';
        
        traceEntry.innerHTML = `
            <h5>Response ${this.reasoningTrace.length + 1}</h5>
            <p>Quality Score: <span class="trace-score ${scoreClass}">${(score * 100).toFixed(0)}%</span></p>
            ${data.detected_fallacies && data.detected_fallacies.length > 0 ? 
                `<p><strong>Issues:</strong> ${data.detected_fallacies.map(f => f.name).join(', ')}</p>` : 
                '<p><strong>Status:</strong> No major logical issues detected</p>'
            }
        `;

        // Remove placeholder if it exists
        const placeholder = reasoningTrace.querySelector('.trace-placeholder');
        if (placeholder) {
            placeholder.remove();
        }

        reasoningTrace.appendChild(traceEntry);
        
        // Keep only last 5 entries
        const entries = reasoningTrace.querySelectorAll('.trace-entry');
        if (entries.length > 5) {
            entries[0].remove();
        }

        this.reasoningTrace.push({
            score,
            fallacies: data.detected_fallacies || [],
            argumentStructure: data.argument_structure
        });
    }

    updateInsights(fallacies, argumentStructure) {
        const insightsPanel = document.getElementById('currentInsights');
        insightsPanel.innerHTML = '';

        // Remove placeholder
        const placeholder = insightsPanel.querySelector('.insights-placeholder');
        if (placeholder) {
            placeholder.remove();
        }

        if (fallacies && fallacies.length > 0) {
            fallacies.forEach(fallacy => {
                const insightDiv = document.createElement('div');
                insightDiv.className = `insight-item fallacy-detected`;
                insightDiv.innerHTML = `
                    <div class="insight-type">Logical Fallacy Detected</div>
                    <strong>${fallacy.name}</strong>
                    <p>${fallacy.description}</p>
                    <small><strong>Suggestion:</strong> ${fallacy.intervention_suggestion}</small>
                `;
                insightsPanel.appendChild(insightDiv);
            });
        }

        if (argumentStructure && argumentStructure.strength) {
            const strengthDiv = document.createElement('div');
            strengthDiv.className = 'insight-item';
            strengthDiv.innerHTML = `
                <div class="insight-type">Argument Analysis</div>
                <p><strong>Structure Strength:</strong> ${argumentStructure.strength}</p>
                <p><strong>Premises:</strong> ${argumentStructure.premises ? argumentStructure.premises.length : 0}</p>
            `;
            insightsPanel.appendChild(strengthDiv);
        }

        if (insightsPanel.children.length === 0) {
            insightsPanel.innerHTML = '<p class="insights-placeholder">No specific insights for this response.</p>';
        }
    }

    updateSuggestions(suggestions) {
        if (!suggestions || suggestions.length === 0) return;

        const suggestionsList = document.getElementById('suggestions').querySelector('.suggestions-list');
        suggestionsList.innerHTML = '';

        suggestions.forEach(suggestion => {
            const li = document.createElement('li');
            li.textContent = suggestion;
            suggestionsList.appendChild(li);
        });
    }

    updateTopicInfo(topic) {
        document.getElementById('currentTopic').textContent = topic.title;
        document.getElementById('sessionInfo').textContent = `${topic.difficulty} • ${topic.estimated_time}`;
    }

    async endSession() {
        if (!this.currentSessionId) return;

        try {
            this.showLoading('Generating feedback...');

            const response = await fetch('/api/get-feedback', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    session_id: this.currentSessionId
                })
            });

            if (!response.ok) {
                throw new Error('Failed to get feedback');
            }

            const feedbackData = await response.json();
            this.showFeedbackScreen(feedbackData);

        } catch (error) {
            console.error('Error ending session:', error);
            this.showError('Failed to generate feedback. Please try again.');
        } finally {
            this.hideLoading();
        }
    }

    showFeedbackScreen(feedbackData) {
        this.hideAllScreens();
        document.getElementById('feedbackScreen').classList.remove('hidden');

        // Update overall score
        const overallScore = feedbackData.session_summary.overall_score;
        document.getElementById('overallScore').textContent = (overallScore * 100).toFixed(0) + '%';

        // Update score breakdown
        this.updateScoreBreakdown(feedbackData.category_scores);

        // Update charts
        this.updateProgressChart(feedbackData.visual_summary.reasoning_quality_over_time);
        this.updateSkillsChart(feedbackData.visual_summary.category_radar_chart);

        // Update narrative feedback
        document.getElementById('narrativeFeedback').textContent = feedbackData.narrative_feedback;

        // Update recommendations
        this.updateRecommendations(feedbackData.recommendations);

        // Update next steps
        this.updateNextSteps(feedbackData.next_steps);
    }

    updateScoreBreakdown(categoryScores) {
        const scoreBreakdown = document.getElementById('scoreBreakdown');
        scoreBreakdown.innerHTML = '';

        Object.entries(categoryScores).forEach(([category, scoreData]) => {
            const scoreItem = document.createElement('div');
            scoreItem.className = 'score-item';
            scoreItem.innerHTML = `
                <span class="score-item-value">${(scoreData.score * 100).toFixed(0)}%</span>
                <span class="score-item-label">${this.formatCategoryName(category)}</span>
            `;
            scoreBreakdown.appendChild(scoreItem);
        });
    }

    updateProgressChart(progressData) {
        const ctx = document.getElementById('progressChart').getContext('2d');
        
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: progressData.scores.map((_, i) => `Response ${i + 1}`),
                datasets: [{
                    label: 'Reasoning Quality',
                    data: progressData.scores.map(score => score * 100),
                    borderColor: '#2563eb',
                    backgroundColor: 'rgba(37, 99, 235, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        title: {
                            display: true,
                            text: 'Quality Score (%)'
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }

    updateSkillsChart(skillsData) {
        const ctx = document.getElementById('skillsChart').getContext('2d');
        
        const labels = Object.keys(skillsData).map(key => this.formatCategoryName(key));
        const data = Object.values(skillsData).map(score => score * 100);

        new Chart(ctx, {
            type: 'radar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Skills Assessment',
                    data: data,
                    borderColor: '#2563eb',
                    backgroundColor: 'rgba(37, 99, 235, 0.2)',
                    pointBackgroundColor: '#2563eb',
                    pointBorderColor: '#ffffff',
                    pointBorderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    r: {
                        beginAtZero: true,
                        max: 100,
                        ticks: {
                            stepSize: 20
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }

    updateRecommendations(recommendations) {
        const recommendationsList = document.getElementById('recommendationsList');
        recommendationsList.innerHTML = '';

        recommendations.forEach(rec => {
            const recItem = document.createElement('div');
            recItem.className = 'recommendation-item';
            recItem.innerHTML = `
                <div class="recommendation-header">
                    <span class="recommendation-title">${rec.category}</span>
                    <span class="priority-badge priority-${rec.priority}">${rec.priority.toUpperCase()}</span>
                </div>
                <p>${rec.issue}</p>
                <div class="recommendation-strategies">
                    <h6>Suggested Strategies:</h6>
                    <ul>
                        ${rec.strategies.map(strategy => `<li>${strategy}</li>`).join('')}
                    </ul>
                </div>
            `;
            recommendationsList.appendChild(recItem);
        });
    }

    updateNextSteps(nextSteps) {
        const nextStepsList = document.getElementById('nextStepsList');
        nextStepsList.innerHTML = '';

        nextSteps.forEach(step => {
            const li = document.createElement('li');
            li.textContent = step;
            nextStepsList.appendChild(li);
        });
    }

    formatCategoryName(category) {
        return category
            .split('_')
            .map(word => word.charAt(0).toUpperCase() + word.slice(1))
            .join(' ');
    }

    startNewSession() {
        this.currentSessionId = null;
        this.currentTopic = null;
        this.messageHistory = [];
        this.reasoningTrace = [];
        this.showWelcomeScreen();
    }

    downloadReport() {
        // Create a simple text report
        const report = this.generateTextReport();
        const blob = new Blob([report], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        
        const a = document.createElement('a');
        a.href = url;
        a.download = `socratic-dialogue-report-${new Date().toISOString().split('T')[0]}.txt`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    }

    generateTextReport() {
        const topic = this.currentTopic ? this.currentTopic.title : 'Unknown Topic';
        const date = new Date().toLocaleDateString();
        
        let report = `SOCRATIC DIALOGUE SESSION REPORT\n`;
        report += `=====================================\n\n`;
        report += `Topic: ${topic}\n`;
        report += `Date: ${date}\n`;
        report += `Messages Exchanged: ${this.messageHistory.length}\n\n`;
        
        report += `DIALOGUE TRANSCRIPT\n`;
        report += `==================\n\n`;
        
        this.messageHistory.forEach((msg, index) => {
            const role = msg.role === 'tutor' ? 'Tutor' : 'Student';
            report += `${index + 1}. ${role}: ${msg.content}\n\n`;
        });
        
        return report;
    }

    toggleInsights() {
        const sidebar = document.querySelector('.sidebar');
        sidebar.classList.toggle('collapsed');
    }

    showWelcomeScreen() {
        this.hideAllScreens();
        document.getElementById('welcomeScreen').classList.remove('hidden');
    }

    showDialogueInterface() {
        this.hideAllScreens();
        document.getElementById('dialogueInterface').classList.remove('hidden');
    }

    hideAllScreens() {
        document.getElementById('welcomeScreen').classList.add('hidden');
        document.getElementById('dialogueInterface').classList.add('hidden');
        document.getElementById('feedbackScreen').classList.add('hidden');
    }

    showModal(modalId) {
        document.getElementById(modalId).classList.remove('hidden');
    }

    hideModal(modalId) {
        document.getElementById(modalId).classList.add('hidden');
    }

    showLoading(message = 'Loading...') {
        const overlay = document.getElementById('loadingOverlay');
        const messageEl = overlay.querySelector('p');
        messageEl.textContent = message;
        overlay.classList.remove('hidden');
    }

    hideLoading() {
        document.getElementById('loadingOverlay').classList.add('hidden');
    }

    showError(message) {
        // Simple error display - could be enhanced with a proper notification system
        alert(message);
    }
}

// Initialize the application when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new SocraticDialogueTutor();
});