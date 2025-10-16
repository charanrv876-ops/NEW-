"""
Data models for the Socratic Dialogue Tutor
"""

from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime


class DialogueRequest(BaseModel):
    """Request model for dialogue interactions"""
    session_id: Optional[str] = None
    topic: Optional[str] = None
    message: str
    student_id: Optional[str] = None


class DialogueResponse(BaseModel):
    """Response model for dialogue interactions"""
    session_id: str
    message: str
    reasoning_insight: str
    suggestions: List[str] = []
    detected_fallacies: List[Dict[str, Any]] = []
    argument_structure: Optional[Dict[str, Any]] = None


class FeedbackRequest(BaseModel):
    """Request model for feedback generation"""
    session_id: str


class ReasoningTrace(BaseModel):
    """Model for tracking reasoning progression"""
    timestamp: str
    student_statement: str
    identified_assumptions: List[str]
    logical_structure: Dict[str, Any]
    fallacies_detected: List[Dict[str, str]]
    intervention_points: List[str]
    reasoning_quality_score: float


class StudentProfile(BaseModel):
    """Model for tracking student's reasoning patterns"""
    assumptions: List[str]
    contradictions: List[str]
    logical_patterns: List[str]
    growth_areas: List[str]
    strengths: List[str]
    reasoning_evolution: List[Dict[str, Any]]


class ArgumentStructure(BaseModel):
    """Model for representing argument structure"""
    premises: List[str]
    conclusion: str
    logical_connections: List[Dict[str, str]]
    unstated_assumptions: List[str]
    potential_counterarguments: List[str]


class LogicalFallacy(BaseModel):
    """Model for representing detected logical fallacies"""
    name: str
    description: str
    example_in_context: str
    severity: str  # "low", "medium", "high"
    intervention_suggestion: str


class InterventionStrategy(BaseModel):
    """Model for Socratic intervention strategies"""
    strategy_type: str  # "clarification", "assumption_challenge", "contradiction_exposure", etc.
    trigger_conditions: List[str]
    question_templates: List[str]
    expected_outcomes: List[str]