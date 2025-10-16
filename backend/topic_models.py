import json
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class TopicData:
    """Data structure for topic information"""
    name: str
    description: str
    key_concepts: List[str]
    common_misconceptions: List[str]
    common_fallacies: List[str]
    difficulty_level: str
    sample_questions: List[str]
    related_topics: List[str]

class TopicManager:
    """
    Manages topic data and provides access to topic-specific information
    for the Socratic tutoring system.
    """
    
    def __init__(self):
        self.topics = self._initialize_topics()
    
    def _initialize_topics(self) -> Dict[str, TopicData]:
        """Initialize available topics with their associated data"""
        topics = {}
        
        # Justice and Ethics
        topics["justice"] = TopicData(
            name="Justice",
            description="The concept of justice, fairness, and moral rightness in society",
            key_concepts=[
                "distributive justice", "procedural justice", "retributive justice",
                "social contract", "meritocracy", "equality vs equity",
                "moral desert", "utilitarian justice", "deontological justice"
            ],
            common_misconceptions=[
                "Justice is always about punishment",
                "Equal treatment always means justice",
                "Justice is purely subjective",
                "The law always represents justice",
                "Justice requires perfect equality"
            ],
            common_fallacies=[
                "appeal to authority (legal system)",
                "false dichotomy (just vs unjust)",
                "slippery slope",
                "straw man (misrepresenting justice theories)",
                "begging the question (circular reasoning about justice)"
            ],
            difficulty_level="intermediate",
            sample_questions=[
                "What makes an action just or unjust?",
                "Should justice be the same for everyone?",
                "How do we balance individual rights with social good?"
            ],
            related_topics=["ethics", "law", "politics", "human rights"]
        )
        
        # Free Will and Determinism
        topics["free_will"] = TopicData(
            name="Free Will and Determinism",
            description="The philosophical debate about human freedom and determinism",
            key_concepts=[
                "determinism", "compatibilism", "libertarianism", "hard determinism",
                "causal determinism", "moral responsibility", "agency",
                "consciousness", "neuroscience", "quantum mechanics"
            ],
            common_misconceptions=[
                "Free will means complete randomness",
                "Determinism eliminates all choice",
                "Science has proven free will doesn't exist",
                "Free will is necessary for morality",
                "Determinism means we can predict everything"
            ],
            common_fallacies=[
                "false dilemma (free will vs determinism)",
                "appeal to intuition",
                "begging the question",
                "straw man (misrepresenting positions)",
                "argument from ignorance"
            ],
            difficulty_level="advanced",
            sample_questions=[
                "What does it mean to have free will?",
                "Can we be morally responsible without free will?",
                "How does modern science inform this debate?"
            ],
            related_topics=["philosophy of mind", "ethics", "neuroscience", "metaphysics"]
        )
        
        # Truth and Knowledge
        topics["truth_knowledge"] = TopicData(
            name="Truth and Knowledge",
            description="Epistemological questions about what we can know and how we know it",
            key_concepts=[
                "epistemology", "justified true belief", "skepticism", "empiricism",
                "rationalism", "coherence theory", "correspondence theory",
                "pragmatic theory", "fallibilism", "reliabilism"
            ],
            common_misconceptions=[
                "Truth is whatever we believe",
                "Science is the only way to knowledge",
                "All opinions are equally valid",
                "Certainty is required for knowledge",
                "Truth is relative to culture"
            ],
            common_fallacies=[
                "appeal to popularity",
                "argument from ignorance",
                "false dichotomy",
                "begging the question",
                "straw man (misrepresenting theories)"
            ],
            difficulty_level="intermediate",
            sample_questions=[
                "How do we distinguish between knowledge and mere belief?",
                "What makes a belief justified?",
                "Can we ever be certain about anything?"
            ],
            related_topics=["philosophy of science", "logic", "critical thinking", "skepticism"]
        )
        
        # Moral Responsibility
        topics["moral_responsibility"] = TopicData(
            name="Moral Responsibility",
            description="Questions about when and why we hold people morally accountable",
            key_concepts=[
                "moral responsibility", "blame", "praise", "excuses", "justifications",
                "mitigating factors", "intention", "foreseeability", "control",
                "moral luck", "collective responsibility"
            ],
            common_misconceptions=[
                "Intentions don't matter for responsibility",
                "We're always responsible for our actions",
                "External factors don't affect responsibility",
                "Responsibility is all-or-nothing",
                "Only individuals can be responsible"
            ],
            common_fallacies=[
                "false dichotomy",
                "straw man",
                "appeal to emotion",
                "begging the question",
                "slippery slope"
            ],
            difficulty_level="intermediate",
            sample_questions=[
                "When should we hold someone morally responsible?",
                "What role do intentions play in moral responsibility?",
                "How do external circumstances affect responsibility?"
            ],
            related_topics=["ethics", "free will", "law", "psychology"]
        )
        
        # The Nature of Reality
        topics["reality"] = TopicData(
            name="The Nature of Reality",
            description="Metaphysical questions about what exists and what reality is",
            key_concepts=[
                "metaphysics", "ontology", "substance", "properties", "universals",
                "particulars", "idealism", "realism", "nominalism", "conceptualism",
                "appearance vs reality", "simulation hypothesis"
            ],
            common_misconceptions=[
                "Reality is just what we perceive",
                "Science tells us what's real",
                "If we can't observe it, it doesn't exist",
                "Reality is purely subjective",
                "There's only one true reality"
            ],
            common_fallacies=[
                "appeal to common sense",
                "argument from ignorance",
                "false dichotomy",
                "begging the question",
                "straw man"
            ],
            difficulty_level="advanced",
            sample_questions=[
                "What does it mean for something to be real?",
                "How do we distinguish appearance from reality?",
                "Is there a mind-independent reality?"
            ],
            related_topics=["philosophy of mind", "epistemology", "science", "consciousness"]
        )
        
        # Political Authority
        topics["political_authority"] = TopicData(
            name="Political Authority",
            description="Questions about the legitimacy and limits of political power",
            key_concepts=[
                "political authority", "legitimacy", "consent", "social contract",
                "democracy", "tyranny", "civil disobedience", "revolution",
                "sovereignty", "rights", "obligation to obey"
            ],
            common_misconceptions=[
                "Authority is always legitimate",
                "Democracy guarantees legitimacy",
                "Consent is always explicit",
                "Revolution is never justified",
                "Rights are absolute"
            ],
            common_fallacies=[
                "appeal to authority",
                "false dichotomy",
                "straw man",
                "slippery slope",
                "begging the question"
            ],
            difficulty_level="intermediate",
            sample_questions=[
                "What makes political authority legitimate?",
                "When is it justified to disobey the law?",
                "What are the limits of state power?"
            ],
            related_topics=["political philosophy", "law", "ethics", "democracy"]
        )
        
        return topics
    
    def get_available_topics(self) -> List[Dict[str, Any]]:
        """Get list of available topics for selection"""
        return [
            {
                "id": topic_id,
                "name": topic_data.name,
                "description": topic_data.description,
                "difficulty_level": topic_data.difficulty_level,
                "key_concepts": topic_data.key_concepts[:3],  # Show first 3 concepts
                "related_topics": topic_data.related_topics
            }
            for topic_id, topic_data in self.topics.items()
        ]
    
    def get_topic_data(self, topic_id: str) -> Dict[str, Any]:
        """Get detailed data for a specific topic"""
        if topic_id not in self.topics:
            raise ValueError(f"Topic '{topic_id}' not found")
        
        topic_data = self.topics[topic_id]
        return {
            "name": topic_data.name,
            "description": topic_data.description,
            "key_concepts": topic_data.key_concepts,
            "common_misconceptions": topic_data.common_misconceptions,
            "common_fallacies": topic_data.common_fallacies,
            "difficulty_level": topic_data.difficulty_level,
            "sample_questions": topic_data.sample_questions,
            "related_topics": topic_data.related_topics
        }
    
    def get_related_topics(self, topic_id: str) -> List[Dict[str, Any]]:
        """Get topics related to the given topic"""
        if topic_id not in self.topics:
            return []
        
        related_topic_ids = self.topics[topic_id].related_topics
        return [
            {
                "id": related_id,
                "name": self.topics[related_id].name,
                "description": self.topics[related_id].description
            }
            for related_id in related_topic_ids
            if related_id in self.topics
        ]
    
    def search_topics(self, query: str) -> List[Dict[str, Any]]:
        """Search topics by name, description, or concepts"""
        query_lower = query.lower()
        results = []
        
        for topic_id, topic_data in self.topics.items():
            # Check name and description
            if (query_lower in topic_data.name.lower() or 
                query_lower in topic_data.description.lower()):
                results.append({
                    "id": topic_id,
                    "name": topic_data.name,
                    "description": topic_data.description,
                    "match_type": "name_or_description"
                })
            # Check key concepts
            elif any(query_lower in concept.lower() for concept in topic_data.key_concepts):
                results.append({
                    "id": topic_id,
                    "name": topic_data.name,
                    "description": topic_data.description,
                    "match_type": "concept"
                })
        
        return results