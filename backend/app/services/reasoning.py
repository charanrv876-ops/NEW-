from __future__ import annotations

from typing import List, Tuple
import re

from ..models.schemas import TraceNode, Intervention


FALLACY_PATTERNS: List[Tuple[str, str, str]] = [
    ("straw_man", r"(misrepresent|twist|caricature)", "Potential straw man: check faithful representation of opposing view"),
    ("ad_hominem", r"(idiot|stupid|dumb|attack\s+you)", "Ad hominem detected: focus on the argument, not the person"),
    ("hasty_generalization", r"\b(always|never|everyone|no one|all|none)\b", "Hasty generalization: consider exceptions or sample size"),
    ("appeal_to_emotion", r"(feel|fear|anger|shame|guilt)", "Appeal to emotion: seek reasons or evidence"),
    ("circular_reasoning", r"\b(because\s+it\s+is|that\'s\s+just\s+the\s+way)\b", "Circular reasoning: provide independent support"),
]

ASSUMPTION_HINTS = [
    (r"because|therefore|thus|hence", "An inference appears; identify the connecting assumption."),
    (r"should|ought|must", "A normative claim appears; expose the normative principle."),
]


def extract_trace(student_message: str) -> TraceNode:
    text = student_message.strip()
    claims: List[str] = []
    premises: List[str] = []
    conclusions: List[str] = []
    unstated: List[str] = []
    contradictions: List[str] = []
    ambiguities: List[str] = []

    # Naive sentence split
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for s in sentences:
        if re.search(r"\b(because|since|as|therefore|thus|hence)\b", s, re.I):
            premises.append(s)
        elif s.strip():
            claims.append(s)

    # Identify conclusion heuristics
    for s in sentences:
        if re.search(r"\b(therefore|thus|so|hence|conclude)\b", s, re.I):
            conclusions.append(s)

    # Unstated assumptions hints
    for pat, desc in ASSUMPTION_HINTS:
        if re.search(pat, text, re.I):
            unstated.append(desc)

    # Simple contradiction check
    if re.search(r"\b(never)\b", text, re.I) and re.search(r"\b(sometimes|often)\b", text, re.I):
        contradictions.append("Uses both absolute and qualified frequency claims")

    # Ambiguity: terms like 'fair', 'just', 'good'
    if re.search(r"\b(fair|just|good|bad|moral|immoral)\b", text, re.I):
        ambiguities.append("Core normative term may be underdefined")

    return TraceNode(
        claims=claims,
        premises=premises,
        conclusions=conclusions,
        unstated_assumptions=unstated,
        contradictions=contradictions,
        ambiguities=ambiguities,
    )


def detect_interventions(student_message: str) -> List[Intervention]:
    interventions: List[Intervention] = []
    for key, pattern, description in FALLACY_PATTERNS:
        if re.search(pattern, student_message, re.I):
            interventions.append(Intervention(type=key, description=description, evidence=None, severity="medium"))
    # Add assumption probes
    if re.search(r"\b(because|therefore|thus|hence|should|ought|must)\b", student_message, re.I):
        interventions.append(Intervention(type="assumption", description="Probe underlying assumption or normative principle", severity="low"))

    return interventions
