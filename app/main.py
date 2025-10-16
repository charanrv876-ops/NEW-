"""
AI-Powered Socratic Dialogue Tutor
Main FastAPI application for the Socratic method learning system
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import json
import os
from datetime import datetime

from .core.reasoning_engine import ReasoningEngine
from .core.socratic_tutor import SocraticTutor
from .core.feedback_system import FeedbackSystem
from .models.dialogue_models import DialogueRequest, DialogueResponse, FeedbackRequest

app = FastAPI(
    title="AI-Powered Socratic Dialogue Tutor",
    description="An AI system that guides students through critical thinking using the Socratic method",
    version="1.0.0"
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Initialize core components
reasoning_engine = ReasoningEngine()
socratic_tutor = SocraticTutor(reasoning_engine)
feedback_system = FeedbackSystem()

# In-memory storage for dialogue sessions (in production, use a database)
dialogue_sessions: Dict[str, Dict[str, Any]] = {}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main application page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/start-dialogue", response_model=DialogueResponse)
async def start_dialogue(request: DialogueRequest):
    """Start a new Socratic dialogue session"""
    try:
        session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
        
        # Initialize dialogue session
        dialogue_sessions[session_id] = {
            "topic": request.topic,
            "messages": [],
            "reasoning_trace": [],
            "student_profile": {
                "assumptions": [],
                "contradictions": [],
                "logical_patterns": [],
                "growth_areas": []
            },
            "created_at": datetime.now().isoformat()
        }
        
        # Generate opening question
        opening_response = await socratic_tutor.generate_opening_question(request.topic)
        
        # Store the opening exchange
        dialogue_sessions[session_id]["messages"].append({
            "role": "tutor",
            "content": opening_response["message"],
            "timestamp": datetime.now().isoformat(),
            "reasoning": opening_response["reasoning"]
        })
        
        return DialogueResponse(
            session_id=session_id,
            message=opening_response["message"],
            reasoning_insight=opening_response["reasoning"],
            suggestions=opening_response.get("suggestions", [])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error starting dialogue: {str(e)}")


@app.post("/api/continue-dialogue", response_model=DialogueResponse)
async def continue_dialogue(request: DialogueRequest):
    """Continue an existing Socratic dialogue"""
    try:
        if request.session_id not in dialogue_sessions:
            raise HTTPException(status_code=404, detail="Dialogue session not found")
        
        session = dialogue_sessions[request.session_id]
        
        # Add student message to session
        session["messages"].append({
            "role": "student",
            "content": request.message,
            "timestamp": datetime.now().isoformat()
        })
        
        # Analyze student's response and generate tutor response
        analysis = await reasoning_engine.analyze_student_response(
            request.message,
            session["messages"],
            session["reasoning_trace"]
        )
        
        # Update reasoning trace
        session["reasoning_trace"].append(analysis["trace_entry"])
        
        # Update student profile
        session["student_profile"]["assumptions"].extend(analysis.get("assumptions", []))
        session["student_profile"]["contradictions"].extend(analysis.get("contradictions", []))
        session["student_profile"]["logical_patterns"].extend(analysis.get("patterns", []))
        
        # Generate Socratic response
        tutor_response = await socratic_tutor.generate_response(
            request.message,
            session["messages"],
            analysis,
            session["student_profile"]
        )
        
        # Add tutor response to session
        session["messages"].append({
            "role": "tutor",
            "content": tutor_response["message"],
            "timestamp": datetime.now().isoformat(),
            "reasoning": tutor_response["reasoning"],
            "intervention_type": tutor_response.get("intervention_type")
        })
        
        return DialogueResponse(
            session_id=request.session_id,
            message=tutor_response["message"],
            reasoning_insight=tutor_response["reasoning"],
            suggestions=tutor_response.get("suggestions", []),
            detected_fallacies=analysis.get("fallacies", []),
            argument_structure=analysis.get("argument_structure")
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error continuing dialogue: {str(e)}")


@app.post("/api/get-feedback")
async def get_feedback(request: FeedbackRequest):
    """Generate comprehensive feedback for the dialogue session"""
    try:
        if request.session_id not in dialogue_sessions:
            raise HTTPException(status_code=404, detail="Dialogue session not found")
        
        session = dialogue_sessions[request.session_id]
        
        feedback = await feedback_system.generate_comprehensive_feedback(
            session["messages"],
            session["reasoning_trace"],
            session["student_profile"],
            session["topic"]
        )
        
        return feedback
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating feedback: {str(e)}")


@app.get("/api/topics")
async def get_available_topics():
    """Get list of available dialogue topics"""
    topics = [
        {
            "id": "justice",
            "title": "What is Justice?",
            "description": "Explore the nature of justice, fairness, and moral reasoning",
            "difficulty": "Advanced",
            "estimated_time": "30-45 minutes"
        },
        {
            "id": "free_will",
            "title": "Do We Have Free Will?",
            "description": "Examine determinism, choice, and moral responsibility",
            "difficulty": "Advanced",
            "estimated_time": "25-40 minutes"
        },
        {
            "id": "truth",
            "title": "What is Truth?",
            "description": "Investigate the nature of truth, knowledge, and belief",
            "difficulty": "Intermediate",
            "estimated_time": "20-35 minutes"
        },
        {
            "id": "ethics_ai",
            "title": "AI Ethics and Responsibility",
            "description": "Explore ethical considerations in artificial intelligence",
            "difficulty": "Advanced",
            "estimated_time": "35-50 minutes"
        }
    ]
    return {"topics": topics}


@app.get("/api/session/{session_id}")
async def get_session_details(session_id: str):
    """Get details of a specific dialogue session"""
    if session_id not in dialogue_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = dialogue_sessions[session_id]
    return {
        "session_id": session_id,
        "topic": session["topic"],
        "message_count": len(session["messages"]),
        "created_at": session["created_at"],
        "reasoning_trace_length": len(session["reasoning_trace"])
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)