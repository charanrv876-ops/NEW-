from __future__ import annotations
from typing import Dict, Any
import os

try:
    from openai import AsyncOpenAI
except Exception:  # optional dependency handling
    AsyncOpenAI = None  # type: ignore

SYSTEM_PROMPT = (
    "You are a Socratic tutor. You never provide direct answers. "
    "You ask concise, open-ended, context-aware questions that reveal assumptions, test definitions, "
    "and invite the student to refine their position. Maintain a constructive, encouraging tone."
)

class LLMService:
    def __init__(self) -> None:
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = AsyncOpenAI(api_key=self.api_key) if (self.api_key and AsyncOpenAI) else None

    async def generate_question(
        self, *, topic: str, student_utterance: str, reasoning_trace: Dict[str, Any], constraints: Dict[str, Any]
    ) -> str:
        # Rule-based fallback first to ensure no hard dependency
        fallback = self._rule_based_question(topic, student_utterance, reasoning_trace)

        if not self.client:
            return fallback

        # Build prompt content
        moves = "\n".join(f"- {m}" for m in reasoning_trace.get("intervention_points", []))
        user_prompt = (
            f"Topic: {topic}\n"
            f"Student: {student_utterance}\n"
            f"Intervention points:\n{moves}\n\n"
            "Ask ONE short question (max 50 words), avoid giving an answer, "
            "and prefer probing for definitions, assumptions, counterexamples, or implications."
        )
        try:
            resp = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.7,
                max_tokens=128,
            )
            content = resp.choices[0].message.content.strip() if resp.choices else fallback
            # Ensure it's a question and not an answer
            if not content.endswith("?"):
                content = content.rstrip(".") + "?"
            if any(x in content.lower() for x in ["the answer is", "clearly it is"]):
                return fallback
            # Soft length check
            if len(content) > 240:
                return fallback
            return content
        except Exception:
            return fallback

    def _rule_based_question(self, topic: str, student_utterance: str, reasoning_trace: Dict[str, Any]) -> str:
        interventions = reasoning_trace.get("intervention_points", [])
        if interventions:
            hint = interventions[0]
            if "Unstated assumption" in hint:
                return "What reasons support that assumption, and could an informed peer reasonably reject it?"
            if "contradiction" in hint.lower():
                return "How would you reconcile this apparent tension with your earlier claim?"
            if "Possible" in hint:
                return "What specific evidence would strengthen this step in your reasoning?"
        # Default probes
        if any(k in student_utterance.lower() for k in ["always", "never", "everyone", "no one"]):
            return "Can you think of a counterexample that challenges this universal claim?"
        if any(k in student_utterance.lower() for k in ["because", "therefore"]):
            return "What independent reasons support your premise, apart from the conclusion itself?"
        return f"What would count as a strong counterexample to your view of {topic.lower()}?"
