from __future__ import annotations

from typing import List, Optional, Literal
from pydantic import BaseModel, Field


Role = Literal["student", "tutor"]


class ChatTurn(BaseModel):
    role: Role
    content: str


class Intervention(BaseModel):
    type: str
    description: str
    evidence: Optional[str] = None
    severity: Literal["low", "medium", "high"] = "low"


class TraceNode(BaseModel):
    claims: List[str] = Field(default_factory=list)
    premises: List[str] = Field(default_factory=list)
    conclusions: List[str] = Field(default_factory=list)
    unstated_assumptions: List[str] = Field(default_factory=list)
    contradictions: List[str] = Field(default_factory=list)
    ambiguities: List[str] = Field(default_factory=list)


class StudentTurnRequest(BaseModel):
    session_id: Optional[str] = None
    topic: Optional[str] = None
    student_message: str
    history: Optional[List[ChatTurn]] = None


class TutorTurnResponse(BaseModel):
    session_id: str
    tutor_question: str
    interventions: List[Intervention]
    trace: TraceNode


class DialogueSummaryResponse(BaseModel):
    session_id: str
    topic: str
    highlights: List[str]
    growth_areas: List[str]
    recommendations: List[str]
