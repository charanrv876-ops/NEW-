# AI-Powered Socratic Dialogue Tutor

A sophisticated conversational AI system that engages students in Socratic dialogue to develop critical thinking skills. Instead of providing direct answers, the AI guides students to discover insights through thoughtful questioning, identifying logical fallacies, and encouraging deeper reasoning.

## 🌟 Features

### Core Functionality
- **Socratic Questioning**: AI generates context-aware, open-ended questions that challenge student thinking
- **Real-time Reasoning Analysis**: Tracks student arguments and identifies intervention points
- **Fallacy Detection**: Identifies common logical fallacies and reasoning errors
- **Adaptive Feedback**: Provides personalized feedback based on dialogue progression
- **Topic Modeling**: Pre-configured complex topics with associated misconceptions and fallacies

### Advanced Capabilities
- **Reasoning Trace Visualization**: Real-time mapping of argument structure and assumptions
- **Intervention Point Identification**: Pinpoints specific areas where deeper thinking is needed
- **Encouragement Management**: Maintains constructive tone while challenging thinking
- **Comprehensive Feedback**: End-of-session analysis with strengths, improvements, and recommendations

## 🎯 Supported Topics

1. **Justice and Ethics** - Distributive justice, procedural fairness, moral desert
2. **Free Will and Determinism** - Human freedom, moral responsibility, consciousness
3. **Truth and Knowledge** - Epistemology, skepticism, evidence, belief justification
4. **Moral Responsibility** - Blame, praise, excuses, mitigating factors
5. **The Nature of Reality** - Metaphysics, ontology, appearance vs. reality
6. **Political Authority** - Legitimacy, consent, civil disobedience, state power

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd socratic-tutor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

4. **Run the application**
   ```bash
   python run.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000`

## 🏗️ Architecture

### Backend (FastAPI)
- **`main.py`**: FastAPI application with REST API endpoints
- **`socratic_tutor.py`**: Core tutoring logic and question generation
- **`topic_models.py`**: Topic data management and fallacy modeling
- **`reasoning_trace.py`**: Argument analysis and intervention tracking
- **`feedback_system.py`**: Comprehensive feedback generation

### Frontend (HTML/CSS/JavaScript)
- **Modern UI**: Responsive design with professional styling
- **Real-time Interaction**: Dynamic dialogue interface
- **Reasoning Visualization**: Live tracking of argument development
- **Feedback Dashboard**: Comprehensive session analysis

## 🔧 API Endpoints

### Topics
- `GET /api/topics` - Get available topics
- `GET /api/topics/search?q=query` - Search topics

### Dialogue
- `POST /api/dialogue/start` - Start new dialogue session
- `POST /api/dialogue/continue` - Continue dialogue with student response
- `GET /api/dialogue/{session_id}/feedback` - Get session feedback
- `DELETE /api/dialogue/{session_id}` - End dialogue session

## 🧠 How It Works

### 1. Topic Selection
Students choose from pre-configured complex topics, each with:
- Key concepts and common misconceptions
- Typical logical fallacies
- Difficulty levels and related topics

### 2. Socratic Dialogue
The AI engages students through:
- **Initial Question**: Broad, open-ended question to gauge understanding
- **Probing Questions**: Context-aware follow-ups that challenge assumptions
- **Fallacy Detection**: Real-time identification of reasoning errors
- **Assumption Exploration**: Gentle guidance to make implicit assumptions explicit

### 3. Reasoning Analysis
The system tracks:
- **Argument Structure**: Claims, evidence, and conclusions
- **Assumption Chain**: Unstated premises and beliefs
- **Fallacy Patterns**: Recurring logical errors
- **Contradiction Detection**: Inconsistent statements

### 4. Intervention Strategy
The AI identifies optimal intervention points:
- **Assumption Challenges**: "What makes you think that...?"
- **Evidence Requests**: "What evidence supports this claim?"
- **Alternative Perspectives**: "How might someone else see this?"
- **Consequence Exploration**: "What would follow from this?"

### 5. Comprehensive Feedback
End-of-session analysis includes:
- **Strengths**: Areas of strong reasoning and engagement
- **Improvement Areas**: Specific skills to develop
- **Recommendations**: Concrete next steps for growth
- **Resources**: Suggested readings and exercises

## 🎨 User Interface

### Topic Selection Phase
- Grid layout of available topics
- Search functionality
- Difficulty indicators
- Key concept previews

### Dialogue Phase
- Clean chat interface
- Real-time reasoning trace panel
- Intervention point notifications
- Encouragement level indicators

### Feedback Phase
- Comprehensive session summary
- Visual progress indicators
- Actionable recommendations
- Resource suggestions

## 🔬 Technical Implementation

### AI Integration
- **OpenAI GPT-4**: For sophisticated question generation and analysis
- **Context Management**: Maintains conversation history and reasoning state
- **Prompt Engineering**: Carefully crafted prompts for Socratic methodology

### Reasoning Analysis
- **Natural Language Processing**: Text analysis for argument extraction
- **Pattern Recognition**: Fallacy and assumption detection
- **Graph-based Modeling**: Argument structure visualization

### Performance Optimization
- **Async Processing**: Non-blocking API calls
- **Caching**: Topic data and common responses
- **Error Handling**: Graceful degradation and user feedback

## 🎓 Educational Philosophy

This system is built on the principle that critical thinking is best developed through guided discovery rather than direct instruction. The Socratic method, when properly implemented, helps students:

1. **Question Assumptions**: Learn to identify and examine their own beliefs
2. **Develop Evidence-Based Reasoning**: Practice supporting claims with evidence
3. **Consider Multiple Perspectives**: Explore alternative viewpoints
4. **Recognize Logical Fallacies**: Avoid common reasoning errors
5. **Engage in Self-Reflection**: Develop metacognitive awareness

## 🚧 Future Enhancements

- **Multi-language Support**: Expand to other languages
- **Advanced Analytics**: Detailed learning progress tracking
- **Custom Topics**: User-defined topic creation
- **Collaborative Features**: Multi-student dialogue sessions
- **Integration APIs**: Connect with learning management systems

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

We welcome contributions! Please see our contributing guidelines for details on:
- Code style and standards
- Testing requirements
- Documentation expectations
- Pull request process

## 📞 Support

For questions, issues, or feature requests:
- Create an issue on GitHub
- Contact the development team
- Check the documentation wiki

---

**Built with ❤️ for critical thinking education**