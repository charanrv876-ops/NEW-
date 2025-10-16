from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

from .services.reasoning import ReasoningEngine, DialogueTurn, DialogueSummary
from .services.llm import LLMService

app = FastAPI(title="Socratic Dialogue Tutor", version="0.1.0")

# CORS setup (adjust origins in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class StartSessionRequest(BaseModel):
    topic: str = Field(..., description="Topic for the Socratic dialogue, e.g., 'What is justice?' ")
    student_name: Optional[str] = Field(None, description="Optional student display name")

class TurnRequest(BaseModel):
    session_id: str
    student_utterance: str

class TurnResponse(BaseModel):
    session_id: str
    tutor_question: str
    reasoning_trace: Dict[str, Any]
    fallacies: List[str]

class SummaryResponse(BaseModel):
    session_id: str
    summary: DialogueSummary

# Minimal in-memory store
_sessions: Dict[str, Dict[str, Any]] = {}

reasoning_engine = ReasoningEngine()
llm_service = LLMService()

# Include opening prompt and initial trace so UI can render immediately
class StartSessionResponse(BaseModel):
    session_id: str
    opening_question: str
    reasoning_trace: Dict[str, Any]

@app.post("/api/session/start", response_model=StartSessionResponse)
async def start_session(req: StartSessionRequest):
    from uuid import uuid4
    session_id = str(uuid4())
    _sessions[session_id] = {
        "topic": req.topic,
        "student_name": req.student_name or "Student",
        "turns": [],
    }
    # Seed opening question
    opening = reasoning_engine.generate_opening_question(req.topic)
    _sessions[session_id]["turns"].append(DialogueTurn(
        role="tutor",
        content=opening,
        trace=reasoning_engine.last_trace,
        fallacies=[]
    ))
    return StartSessionResponse(
        session_id=session_id,
        opening_question=opening,
        reasoning_trace=reasoning_engine.last_trace,
    )

@app.post("/api/turn", response_model=TurnResponse)
async def turn(req: TurnRequest):
    session = _sessions.get(req.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    # Record student turn
    student_turn = DialogueTurn(role="student", content=req.student_utterance)
    session["turns"].append(student_turn)

    # Analyze and ask next question
    analysis = reasoning_engine.analyze_student_utterance(
        topic=session["topic"],
        utterance=req.student_utterance,
        history=session["turns"]
    )

    tutor_question = await llm_service.generate_question(
        topic=session["topic"],
        student_utterance=req.student_utterance,
        reasoning_trace=analysis["trace"],
        constraints={"avoid_answers": True, "tone": "constructive"}
    )

    tutor_turn = DialogueTurn(
        role="tutor",
        content=tutor_question,
        trace=analysis["trace"],
        fallacies=analysis["fallacies"],
    )
    session["turns"].append(tutor_turn)

    return TurnResponse(
        session_id=req.session_id,
        tutor_question=tutor_question,
        reasoning_trace=analysis["trace"],
        fallacies=analysis["fallacies"],
    )

@app.get("/api/summary/{session_id}", response_model=SummaryResponse)
async def summary(session_id: str):
    session = _sessions.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    summ = reasoning_engine.summarize_dialogue(session["turns"], topic=session["topic"]) 
    return SummaryResponse(session_id=session_id, summary=summ)

# Static frontend (served from absolute path)
import os
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../frontend"))
if os.path.isdir(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
