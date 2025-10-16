class SocraticTutorApp {
    constructor() {
        this.currentPhase = 'topicSelection';
        this.currentSession = null;
        this.currentTopic = null;
        this.dialogueHistory = [];
        this.reasoningTrace = {
            exchanges: 0,
            fallacies: 0,
            assumptions: 0,
            interventionPoints: []
        };
        
        this.initializeApp();
    }
    
    initializeApp() {
        this.bindEvents();
        this.loadTopics();
        this.showPhase('topicSelection');
    }
    
    bindEvents() {
        // Topic selection
        document.getElementById('topicSearch').addEventListener('input', (e) => {
            this.filterTopics(e.target.value);
        });
        
        // Dialogue controls
        document.getElementById('sendBtn').addEventListener('click', () => {
            this.sendMessage();
        });
        
        document.getElementById('studentInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Phase controls
        document.getElementById('newDialogueBtn').addEventListener('click', () => {
            this.startNewDialogue();
        });
        
        document.getElementById('endDialogueBtn').addEventListener('click', () => {
            this.endDialogue();
        });
        
        // Help modal
        document.getElementById('helpBtn').addEventListener('click', () => {
            this.showModal('helpModal');
        });
        
        // Modal close
        document.querySelectorAll('.modal-close').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.hideModal(e.target.closest('.modal'));
            });
        });
        
        // Click outside modal to close
        document.querySelectorAll('.modal').forEach(modal => {
            modal.addEventListener('click', (e) => {
                if (e.target === modal) {
                    this.hideModal(modal);
                }
            });
        });
        
        // Reasoning panel toggle
        document.getElementById('toggleReasoning').addEventListener('click', () => {
            this.toggleReasoningPanel();
        });
    }
    
    async loadTopics() {
        try {
            const response = await fetch('/api/topics');
            const data = await response.json();
            this.renderTopics(data.topics);
        } catch (error) {
            console.error('Error loading topics:', error);
            this.showError('Failed to load topics. Please try again.');
        }
    }
    
    renderTopics(topics) {
        const topicGrid = document.getElementById('topicGrid');
        topicGrid.innerHTML = '';
        
        topics.forEach(topic => {
            const topicCard = this.createTopicCard(topic);
            topicGrid.appendChild(topicCard);
        });
    }
    
    createTopicCard(topic) {
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.dataset.topicId = topic.id;
        
        const difficultyClass = `difficulty-${topic.difficulty_level}`;
        
        card.innerHTML = `
            <div class="topic-header">
                <h3 class="topic-title">${topic.name}</h3>
                <span class="difficulty-badge ${difficultyClass}">${topic.difficulty_level}</span>
            </div>
            <p class="topic-description">${topic.description}</p>
            <div class="topic-concepts">
                ${topic.key_concepts.map(concept => 
                    `<span class="concept-tag">${concept}</span>`
                ).join('')}
            </div>
        `;
        
        card.addEventListener('click', () => {
            this.selectTopic(topic);
        });
        
        return card;
    }
    
    selectTopic(topic) {
        // Remove previous selection
        document.querySelectorAll('.topic-card').forEach(card => {
            card.classList.remove('selected');
        });
        
        // Add selection to clicked card
        const selectedCard = document.querySelector(`[data-topic-id="${topic.id}"]`);
        selectedCard.classList.add('selected');
        
        // Start dialogue after a short delay
        setTimeout(() => {
            this.startDialogue(topic);
        }, 500);
    }
    
    async startDialogue(topic) {
        this.currentTopic = topic;
        this.showLoading(true);
        
        try {
            const response = await fetch('/api/dialogue/start', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    topic: topic.id
                })
            });
            
            const data = await response.json();
            this.currentSession = data.session_id;
            
            // Show initial question
            this.showPhase('dialogue');
            this.addMessage('tutor', data.question);
            this.updateTopicInfo(topic);
            
        } catch (error) {
            console.error('Error starting dialogue:', error);
            this.showError('Failed to start dialogue. Please try again.');
        } finally {
            this.showLoading(false);
        }
    }
    
    async sendMessage() {
        const input = document.getElementById('studentInput');
        const message = input.value.trim();
        
        if (!message || !this.currentSession) return;
        
        // Add student message to UI
        this.addMessage('student', message);
        input.value = '';
        
        this.showLoading(true);
        
        try {
            const response = await fetch('/api/dialogue/continue', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    topic: this.currentTopic.id,
                    student_response: message,
                    session_id: this.currentSession
                })
            });
            
            const data = await response.json();
            
            // Add tutor response
            this.addMessage('tutor', data.question);
            
            // Update reasoning trace
            this.updateReasoningTrace(data.reasoning_trace, data.fallacies_detected);
            
            // Update encouragement level
            this.updateEncouragementLevel(data.encouragement_level);
            
        } catch (error) {
            console.error('Error sending message:', error);
            this.showError('Failed to process your response. Please try again.');
        } finally {
            this.showLoading(false);
        }
    }
    
    addMessage(speaker, content) {
        const messagesContainer = document.getElementById('messagesContainer');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${speaker}`;
        
        const now = new Date();
        const timeString = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        
        messageDiv.innerHTML = `
            <div class="message-avatar">
                <i class="fas fa-${speaker === 'tutor' ? 'brain' : 'user'}"></i>
            </div>
            <div class="message-content">
                <div class="message-bubble">${content}</div>
                <div class="message-time">${timeString}</div>
            </div>
        `;
        
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
        
        // Update dialogue history
        this.dialogueHistory.push({
            speaker,
            content,
            timestamp: now.toISOString()
        });
    }
    
    updateReasoningTrace(reasoningTrace, fallacies) {
        this.reasoningTrace = {
            ...this.reasoningTrace,
            ...reasoningTrace,
            fallacies: (this.reasoningTrace.fallacies || 0) + fallacies.length
        };
        
        // Update UI
        document.getElementById('exchangeCount').textContent = this.reasoningTrace.total_steps || 0;
        document.getElementById('fallacyCount').textContent = this.reasoningTrace.fallacies || 0;
        document.getElementById('assumptionCount').textContent = this.reasoningTrace.assumption_chain?.length || 0;
        
        // Update intervention points
        this.updateInterventionPoints(reasoningTrace.recent_intervention_points || []);
    }
    
    updateInterventionPoints(points) {
        const container = document.getElementById('interventionPoints');
        container.innerHTML = '';
        
        points.slice(0, 3).forEach(point => {
            const pointDiv = document.createElement('div');
            pointDiv.className = 'intervention-point';
            pointDiv.textContent = point;
            container.appendChild(pointDiv);
        });
    }
    
    updateEncouragementLevel(level) {
        // This could be used to adjust the UI tone
        console.log('Encouragement level:', level);
    }
    
    updateTopicInfo(topic) {
        document.getElementById('currentTopic').textContent = topic.name;
        document.getElementById('difficultyBadge').textContent = topic.difficulty_level;
        document.getElementById('difficultyBadge').className = `difficulty-badge difficulty-${topic.difficulty_level}`;
    }
    
    async endDialogue() {
        if (!this.currentSession) return;
        
        this.showLoading(true);
        
        try {
            // Get feedback
            const response = await fetch(`/api/dialogue/${this.currentSession}/feedback`);
            const feedback = await response.json();
            
            // Show feedback phase
            this.showPhase('feedback');
            this.renderFeedback(feedback);
            
            // Clean up session
            await fetch(`/api/dialogue/${this.currentSession}`, { method: 'DELETE' });
            this.currentSession = null;
            
        } catch (error) {
            console.error('Error ending dialogue:', error);
            this.showError('Failed to generate feedback. Please try again.');
        } finally {
            this.showLoading(false);
        }
    }
    
    renderFeedback(feedback) {
        // Summary stats
        const summaryStats = document.getElementById('summaryStats');
        summaryStats.innerHTML = `
            <div class="summary-stat">
                <span class="summary-stat-value">${feedback.summary?.total_exchanges || 0}</span>
                <span class="summary-stat-label">Exchanges</span>
            </div>
            <div class="summary-stat">
                <span class="summary-stat-value">${feedback.summary?.duration_minutes || 0}</span>
                <span class="summary-stat-label">Minutes</span>
            </div>
            <div class="summary-stat">
                <span class="summary-stat-value">${feedback.strengths?.length || 0}</span>
                <span class="summary-stat-label">Strengths</span>
            </div>
        `;
        
        // Strengths
        const strengthsList = document.getElementById('strengthsList');
        strengthsList.innerHTML = '';
        (feedback.strengths || []).forEach(strength => {
            const li = document.createElement('li');
            li.innerHTML = `<i class="fas fa-star"></i> ${strength}`;
            strengthsList.appendChild(li);
        });
        
        // Areas for improvement
        const improvementsList = document.getElementById('improvementsList');
        improvementsList.innerHTML = '';
        (feedback.areas_for_improvement || []).forEach(improvement => {
            const li = document.createElement('li');
            li.innerHTML = `<i class="fas fa-target"></i> ${improvement}`;
            improvementsList.appendChild(li);
        });
        
        // Recommendations
        const recommendationsList = document.getElementById('recommendationsList');
        recommendationsList.innerHTML = '';
        (feedback.recommendations || []).forEach(recommendation => {
            const li = document.createElement('li');
            li.innerHTML = `<i class="fas fa-lightbulb"></i> ${recommendation}`;
            recommendationsList.appendChild(li);
        });
        
        // Next steps
        const nextStepsList = document.getElementById('nextStepsList');
        nextStepsList.innerHTML = '';
        (feedback.next_steps || []).forEach(step => {
            const li = document.createElement('li');
            li.innerHTML = `<i class="fas fa-arrow-right"></i> ${step}`;
            nextStepsList.appendChild(li);
        });
    }
    
    startNewDialogue() {
        this.currentSession = null;
        this.currentTopic = null;
        this.dialogueHistory = [];
        this.reasoningTrace = {
            exchanges: 0,
            fallacies: 0,
            assumptions: 0,
            interventionPoints: []
        };
        
        // Clear messages
        document.getElementById('messagesContainer').innerHTML = '';
        document.getElementById('studentInput').value = '';
        
        this.showPhase('topicSelection');
    }
    
    showPhase(phase) {
        // Hide all phases
        document.querySelectorAll('.phase').forEach(p => {
            p.classList.remove('active');
        });
        
        // Show selected phase
        document.getElementById(`${phase}Phase`).classList.add('active');
        this.currentPhase = phase;
    }
    
    showLoading(show) {
        const overlay = document.getElementById('loadingOverlay');
        if (show) {
            overlay.classList.add('active');
        } else {
            overlay.classList.remove('active');
        }
    }
    
    showError(message) {
        // Simple error display - in production, use a proper notification system
        alert(message);
    }
    
    showModal(modalId) {
        const modal = document.getElementById(modalId);
        modal.classList.add('active');
    }
    
    hideModal(modal) {
        modal.classList.remove('active');
    }
    
    toggleReasoningPanel() {
        const content = document.getElementById('reasoningContent');
        const toggle = document.getElementById('toggleReasoning');
        const icon = toggle.querySelector('i');
        
        if (content.style.display === 'none') {
            content.style.display = 'block';
            icon.className = 'fas fa-chevron-down';
        } else {
            content.style.display = 'none';
            icon.className = 'fas fa-chevron-up';
        }
    }
    
    filterTopics(query) {
        const cards = document.querySelectorAll('.topic-card');
        const searchTerm = query.toLowerCase();
        
        cards.forEach(card => {
            const title = card.querySelector('.topic-title').textContent.toLowerCase();
            const description = card.querySelector('.topic-description').textContent.toLowerCase();
            
            if (title.includes(searchTerm) || description.includes(searchTerm)) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    }
}

// Initialize the app when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new SocraticTutorApp();
});