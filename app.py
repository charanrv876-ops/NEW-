"""
AI-Powered Socratic Dialogue Tutor
Main Flask application with advanced Socratic questioning capabilities
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import datetime
import json

from socratic_engine import SocraticEngine
from reasoning_trace import ReasoningTrace
from fallacy_detector import FallacyDetector

load_dotenv()

app = Flask(__name__, static_folder='static')
CORS(app)

# Initialize the Socratic engine
socratic_engine = SocraticEngine(api_key=os.getenv('OPENAI_API_KEY'))

# Store active sessions (in production, use Redis or database)
sessions = {}


@app.route('/')
def index():
    """Serve the main application"""
    return send_from_directory('static', 'index.html')


@app.route('/api/topics', methods=['GET'])
def get_topics():
    """Get available topics for Socratic dialogue"""
    topics = [
        {
            'id': 'justice',
            'title': 'What is Justice?',
            'description': 'Explore the nature of justice, fairness, and moral equity',
            'difficulty': 'advanced',
            'estimated_time': '20-30 minutes'
        },
        {
            'id': 'free_will',
            'title': 'Do We Have Free Will?',
            'description': 'Examine determinism, choice, and moral responsibility',
            'difficulty': 'advanced',
            'estimated_time': '25-35 minutes'
        },
        {
            'id': 'truth',
            'title': 'What is Truth?',
            'description': 'Investigate objective vs subjective truth and epistemology',
            'difficulty': 'intermediate',
            'estimated_time': '15-25 minutes'
        },
        {
            'id': 'ethical_ai',
            'title': 'Is AI Ethical?',
            'description': 'Debate the ethics of artificial intelligence and automation',
            'difficulty': 'intermediate',
            'estimated_time': '20-30 minutes'
        },
        {
            'id': 'rights',
            'title': 'What are Human Rights?',
            'description': 'Question the foundations and universality of human rights',
            'difficulty': 'advanced',
            'estimated_time': '25-35 minutes'
        },
        {
            'id': 'consciousness',
            'title': 'What is Consciousness?',
            'description': 'Explore the nature of subjective experience and awareness',
            'difficulty': 'expert',
            'estimated_time': '30-40 minutes'
        }
    ]
    return jsonify({'topics': topics})


@app.route('/api/session/start', methods=['POST'])
def start_session():
    """Start a new Socratic dialogue session"""
    data = request.json
    topic_id = data.get('topic_id')
    
    if not topic_id:
        return jsonify({'error': 'Topic ID required'}), 400
    
    # Create new session
    session_id = f"session_{datetime.now().timestamp()}"
    
    sessions[session_id] = {
        'topic_id': topic_id,
        'reasoning_trace': ReasoningTrace(topic_id),
        'fallacy_detector': FallacyDetector(),
        'dialogue_history': [],
        'started_at': datetime.now().isoformat(),
        'turn_count': 0
    }
    
    # Generate opening question
    opening_message = socratic_engine.generate_opening_question(topic_id)
    
    sessions[session_id]['dialogue_history'].append({
        'role': 'tutor',
        'content': opening_message,
        'timestamp': datetime.now().isoformat()
    })
    
    return jsonify({
        'session_id': session_id,
        'message': opening_message
    })


@app.route('/api/session/<session_id>/respond', methods=['POST'])
def respond(session_id):
    """Process student response and generate Socratic question"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    student_message = data.get('message', '')
    
    if not student_message:
        return jsonify({'error': 'Message required'}), 400
    
    session = sessions[session_id]
    session['turn_count'] += 1
    
    # Add student message to history
    session['dialogue_history'].append({
        'role': 'student',
        'content': student_message,
        'timestamp': datetime.now().isoformat()
    })
    
    # Analyze student's response
    reasoning_trace = session['reasoning_trace']
    fallacy_detector = session['fallacy_detector']
    
    # Update reasoning trace
    analysis = reasoning_trace.analyze_statement(student_message)
    
    # Detect logical fallacies
    fallacies = fallacy_detector.detect(student_message)
    
    # Generate context-aware Socratic question
    tutor_response = socratic_engine.generate_response(
        topic_id=session['topic_id'],
        dialogue_history=session['dialogue_history'],
        analysis=analysis,
        fallacies=fallacies,
        turn_count=session['turn_count']
    )
    
    # Add tutor response to history
    session['dialogue_history'].append({
        'role': 'tutor',
        'content': tutor_response['message'],
        'timestamp': datetime.now().isoformat(),
        'reasoning_insight': tutor_response.get('insight'),
        'detected_fallacies': fallacies
    })
    
    return jsonify({
        'message': tutor_response['message'],
        'insight': tutor_response.get('insight'),
        'progress': reasoning_trace.get_progress(),
        'fallacies_detected': len(fallacies) > 0
    })


@app.route('/api/session/<session_id>/summary', methods=['GET'])
def get_summary(session_id):
    """Generate comprehensive summary of the dialogue"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    reasoning_trace = session['reasoning_trace']
    
    # Generate comprehensive summary
    summary = socratic_engine.generate_summary(
        dialogue_history=session['dialogue_history'],
        reasoning_trace=reasoning_trace,
        topic_id=session['topic_id']
    )
    
    return jsonify(summary)


@app.route('/api/session/<session_id>/history', methods=['GET'])
def get_history(session_id):
    """Get dialogue history for a session"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    return jsonify({
        'history': session['dialogue_history'],
        'turn_count': session['turn_count'],
        'started_at': session['started_at']
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_ENV') == 'development')
