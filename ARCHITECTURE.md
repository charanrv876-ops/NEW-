# 🏗️ System Architecture

## Overview

The Socratic Dialogue Tutor is built with a clean separation between frontend and backend, with sophisticated AI-powered reasoning analysis.

## System Components

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │  Welcome   │  │   Topics   │  │  Dialogue  │            │
│  │   Screen   │─▶│   Screen   │─▶│   Screen   │            │
│  └────────────┘  └────────────┘  └────────────┘            │
│                                          │                   │
│                                          ▼                   │
│                                   ┌────────────┐            │
│                                   │  Summary   │            │
│                                   │   Screen   │            │
│                                   └────────────┘            │
└──────────────────────│───────────────────────────────────────┘
                       │
                       │ REST API
                       │
┌──────────────────────▼───────────────────────────────────────┐
│                      Flask Backend                           │
│                                                               │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                    API Routes                           │ │
│  │  /api/topics | /api/session/start | /api/respond      │ │
│  └─────────────────────┬──────────────────────────────────┘ │
│                        │                                     │
│  ┌─────────────────────▼──────────────────────────────────┐ │
│  │              Socratic Engine                           │ │
│  │  • Question Generation                                 │ │
│  │  • Response Analysis                                   │ │
│  │  • Summary Generation                                  │ │
│  └─────────────────────┬──────────────────────────────────┘ │
│                        │                                     │
│         ┌──────────────┼──────────────┐                     │
│         │              │              │                     │
│  ┌──────▼──────┐ ┌────▼─────┐ ┌─────▼────────┐            │
│  │  Reasoning  │ │ Fallacy  │ │   OpenAI     │            │
│  │   Trace     │ │ Detector │ │   GPT-4      │            │
│  └─────────────┘ └──────────┘ └──────────────┘            │
└───────────────────────────────────────────────────────────────┘
```

## Core Modules

### 1. Frontend (`static/`)

#### `index.html`
- **Purpose**: Main application structure
- **Screens**: Welcome, Topics, Dialogue, Summary
- **Features**: 
  - Responsive grid layouts
  - Modal dialogs
  - Chat interface
  - Real-time statistics display

#### `styles.css`
- **Design System**: CSS custom properties for theming
- **Layout**: CSS Grid and Flexbox
- **Responsive**: Mobile-first approach
- **Animations**: Smooth transitions and loading states
- **Components**: Modular, reusable component styles

#### `app.js`
- **State Management**: Simple client-side state
- **API Integration**: Fetch-based async communication
- **Event Handling**: User interactions and keyboard shortcuts
- **UI Updates**: Dynamic rendering of messages and stats

### 2. Backend (`*.py`)

#### `app.py` - Flask Application
```python
Routes:
- GET  /api/topics              # List available topics
- POST /api/session/start       # Initialize dialogue session
- POST /api/session/:id/respond # Process student message
- GET  /api/session/:id/summary # Generate feedback summary
- GET  /api/session/:id/history # Get dialogue history
```

**Session Management**:
- In-memory storage (production should use Redis/DB)
- Session includes: reasoning trace, dialogue history, metadata

#### `socratic_engine.py` - Core AI Logic

**Key Methods**:

```python
generate_opening_question(topic_id)
  └─▶ Creates engaging, open-ended entry question

generate_response(topic_id, history, analysis, fallacies, turn_count)
  ├─▶ Analyzes conversation context
  ├─▶ Considers reasoning analysis
  ├─▶ Incorporates fallacy detection
  └─▶ Generates Socratic question

generate_summary(history, reasoning_trace, topic_id)
  ├─▶ Analyzes argument evolution
  ├─▶ Identifies strengths and weaknesses
  └─▶ Provides growth recommendations
```

**Topic Knowledge Base**:
- Key concepts for each topic
- Common fallacies to watch for
- Strategic probing areas
- Difficulty assessment

#### `reasoning_trace.py` - Argument Analysis

**Core Functionality**:

```python
analyze_statement(statement)
  ├─▶ identify_reasoning_type()    # Deductive, inductive, etc.
  ├─▶ extract_assumptions()        # Unstated premises
  ├─▶ check_contradictions()       # Compare with history
  ├─▶ assess_depth()               # Surface/moderate/deep
  └─▶ identify_intervention_points()
```

**Reasoning Types Detected**:
- Deductive reasoning
- Inductive reasoning
- Analogical reasoning
- Normative reasoning
- Definitional claims
- Appeals to authority

**Depth Assessment Criteria**:
- Questions own position
- Acknowledges complexity
- Considers counterarguments
- Examines implications
- Seeks definitions
- Explores assumptions

#### `fallacy_detector.py` - Logic Error Detection

**Fallacies Detected** (14+ types):

1. **Ad Hominem**: Attacking person, not argument
2. **Straw Man**: Misrepresenting opponent's position
3. **False Dichotomy**: Only two options presented
4. **Appeal to Nature**: Natural = good
5. **Appeal to Tradition**: Traditional = correct
6. **Appeal to Popularity**: Popular = true
7. **Appeal to Emotion**: Emotions replace logic
8. **Slippery Slope**: One step leads to extremes
9. **Hasty Generalization**: Broad claims from limited data
10. **Circular Reasoning**: Conclusion in premise
11. **False Cause**: Correlation = causation
12. **Appeal to Ignorance**: Not proven false = true
13. **Red Herring**: Irrelevant distraction
14. **Appeal to Authority**: Trust authority without examination

**Detection Method**:
- Regex pattern matching
- Keyword identification
- Context validation (reduces false positives)
- Educational notes for each fallacy

## Data Flow

### Starting a Session

```
User selects topic
    │
    ▼
Frontend → POST /api/session/start
    │
    ▼
Backend creates session
    ├─▶ Initialize ReasoningTrace
    ├─▶ Initialize FallacyDetector
    └─▶ Generate opening question (via LLM)
    │
    ▼
Return session_id + opening message
    │
    ▼
Display in chat interface
```

### Processing Student Response

```
Student types message
    │
    ▼
Frontend → POST /api/session/:id/respond
    │
    ▼
Backend receives message
    ├─▶ ReasoningTrace.analyze_statement()
    │   ├─▶ Extract assumptions
    │   ├─▶ Detect contradictions
    │   └─▶ Assess depth
    │
    ├─▶ FallacyDetector.detect()
    │   └─▶ Identify logical errors
    │
    └─▶ SocraticEngine.generate_response()
        ├─▶ Build conversation context
        ├─▶ Prepare analysis context
        ├─▶ Call GPT-4 with Socratic prompt
        └─▶ Return targeted question
    │
    ▼
Update session state
Return question + insights
    │
    ▼
Display tutor response
Update statistics
```

### Generating Summary

```
User ends dialogue
    │
    ▼
Frontend → GET /api/session/:id/summary
    │
    ▼
Backend analyzes full session
    ├─▶ Extract student statements
    ├─▶ Get reasoning evolution from trace
    ├─▶ Compile dialogue context
    │
    └─▶ SocraticEngine.generate_summary()
        ├─▶ Analyze argument evolution
        ├─▶ Identify strengths
        ├─▶ Note logical issues
        ├─▶ List assumptions
        ├─▶ Suggest growth areas
        └─▶ Recommend next steps
    │
    ▼
Return comprehensive feedback
    │
    ▼
Display formatted summary
```

## LLM Integration

### Prompt Engineering

**System Prompt** (Socratic Tutor):
```
You are a Socratic tutor. Your role is to guide students to 
discover answers through questioning, never by giving direct 
answers. You ask probing, open-ended questions that challenge 
assumptions and expose contradictions.
```

**Key Constraints**:
- ONE question at a time
- Never provide information
- Be specific to student's words
- Maintain encouraging tone
- Target assumptions and contradictions

### Context Management

**Conversation Context**:
- Last 6 messages for immediate context
- Full history available for summary
- Reasoning analysis included in each query
- Fallacy detection informs question strategy

**Token Optimization**:
- Structured JSON responses
- Concise analysis summaries
- Focused context windows
- Max tokens: 200-1000 depending on task

## Scalability Considerations

### Current Implementation (MVP)
- ✅ In-memory session storage
- ✅ Synchronous API calls
- ✅ Single-server deployment

### Production Recommendations
- 🔄 Redis for session management
- 🔄 Async LLM calls (celery/rq)
- 🔄 Database for persistence
- 🔄 Load balancing
- 🔄 Rate limiting
- 🔄 Caching layer
- 🔄 WebSocket for real-time updates

## Security

### Current Measures
- Environment variable configuration
- CORS configuration
- Input validation
- Session timeout

### Production Additions Needed
- Authentication system
- Rate limiting per user
- API key rotation
- Request validation middleware
- XSS protection
- CSRF tokens
- Content security policy

## Performance

### Response Times
- Topic loading: < 100ms
- Session start: 2-4s (LLM call)
- Message response: 3-6s (LLM + analysis)
- Summary generation: 5-10s (comprehensive LLM)

### Optimization Opportunities
1. **Cache opening questions** per topic
2. **Parallel processing** of analysis and LLM
3. **Stream LLM responses** for perceived speed
4. **Pre-compute** common fallacy patterns
5. **Database indexing** for session retrieval

## Testing Strategy

### Unit Tests Needed
- Reasoning trace analysis
- Fallacy detection patterns
- API endpoint responses
- Frontend state management

### Integration Tests Needed
- End-to-end dialogue flow
- LLM integration
- Session management
- Error handling

### User Testing
- Pedagogical effectiveness
- Question quality
- User engagement
- Learning outcomes

## Extensibility

### Adding New Topics
1. Add topic metadata to `socratic_engine.py`
2. Define key concepts
3. List common fallacies
4. Specify probing areas
5. Update frontend topics list

### Adding New Fallacies
1. Define pattern in `fallacy_detector.py`
2. Add regex patterns
3. Set keywords
4. Write educational note
5. Implement validation logic

### Custom Analysis
1. Extend `ReasoningTrace` methods
2. Add new assessment criteria
3. Update intervention point logic
4. Modify summary generation

## Deployment

### Development
```bash
python app.py
```

### Production (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Future)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

---

**Note**: This architecture prioritizes clarity, maintainability, and pedagogical effectiveness over premature optimization.
