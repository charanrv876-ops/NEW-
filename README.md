# AI-Powered Socratic Dialogue Tutor

An advanced conversational AI system that guides students through critical thinking using the Socratic method. The system engages students in philosophical dialogues, identifies logical fallacies, challenges assumptions, and provides comprehensive feedback on reasoning development.

## 🎯 Features

### Core Capabilities
- **Socratic Questioning**: Guides discovery through strategic questioning rather than direct answers
- **Real-time Reasoning Analysis**: Tracks and analyzes student reasoning patterns
- **Fallacy Detection**: Identifies and addresses logical fallacies in student responses
- **Assumption Challenge**: Exposes and examines unstated assumptions
- **Comprehensive Feedback**: Detailed analysis of reasoning development and growth

### Advanced Features
- **Tone Management**: Maintains constructive and encouraging dialogue tone
- **Adaptive Difficulty**: Adjusts challenge level based on student performance
- **Multiple Topics**: Covers complex philosophical topics like justice, free will, truth, and AI ethics
- **Progress Tracking**: Visual representation of reasoning quality over time
- **Personalized Recommendations**: Specific strategies for improvement

## 🏗️ Architecture

### Backend (Python/FastAPI)
- **Reasoning Engine**: Analyzes argument structure and identifies logical issues
- **Socratic Tutor**: Implements questioning strategies and intervention techniques
- **Feedback System**: Generates comprehensive learning analytics
- **Tone Manager**: Ensures pedagogically effective communication

### Frontend (HTML/CSS/JavaScript)
- **Modern UI**: Clean, responsive interface optimized for dialogue
- **Real-time Chat**: Seamless conversation experience
- **Visual Analytics**: Charts and graphs showing progress
- **Interactive Feedback**: Detailed session analysis and recommendations

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd socratic-dialogue-tutor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the application**
   ```bash
   python run.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8000`

## 📖 Usage Guide

### Starting a Dialogue
1. Choose a topic from the available options
2. Read the topic description and estimated time
3. Click to start your Socratic dialogue

### During the Dialogue
- **Be Honest**: Share your genuine thoughts and reasoning
- **Take Time**: Think carefully before responding
- **Stay Open**: Be willing to examine and revise your views
- **Ask Questions**: Engage actively when confused or curious

### Understanding Feedback
- **Reasoning Trace**: Shows the evolution of your thinking
- **Fallacy Detection**: Identifies logical errors in real-time
- **Progress Charts**: Visual representation of improvement
- **Recommendations**: Specific strategies for growth

## 🎓 Educational Philosophy

### The Socratic Method
The system implements authentic Socratic pedagogy:
- **No Direct Answers**: Learning through guided discovery
- **Question-Based Learning**: Strategic questioning to promote thinking
- **Assumption Examination**: Exposing hidden beliefs and biases
- **Intellectual Humility**: Acknowledging uncertainty and complexity

### Learning Objectives
- Develop critical thinking skills
- Improve logical reasoning abilities
- Learn to identify and avoid fallacies
- Build intellectual confidence and humility
- Practice philosophical inquiry methods

## 🔧 Technical Details

### API Endpoints
- `POST /api/start-dialogue` - Begin a new Socratic dialogue
- `POST /api/continue-dialogue` - Continue an existing dialogue
- `POST /api/get-feedback` - Generate comprehensive session feedback
- `GET /api/topics` - Retrieve available dialogue topics

### Key Components

#### Reasoning Engine
- Fallacy pattern matching
- Argument structure analysis
- Contradiction detection
- Assumption identification
- Quality scoring

#### Socratic Tutor
- Multiple questioning strategies
- Context-aware interventions
- Adaptive difficulty adjustment
- Topic-specific frameworks

#### Feedback System
- Multi-dimensional assessment
- Growth pattern analysis
- Personalized recommendations
- Visual progress tracking

#### Tone Manager
- Emotional state detection
- Appropriate tone selection
- Constructive communication
- Encouragement integration

## 📊 Assessment Categories

### Logical Reasoning (30%)
- Fallacy avoidance
- Argument strength
- Logical consistency

### Critical Thinking (25%)
- Assumption awareness
- Perspective taking
- Evidence evaluation

### Intellectual Growth (20%)
- Position refinement
- Complexity increase
- Self-correction

### Engagement Quality (15%)
- Response depth
- Question engagement
- Curiosity indicators

### Metacognition (10%)
- Reasoning reflection
- Confidence calibration
- Learning awareness

## 🎯 Available Topics

### Justice
Explore fundamental questions about fairness, equality, and moral reasoning
- **Difficulty**: Advanced
- **Duration**: 30-45 minutes
- **Key Concepts**: Rights, desert, punishment, distribution

### Free Will
Examine determinism, choice, and moral responsibility
- **Difficulty**: Advanced
- **Duration**: 25-40 minutes
- **Key Concepts**: Agency, causation, responsibility

### Truth
Investigate the nature of knowledge, belief, and certainty
- **Difficulty**: Intermediate
- **Duration**: 20-35 minutes
- **Key Concepts**: Objectivity, evidence, certainty

### AI Ethics
Contemporary questions about artificial intelligence and responsibility
- **Difficulty**: Advanced
- **Duration**: 35-50 minutes
- **Key Concepts**: Autonomy, bias, accountability

## 🛠️ Development

### Project Structure
```
socratic-dialogue-tutor/
├── app/
│   ├── main.py              # FastAPI application
│   ├── core/                # Core logic modules
│   │   ├── reasoning_engine.py
│   │   ├── socratic_tutor.py
│   │   ├── feedback_system.py
│   │   └── tone_manager.py
│   └── models/              # Data models
│       └── dialogue_models.py
├── static/                  # Frontend assets
│   ├── css/styles.css
│   └── js/app.js
├── templates/               # HTML templates
│   └── index.html
├── requirements.txt         # Python dependencies
└── run.py                  # Startup script
```

### Key Design Principles
- **Pedagogical Effectiveness**: Every interaction serves learning
- **Intellectual Safety**: Supportive environment for exploration
- **Adaptive Intelligence**: Responds to individual student needs
- **Authentic Socratic Method**: True to philosophical tradition
- **Comprehensive Assessment**: Multi-faceted evaluation

## 🔬 Research Applications

This system can be used for:
- **Educational Research**: Studying critical thinking development
- **AI Pedagogy**: Exploring conversational learning systems
- **Philosophy Education**: Teaching Socratic method digitally
- **Assessment Innovation**: New forms of reasoning evaluation

## 🤝 Contributing

We welcome contributions that enhance the educational effectiveness of the system:
- New questioning strategies
- Additional philosophical topics
- Improved fallacy detection
- Enhanced feedback mechanisms
- Accessibility improvements

## 📄 License

This project is designed for educational and research purposes. Please ensure appropriate attribution when using or adapting the system.

## 🙏 Acknowledgments

Built on principles from:
- Classical Socratic dialogue tradition
- Modern critical thinking pedagogy
- Conversational AI research
- Educational assessment theory

---

**Ready to think deeply?** Start your Socratic journey today! 🧠✨