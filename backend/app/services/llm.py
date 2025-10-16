from __future__ import annotations

import os
from typing import List, Optional

from openai import AsyncOpenAI

from ..models.schemas import ChatTurn


SYSTEM_SSOCRATIC = """
You are a Socratic tutor. You never provide direct answers. You only ask questions that are:
- open-ended, context-aware, specific to the student's last message
- probing for assumptions, contradictions, definitions, scope, evidence, counterexamples
- constructive, empathetic, and encouraging
- avoid yes/no questions unless for targeted clarification
- vary depth and angle: conceptual, definitional, practical consequences, edge cases
""".strip()


def build_messages(topic: str, history: Optional[List[ChatTurn]], student_message: str) -> List[dict]:
    messages: List[dict] = []
    messages.append({"role": "system", "content": SYSTEM_SSOCRATIC + f"\nTopic: {topic}"})
    if history:
        for t in history:
            role = "user" if t.role == "student" else "assistant"
            messages.append({"role": role, "content": t.content})
    # add last student turn explicitly
    messages.append({"role": "user", "content": student_message})
    return messages


class LLMClient:
    def __init__(self, api_key: Optional[str] = None) -> None:
        key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = AsyncOpenAI(api_key=key) if key else None

    async def generate_question(self, topic: str, history: Optional[List[ChatTurn]], student_message: str) -> str:
        # Heuristic fallback when API key missing
        if self.client is None:
            return postprocess_question(heuristic_question_generator(topic, history, student_message))
        messages = build_messages(topic, history, student_message)
        resp = await self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=180,
        )
        return postprocess_question(resp.choices[0].message.content.strip())


def heuristic_question_generator(topic: str, history: Optional[List[ChatTurn]], student_message: str) -> str:
    last = student_message.lower()
    # Very simple heuristic variety
    if any(k in last for k in ["because", "therefore", "hence", "thus"]):
        return "What assumption connects your reason to your conclusion, and is it warranted?"
    if "always" in last or "never" in last:
        return "Can you think of a counterexample where that generalization might not hold?"
    if "should" in last:
        return "What principle justifies that 'should', and are there competing principles?"
    if "definition" in last or "means" in last or "is when" in last:
        return "How precise is your definition, and what cases challenge it?"
    if "feel" in last or "believe" in last:
        return "What evidence or reasons support this belief beyond intuition?"
    return f"When considering '{topic}', what key assumption underlies your view, and how could it be tested?"


def postprocess_question(text: str) -> str:
    """Normalize tutor output to a single constructive question.

    - Trim excessive preambles
    - Ensure it ends with a question
    - Keep it concise
    """
    s = text.strip()
    # take first line if multiple
    if "\n" in s:
        s = s.splitlines()[0].strip()
    # Soft length cap
    if len(s) > 220:
        s = s[:210].rstrip() + "?"
    # Ensure a question mark
    if not s.endswith("?"):
        if s.endswith("."):
            s = s[:-1]
        s = s + "?"
    return s
