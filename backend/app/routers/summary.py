from __future__ import annotations

from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..models.schemas import DialogueSummaryResponse, ChatTurn
from ..core.config import settings
from ..services.llm import LLMClient

router = APIRouter()
llm = LLMClient()


class SummaryRequest(BaseModel):
    session_id: str
    topic: str | None = None
    history: List[ChatTurn]


@router.post("/summary", response_model=DialogueSummaryResponse)
async def dialogue_summary(payload: SummaryRequest) -> DialogueSummaryResponse:
    if not payload.history:
        raise HTTPException(status_code=400, detail="history is required for summary")

    topic = payload.topic or settings.default_topic

    # Use the LLM to craft constructive highlights & growth areas without giving answers
    messages = [
        {
            "role": "system",
            "content": (
                "You are a Socratic tutor summarizer. Do not give answers. "
                "Summarize the student's argument evolution: list 3-5 highlights of improved reasoning, "
                "3-5 growth areas focusing on logic, and 3 concise recommendations for next steps. "
                "Stay constructive, specific, and encouraging. Topic: " + topic
            ),
        },
        {"role": "user", "content": "\n\n".join(f"{t.role}: {t.content}" for t in payload.history)},
    ]

    if llm.client is None:
        # Fallback heuristics
        highlights = [
            "Clarified at least one key term",
            "Considered possible counterexamples",
            "Separated claims from supporting reasons",
        ]
        growth = [
            "Make assumptions explicit before concluding",
            "Define normative terms more precisely",
            "Seek independent evidence beyond intuition",
        ]
        recs = [
            "Write your current definition and test it on two tricky cases",
            "List your main assumptions and how you could check them",
            "Try steel-manning an opposing viewpoint and see if your view adjusts",
        ]
    else:
        resp = await llm.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.4,
            max_tokens=280,
        )
        text = resp.choices[0].message.content
        # Simple parsing by bullets
        highlights, growth, recs = _parse_summary_bullets(text)

    return DialogueSummaryResponse(
        session_id=payload.session_id,
        topic=topic,
        highlights=highlights,
        growth_areas=growth,
        recommendations=recs,
    )


def _parse_summary_bullets(text: str):
    # Very forgiving parse: split lines, group first 3-5 for each heading if present
    lines = [l.strip("- •* ") for l in text.splitlines() if l.strip()]
    # naive split into thirds
    n = len(lines)
    if n < 9:
        # pad
        lines += [""] * (9 - n)
    return lines[:4], lines[4:8], lines[8:11]
