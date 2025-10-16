# 🎓 AI-Powered Socratic Dialogue Tutor

A sophisticated conversational AI system that engages students in Socratic dialogue, teaching critical thinking through guided discovery rather than direct instruction.

## 🌟 Overview

This system implements the Socratic method—a form of cooperative argumentative dialogue that stimulates critical thinking through questioning. The AI tutor never provides direct answers but instead guides students to discover understanding through carefully crafted questions.

### Key Features

- **🎯 Context-Aware Socratic Questioning**: Generates probing questions specific to student statements
- **🧠 Real-Time Reasoning Analysis**: Maps argument structure and identifies intervention points
- **🔍 Logical Fallacy Detection**: Identifies and helps students understand reasoning errors
- **📊 Comprehensive Feedback**: Detailed summary of reasoning evolution and growth areas
- **💬 Modern Chat Interface**: Professional, responsive UI with real-time dialogue
- **🎨 Multiple Topics**: Pre-configured complex topics (justice, free will, truth, AI ethics, etc.)

## 🏗️ Architecture

### Backend (Python + Flask)

```
├── app.py                      # Main Flask application & API endpoints
├── socratic_engine.py          # LLM-based Socratic questioning engine
├── reasoning_trace.py          # Argument mapping & analysis system
├── fallacy_detector.py         # Logical fallacy detection
└── config.py                   # Configuration management
```

### Frontend (HTML + CSS + JavaScript)

```
└── static/
    ├── index.html              # Main application structure
    ├── styles.css              # Professional, modern styling
    └── app.js                  # Client-side logic & API integration
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Modern web browser

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd socratic-dialogue-tutor
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

5. **Run the application**
```bash
python app.py
```

6. **Open in browser**
```
http://localhost:5000
```

## 📖 How It Works

### 1. Reasoning Trace System

The `ReasoningTrace` class maps the student's argument structure in real-time:

- **Assumption Extraction**: Identifies unstated assumptions in student statements
- **Contradiction Detection**: Flags inconsistencies with previous statements
- **Depth Assessment**: Evaluates reasoning complexity (surface/moderate/deep)
- **Intervention Points**: Identifies optimal moments for tutor questions

### 2. Fallacy Detection

The `FallacyDetector` identifies 14+ logical fallacies including:

- Ad hominem attacks
- Straw man arguments
- False dichotomies
- Appeal to nature/tradition/authority
- Hasty generalizations
- Circular reasoning
- And more...

### 3. Socratic Engine

The `SocraticEngine` uses GPT-4 to:

1. **Generate Opening Questions**: Accessible yet thought-provoking entry points
2. **Analyze Responses**: Deep contextual understanding of student reasoning
3. **Craft Probing Questions**: Specific to the student's statements
4. **Provide Feedback**: Comprehensive summaries of reasoning evolution

### 4. Question Generation Strategy

The AI follows these principles:

- ✅ Ask ONE focused question at a time
- ✅ Target unstated assumptions
- ✅ Expose logical inconsistencies
- ✅ Request clarification on vague terms
- ✅ Explore counterexamples
- ✅ Push for deeper justification
- ❌ NEVER give direct answers

## 🎯 Available Topics

1. **What is Justice?** - Explore fairness, equality, and moral equity
2. **Do We Have Free Will?** - Examine determinism and choice
3. **What is Truth?** - Investigate objective vs subjective truth
4. **Is AI Ethical?** - Debate AI ethics and automation
5. **What are Human Rights?** - Question foundations of rights
6. **What is Consciousness?** - Explore subjective experience

Each topic includes:
- Pre-modeled key concepts
- Common logical fallacies
- Probing areas for exploration
- Difficulty levels

## 🔧 Configuration

Edit `config.py` or set environment variables:

```python
# API Configuration
OPENAI_API_KEY=your_key_here

# Model Settings
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.7
MAX_TOKENS=500

# Server Settings
PORT=5000
FLASK_ENV=development
```

## 📊 API Endpoints

### Get Topics
```http
GET /api/topics
```

### Start Session
```http
POST /api/session/start
Content-Type: application/json

{
  "topic_id": "justice"
}
```

### Send Message
```http
POST /api/session/{session_id}/respond
Content-Type: application/json

{
  "message": "Student response here..."
}
```

### Get Summary
```http
GET /api/session/{session_id}/summary
```

## 💡 Usage Tips

### For Students

1. **Think Deeply**: Take time to reflect before responding
2. **Be Honest**: Express your actual reasoning, not what you think is "correct"
3. **Embrace Contradictions**: They're opportunities for growth
4. **Question Yourself**: Try to identify your own assumptions
5. **Be Open**: Allow your thinking to evolve

### For Developers

1. **Extend Topics**: Add new topics in `socratic_engine.py`
2. **Customize Fallacies**: Modify patterns in `fallacy_detector.py`
3. **Adjust Depth**: Tune depth assessment in `reasoning_trace.py`
4. **Enhance UI**: Modern CSS framework makes customization easy
5. **Add Analytics**: Session data is structured for analysis

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-Time Updates**: Instant message delivery and stats
- **Progress Tracking**: Live metrics on reasoning depth
- **Professional Styling**: Modern, clean interface
- **Accessibility**: Keyboard shortcuts and clear visual hierarchy

## 🧪 Technical Highlights

### Pedagogical Effectiveness

- **Guided Discovery**: Questions lead to self-discovery
- **Argument Deconstruction**: Real-time analysis of reasoning
- **Encouraging Tone**: Constructive feedback focused on growth
- **Evolution Tracking**: Shows how thinking develops

### Innovation

- **LLM for Questions, Not Answers**: Novel use of language models
- **Multi-Layer Analysis**: Combines pattern matching + LLM understanding
- **Context Preservation**: Entire dialogue informs each question
- **Adaptive Difficulty**: Questions adjust to student's level

## 🔐 Security Notes

- API keys stored in `.env` (never commit!)
- CORS configured for development
- Input validation on all endpoints
- Session timeout management
- Rate limiting recommended for production

## 📈 Future Enhancements

- [ ] Multi-language support
- [ ] Voice interaction
- [ ] Student progress tracking across sessions
- [ ] Custom topic creation
- [ ] Collaborative dialogues
- [ ] Mobile native apps
- [ ] Advanced analytics dashboard
- [ ] Integration with LMS platforms

## 🤝 Contributing

This is a demonstration project showcasing advanced AI dialogue systems. Key areas for contribution:

1. **New Topics**: Add more complex, open-ended topics
2. **Fallacy Patterns**: Improve detection accuracy
3. **UI/UX**: Enhance the user experience
4. **Pedagogical Research**: Validate effectiveness
5. **Performance**: Optimize response times

## 📝 License

This project is provided as-is for educational and demonstration purposes.

## 🙏 Acknowledgments

- Built with OpenAI's GPT-4
- Inspired by classical Socratic method
- Designed for critical thinking education

## 📧 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Built with ❤️ for better critical thinking education**
