from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn
import os
from dotenv import load_dotenv
import json
import asyncio
from datetime import datetime

from socratic_tutor import SocraticTutor
from topic_models import TopicManager
from reasoning_trace import ReasoningTrace
from feedback_system import FeedbackSystem

# Load environment variables
load_dotenv()

app = FastAPI(title="AI-Powered Socratic Dialogue Tutor", version="1.0.0")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

# Initialize core components
topic_manager = TopicManager()
reasoning_trace = ReasoningTrace()
feedback_system = FeedbackSystem()

# Global tutor instance (in production, use proper session management)
tutor_sessions = {}

class DialogueRequest(BaseModel):
    topic: str
    student_response: str
    session_id: Optional[str] = None

class DialogueResponse(BaseModel):
    question: str
    session_id: str
    reasoning_trace: Dict[str, Any]
    fallacies_detected: List[str]
    encouragement_level: str

class TopicListResponse(BaseModel):
    topics: List[Dict[str, Any]]

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Serve the main application page"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/topics", response_model=TopicListResponse)
async def get_topics():
    """Get available topics for Socratic dialogue"""
    topics = topic_manager.get_available_topics()
    return TopicListResponse(topics=topics)

@app.post("/api/dialogue/start")
async def start_dialogue(request: DialogueRequest):
    """Start a new Socratic dialogue session"""
    try:
        session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{hash(request.topic) % 10000}"
        
        # Initialize tutor for the topic
        tutor = SocraticTutor(topic=request.topic)
        tutor_sessions[session_id] = tutor
        
        # Get initial question
        initial_question = tutor.get_initial_question()
        
        return {
            "session_id": session_id,
            "question": initial_question,
            "topic": request.topic,
            "message": "Dialogue started. Please share your initial thoughts on the topic."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start dialogue: {str(e)}")

@app.post("/api/dialogue/continue", response_model=DialogueResponse)
async def continue_dialogue(request: DialogueRequest):
    """Continue the Socratic dialogue with student response"""
    try:
        if not request.session_id or request.session_id not in tutor_sessions:
            raise HTTPException(status_code=404, detail="Session not found")
        
        tutor = tutor_sessions[request.session_id]
        
        # Process student response and generate next question
        response_data = await tutor.process_student_response(
            student_response=request.student_response,
            reasoning_trace=reasoning_trace
        )
        
        return DialogueResponse(
            question=response_data["question"],
            session_id=request.session_id,
            reasoning_trace=response_data["reasoning_trace"],
            fallacies_detected=response_data["fallacies_detected"],
            encouragement_level=response_data["encouragement_level"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process dialogue: {str(e)}")

@app.get("/api/dialogue/{session_id}/feedback")
async def get_dialogue_feedback(session_id: str):
    """Get comprehensive feedback for a completed dialogue"""
    try:
        if session_id not in tutor_sessions:
            raise HTTPException(status_code=404, detail="Session not found")
        
        tutor = tutor_sessions[session_id]
        feedback = feedback_system.generate_feedback(tutor.get_dialogue_history())
        
        return feedback
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate feedback: {str(e)}")

@app.delete("/api/dialogue/{session_id}")
async def end_dialogue(session_id: str):
    """End a dialogue session"""
    if session_id in tutor_sessions:
        del tutor_sessions[session_id]
        return {"message": "Dialogue session ended"}
    else:
        raise HTTPException(status_code=404, detail="Session not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)