from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
import re

# --- Data models ---
@dataclass
class DialogueTurn:
    role: str  # 'student' | 'tutor'
    content: str
    trace: Optional[Dict[str, Any]] = None
    fallacies: List[str] = field(default_factory=list)

@dataclass
class DialogueSummary:
    topic: str
    thesis_evolution: List[str]
    key_interventions: List[str]
    fallacy_patterns: Dict[str, int]
    suggestions: List[str]

# --- Reasoning engine ---
class ReasoningEngine:
    def __init__(self) -> None:
        self.last_trace: Dict[str, Any] = {}

    def generate_opening_question(self, topic: str) -> str:
        self.last_trace = {
            "topic": topic,
            "moves": [
                {"type": "opening", "note": "Invite definition and scope"}
            ],
        }
        return (
            f"To begin, how would you define {topic.lower()} in your own words, "
            "and what do you think makes it distinct from related ideas?"
        )

    def analyze_student_utterance(
        self, *, topic: str, utterance: str, history: List[DialogueTurn]
    ) -> Dict[str, Any]:
        # Extract claims and assumptions
        claims, assumptions = self._extract_claims_and_assumptions(utterance)
        contradictions = self._detect_contradictions(history, utterance)
        fallacies = self._detect_fallacies(utterance)

        # Lightweight argument map for UI visualization extensions
        argument_map = {
            "nodes": [
                {"id": f"claim:{i}", "label": c} for i, c in enumerate(claims)
            ] + [
                {"id": f"assumption:{i}", "label": a} for i, a in enumerate(assumptions)
            ],
            "edges": [
                {"from": f"assumption:{i}", "to": f"claim:{j}", "label": "supports"}
                for i in range(len(assumptions)) for j in range(len(claims))
            ],
        }

        trace = {
            "topic": topic,
            "student_claims": claims,
            "unstated_assumptions": assumptions,
            "contradictions": contradictions,
            "fallacies": fallacies,
            "argument_map": argument_map,
            "intervention_points": self._compute_interventions(claims, assumptions, contradictions, fallacies),
        }
        self.last_trace = trace
        return {"trace": trace, "fallacies": fallacies}

    def summarize_dialogue(self, turns: List[DialogueTurn], topic: str) -> DialogueSummary:
        student_statements = [t.content for t in turns if t.role == "student"]
        tutor_questions = [t.content for t in turns if t.role == "tutor"]

        evolution: List[str] = []
        if student_statements:
            evolution.append(f"Initial position: {self._shorten(student_statements[0])}")
            if len(student_statements) > 1:
                evolution.append(f"Refinements: {self._shorten(student_statements[-1])}")

        key_interventions: List[str] = []
        for t in turns:
            if t.role == "tutor" and t.trace:
                for pt in t.trace.get("intervention_points", [])[:2]:
                    key_interventions.append(pt)

        fallacy_counts: Dict[str, int] = {}
        for t in turns:
            for f in (t.fallacies or []):
                fallacy_counts[f] = fallacy_counts.get(f, 0) + 1

        suggestions = self._generate_suggestions(fallacy_counts)

        return DialogueSummary(
            topic=topic,
            thesis_evolution=evolution,
            key_interventions=key_interventions[:5],
            fallacy_patterns=fallacy_counts,
            suggestions=suggestions,
        )

    # --- Helpers ---
    def _extract_claims_and_assumptions(self, text: str) -> Tuple[List[str], List[str]]:
        sentences = re.split(r"(?<=[.!?])\s+", text.strip())
        claims = [s for s in sentences if any(w in s.lower() for w in ["is", "are", "should", "must", "because"])]
        assumptions = [
            s for s in sentences 
            if any(s.lower().startswith(p) for p in ["obviously", "clearly", "everyone knows", "it is known that"]) 
            or "always" in s.lower() or "never" in s.lower()
        ]
        return claims[:5], assumptions[:3]

    def _detect_contradictions(self, history: List[DialogueTurn], utterance: str) -> List[str]:
        contradictions: List[str] = []
        prev_student = [t.content for t in history if t.role == "student"]
        if not prev_student:
            return contradictions
        last = prev_student[-1].lower()
        now = utterance.lower()
        if ("always" in last and "not always" in now) or ("never" in last and "sometimes" in now):
            contradictions.append("Shift from absolute to qualified claim")
        if ("justice is" in last and "justice is not" in now) or ("ought" in last and "ought not" in now):
            contradictions.append("Direct negation without reconciliation")
        return contradictions[:3]

    def _detect_fallacies(self, text: str) -> List[str]:
        t = text.lower()
        fallacies: List[str] = []
        if any(p in t for p in ["always", "never", "everyone", "no one", "all", "none"]):
            fallacies.append("Hasty generalization")
        if "because" in t and any(p in t for p in ["therefore", "obviously", "clearly"]):
            fallacies.append("Begging the question")
        if any(p in t for p in ["if we allow", "slippery slope", "will lead to chaos"]):
            fallacies.append("Slippery slope")
        if any(p in t for p in ["you just", "you are wrong because you are"]):
            fallacies.append("Ad hominem")
        if any(p in t for p in ["after this", "therefore because of this", "post hoc"]):
            fallacies.append("Post hoc ergo propter hoc")
        if any(p in t for p in ["either or", "only two options", "no middle ground", "with us or against us"]):
            fallacies.append("False dichotomy")
        if any(p in t for p in ["as authority", "experts say", "professor said so", "studies prove beyond doubt"]):
            fallacies.append("Appeal to authority")
        if any(p in t for p in ["they claim x but really y", "so you're saying", "what you really mean is"]):
            fallacies.append("Strawman")
        if any(p in t for p in ["you too", "tu quoque", "you do it as well"]):
            fallacies.append("Tu quoque")
        if any(p in t for p in ["depends on what you mean", "by justice I mean", "in another sense"]):
            # This can be legitimate, but sometimes signals equivocation in naive arguments
            if "because" in t:
                fallacies.append("Equivocation (possible)")
        return fallacies[:4]

    def _compute_interventions(
        self, claims: List[str], assumptions: List[str], contradictions: List[str], fallacies: List[str]
    ) -> List[str]:
        interventions: List[str] = []
        for a in assumptions:
            interventions.append(f"Unstated assumption detected: '{self._shorten(a)}'. Ask for justification.")
        for c in contradictions:
            interventions.append(f"Potential contradiction: {c}. Invite reconciliation.")
        for f in fallacies:
            interventions.append(f"Possible {f}. Probe for evidence or clarification.")
        if not interventions and claims:
            interventions.append("Ask for counterexample or boundary case to test the claim.")
            interventions.append("Request definition precision and necessary/sufficient conditions.")
        return interventions[:6]

    def _generate_suggestions(self, fallacy_counts: Dict[str, int]) -> List[str]:
        suggestions: List[str] = []
        if fallacy_counts.get("Hasty generalization"):
            suggestions.append("Qualify universal claims and offer concrete evidence or counterexamples.")
        if fallacy_counts.get("Begging the question"):
            suggestions.append("Avoid circular reasoning; provide independent support for premises.")
        if fallacy_counts.get("Slippery slope"):
            suggestions.append("Explain causal steps and justify why each step follows.")
        if fallacy_counts.get("Ad hominem"):
            suggestions.append("Focus on arguments rather than the person presenting them.")
        if fallacy_counts.get("Post hoc ergo propter hoc"):
            suggestions.append("Differentiate correlation from causation; consider alternative explanations.")
        if fallacy_counts.get("False dichotomy"):
            suggestions.append("Consider additional alternatives and justify why options are exhaustive.")
        if fallacy_counts.get("Appeal to authority"):
            suggestions.append("Use authority cautiously; present the underlying evidence or reasoning.")
        if fallacy_counts.get("Strawman"):
            suggestions.append("Steelman the opposing view before critiquing; address the strongest form.")
        if fallacy_counts.get("Tu quoque"):
            suggestions.append("Assess the argument on its merits, not the speaker's conduct.")
        if not suggestions:
            suggestions.append("Continue articulating definitions, testing edge cases, and comparing rival theses.")
        return suggestions[:5]

    def _shorten(self, s: str, n: int = 140) -> str:
        s = s.strip()
        return s if len(s) <= n else s[: n - 1] + "…"
