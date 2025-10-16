from __future__ import annotations

import uuid
from fastapi import APIRouter, HTTPException

from ..models.schemas import StudentTurnRequest, TutorTurnResponse
from ..services.llm import LLMClient
from ..services.reasoning import extract_trace, detect_interventions
from ..core.config import settings

router = APIRouter()
llm = LLMClient()


@router.post("/turn", response_model=TutorTurnResponse)
async def student_turn(payload: StudentTurnRequest) -> TutorTurnResponse:
    if not payload.student_message or len(payload.student_message.strip()) == 0:
        raise HTTPException(status_code=400, detail="student_message is required")

    session_id = payload.session_id or str(uuid.uuid4())
    topic = payload.topic or settings.default_topic

    trace = extract_trace(payload.student_message)
    interventions = detect_interventions(payload.student_message)
    tutor_question = await llm.generate_question(topic, payload.history, payload.student_message)

    return TutorTurnResponse(
        session_id=session_id,
        tutor_question=tutor_question,
        interventions=interventions,
        trace=trace,
    )
