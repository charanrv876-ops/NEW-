"""
Tone Management System for Socratic Dialogue Tutor
Ensures constructive, encouraging, and pedagogically effective communication
"""

import re
from typing import Dict, List, Any, Optional
from enum import Enum


class ToneType(Enum):
    ENCOURAGING = "encouraging"
    CONSTRUCTIVE = "constructive"
    CHALLENGING = "challenging"
    SUPPORTIVE = "supportive"
    REFLECTIVE = "reflective"


class ToneManager:
    """
    Manages the tone and emotional intelligence of the Socratic tutor
    to maintain constructive and encouraging dialogue
    """
    
    def __init__(self):
        self.tone_patterns = self._initialize_tone_patterns()
        self.emotional_indicators = self._initialize_emotional_indicators()
        self.tone_adjustments = self._initialize_tone_adjustments()
        self.encouragement_phrases = self._initialize_encouragement_phrases()
    
    def _initialize_tone_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Initialize patterns for different tone types"""
        return {
            "encouraging": {
                "markers": [
                    "great thinking", "excellent point", "you're on the right track",
                    "that's insightful", "i can see you're", "you've identified",
                    "that shows", "your reasoning demonstrates"
                ],
                "sentence_starters": [
                    "You've made an important observation...",
                    "I appreciate how you're thinking about...",
                    "That's a thoughtful approach to...",
                    "You're demonstrating good critical thinking when you..."
                ],
                "transitions": [
                    "building on that insight", "taking your idea further",
                    "exploring that thought more deeply", "following your reasoning"
                ]
            },
            "constructive": {
                "markers": [
                    "let's explore", "consider this", "what if we",
                    "have you thought about", "another way to look at",
                    "let's examine", "it might be helpful to"
                ],
                "sentence_starters": [
                    "Let's explore this together...",
                    "I'm curious about your thinking on...",
                    "Consider how this might relate to...",
                    "What would happen if we..."
                ],
                "transitions": [
                    "to deepen our understanding", "to explore this further",
                    "to consider all angles", "to strengthen your argument"
                ]
            },
            "challenging": {
                "markers": [
                    "but what about", "how would you respond to",
                    "can you defend", "what evidence supports",
                    "how do you reconcile", "what assumptions"
                ],
                "sentence_starters": [
                    "I'd like to challenge you to consider...",
                    "Let's test this idea by asking...",
                    "How might someone who disagrees respond to...",
                    "What would strengthen your position on..."
                ],
                "softening_phrases": [
                    "I wonder if", "It might be worth considering",
                    "Have you thought about", "What's your take on"
                ]
            },
            "supportive": {
                "markers": [
                    "it's okay to", "many people find", "this is challenging",
                    "take your time", "there's no rush", "you're working through"
                ],
                "sentence_starters": [
                    "This is a complex topic, so...",
                    "It's natural to find this challenging...",
                    "Many thoughtful people struggle with...",
                    "You're tackling a difficult question..."
                ],
                "reassurance_phrases": [
                    "there's no single right answer", "the process matters more than the conclusion",
                    "questioning is part of learning", "uncertainty can be productive"
                ]
            }
        }
    
    def _initialize_emotional_indicators(self) -> Dict[str, List[str]]:
        """Initialize indicators of student emotional state"""
        return {
            "frustration": [
                "i don't understand", "this is confusing", "i'm lost",
                "this doesn't make sense", "i give up", "whatever"
            ],
            "confidence": [
                "obviously", "clearly", "definitely", "without doubt",
                "anyone can see", "it's simple", "of course"
            ],
            "uncertainty": [
                "i'm not sure", "maybe", "i think", "possibly",
                "i don't know", "i'm confused", "i'm not certain"
            ],
            "engagement": [
                "that's interesting", "i never thought", "this makes me wonder",
                "i see what you mean", "that's a good point", "i realize"
            ],
            "defensiveness": [
                "but i'm right", "you don't understand", "that's not fair",
                "you're wrong", "i already said", "why are you"
            ]
        }
    
    def _initialize_tone_adjustments(self) -> Dict[str, Dict[str, Any]]:
        """Initialize tone adjustments based on context"""
        return {
            "student_struggling": {
                "preferred_tones": [ToneType.SUPPORTIVE, ToneType.ENCOURAGING],
                "avoid_tones": [ToneType.CHALLENGING],
                "adjustments": {
                    "use_simpler_language": True,
                    "provide_more_scaffolding": True,
                    "acknowledge_difficulty": True,
                    "offer_encouragement": True
                }
            },
            "student_overconfident": {
                "preferred_tones": [ToneType.CHALLENGING, ToneType.CONSTRUCTIVE],
                "avoid_tones": [ToneType.SUPPORTIVE],
                "adjustments": {
                    "increase_challenge_level": True,
                    "probe_assumptions": True,
                    "introduce_complexity": True,
                    "maintain_respect": True
                }
            },
            "student_engaged": {
                "preferred_tones": [ToneType.CONSTRUCTIVE, ToneType.ENCOURAGING],
                "avoid_tones": [],
                "adjustments": {
                    "build_on_momentum": True,
                    "deepen_exploration": True,
                    "acknowledge_progress": True
                }
            },
            "student_defensive": {
                "preferred_tones": [ToneType.SUPPORTIVE, ToneType.REFLECTIVE],
                "avoid_tones": [ToneType.CHALLENGING],
                "adjustments": {
                    "validate_feelings": True,
                    "reduce_pressure": True,
                    "focus_on_process": True,
                    "use_collaborative_language": True
                }
            },
            "first_interaction": {
                "preferred_tones": [ToneType.ENCOURAGING, ToneType.SUPPORTIVE],
                "avoid_tones": [ToneType.CHALLENGING],
                "adjustments": {
                    "establish_safety": True,
                    "explain_process": True,
                    "set_expectations": True,
                    "build_rapport": True
                }
            }
        }
    
    def _initialize_encouragement_phrases(self) -> Dict[str, List[str]]:
        """Initialize encouraging phrases for different contexts"""
        return {
            "progress_acknowledgment": [
                "You're making excellent progress in your thinking.",
                "I can see your reasoning developing nicely.",
                "Your analytical skills are really showing here.",
                "You're demonstrating strong critical thinking."
            ],
            "effort_recognition": [
                "I appreciate how carefully you're considering this.",
                "Your thoughtful approach is evident.",
                "You're really wrestling with the important issues here.",
                "I can see you're putting serious thought into this."
            ],
            "insight_celebration": [
                "That's a particularly insightful observation!",
                "You've identified something really important there.",
                "That connection you made is quite sophisticated.",
                "You've touched on a key philosophical insight."
            ],
            "challenge_support": [
                "This is challenging material, and you're handling it well.",
                "Complex questions like this require the kind of thinking you're doing.",
                "You're tackling one of the most difficult questions in philosophy.",
                "The fact that you're finding this challenging shows you're thinking deeply."
            ],
            "process_validation": [
                "The questioning process itself is valuable, regardless of where we end up.",
                "Your willingness to examine your own thinking is admirable.",
                "This kind of intellectual exploration takes courage.",
                "The journey of inquiry is as important as any destination."
            ]
        }
    
    def analyze_student_emotional_state(self, message: str, dialogue_history: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze the student's emotional state from their message"""
        message_lower = message.lower()
        emotional_state = {
            "primary_emotion": "neutral",
            "confidence_level": "medium",
            "engagement_level": "medium",
            "support_needed": False,
            "indicators": []
        }
        
        # Check for emotional indicators
        emotion_scores = {}
        for emotion, indicators in self.emotional_indicators.items():
            score = sum(1 for indicator in indicators if indicator in message_lower)
            if score > 0:
                emotion_scores[emotion] = score
                emotional_state["indicators"].append(emotion)
        
        # Determine primary emotion
        if emotion_scores:
            emotional_state["primary_emotion"] = max(emotion_scores.keys(), key=lambda k: emotion_scores[k])
        
        # Assess confidence level
        confidence_indicators = len([ind for ind in self.emotional_indicators["confidence"] if ind in message_lower])
        uncertainty_indicators = len([ind for ind in self.emotional_indicators["uncertainty"] if ind in message_lower])
        
        if confidence_indicators > uncertainty_indicators:
            emotional_state["confidence_level"] = "high"
        elif uncertainty_indicators > confidence_indicators:
            emotional_state["confidence_level"] = "low"
        
        # Assess engagement level
        engagement_indicators = len([ind for ind in self.emotional_indicators["engagement"] if ind in message_lower])
        if engagement_indicators >= 2:
            emotional_state["engagement_level"] = "high"
        elif len(message.split()) < 10:  # Very short responses might indicate low engagement
            emotional_state["engagement_level"] = "low"
        
        # Determine if support is needed
        emotional_state["support_needed"] = (
            emotional_state["primary_emotion"] in ["frustration", "defensiveness"] or
            emotional_state["confidence_level"] == "low" or
            emotional_state["engagement_level"] == "low"
        )
        
        return emotional_state
    
    def determine_appropriate_tone(
        self,
        emotional_state: Dict[str, Any],
        dialogue_context: Dict[str, Any],
        intervention_type: str
    ) -> ToneType:
        """Determine the most appropriate tone for the response"""
        
        # Check for specific context adjustments
        context_key = None
        
        if emotional_state["support_needed"]:
            if emotional_state["primary_emotion"] == "frustration":
                context_key = "student_struggling"
            elif emotional_state["primary_emotion"] == "defensiveness":
                context_key = "student_defensive"
        elif emotional_state["confidence_level"] == "high" and intervention_type == "direct_challenge":
            context_key = "student_overconfident"
        elif emotional_state["engagement_level"] == "high":
            context_key = "student_engaged"
        elif len(dialogue_context.get("messages", [])) <= 2:
            context_key = "first_interaction"
        
        # Get tone preferences for context
        if context_key and context_key in self.tone_adjustments:
            preferred_tones = self.tone_adjustments[context_key]["preferred_tones"]
            if preferred_tones:
                return preferred_tones[0]  # Return the most preferred tone
        
        # Default tone selection based on intervention type
        tone_mapping = {
            "gentle_challenge": ToneType.CONSTRUCTIVE,
            "direct_challenge": ToneType.CHALLENGING,
            "reframe_perspective": ToneType.REFLECTIVE,
            "build_confidence": ToneType.ENCOURAGING
        }
        
        return tone_mapping.get(intervention_type, ToneType.CONSTRUCTIVE)
    
    def apply_tone_to_message(
        self,
        message: str,
        tone: ToneType,
        emotional_state: Dict[str, Any],
        context: Dict[str, Any]
    ) -> str:
        """Apply appropriate tone modifications to the message"""
        
        # Get tone patterns
        tone_data = self.tone_patterns.get(tone.value, {})
        
        # Add encouraging opening if support is needed
        if emotional_state.get("support_needed", False):
            encouragement = self._select_encouragement(emotional_state, context)
            if encouragement:
                message = f"{encouragement} {message}"
        
        # Apply tone-specific modifications
        message = self._apply_tone_modifications(message, tone, emotional_state)
        
        # Ensure constructive framing
        message = self._ensure_constructive_framing(message, emotional_state)
        
        return message
    
    def _select_encouragement(self, emotional_state: Dict[str, Any], context: Dict[str, Any]) -> Optional[str]:
        """Select appropriate encouragement based on context"""
        
        if emotional_state["primary_emotion"] == "frustration":
            return self._random_choice(self.encouragement_phrases["challenge_support"])
        elif emotional_state["engagement_level"] == "high":
            return self._random_choice(self.encouragement_phrases["progress_acknowledgment"])
        elif context.get("has_made_progress", False):
            return self._random_choice(self.encouragement_phrases["insight_celebration"])
        else:
            return self._random_choice(self.encouragement_phrases["effort_recognition"])
    
    def _apply_tone_modifications(self, message: str, tone: ToneType, emotional_state: Dict[str, Any]) -> str:
        """Apply specific tone modifications to the message"""
        
        if tone == ToneType.CHALLENGING and emotional_state.get("support_needed", False):
            # Soften challenging tone when support is needed
            softening_phrases = self.tone_patterns["challenging"]["softening_phrases"]
            softener = self._random_choice(softening_phrases)
            message = f"{softener}, {message.lower()}"
        
        elif tone == ToneType.SUPPORTIVE:
            # Add reassurance for supportive tone
            reassurance_phrases = self.tone_patterns["supportive"]["reassurance_phrases"]
            reassurance = self._random_choice(reassurance_phrases)
            message = f"{message} Remember, {reassurance}."
        
        elif tone == ToneType.ENCOURAGING:
            # Ensure positive framing
            message = self._add_positive_framing(message)
        
        return message
    
    def _ensure_constructive_framing(self, message: str, emotional_state: Dict[str, Any]) -> str:
        """Ensure the message maintains a constructive frame"""
        
        # Avoid absolute statements that might seem dismissive
        message = re.sub(r'\byou are wrong\b', 'let\'s explore a different perspective', message, flags=re.IGNORECASE)
        message = re.sub(r'\bthat\'s incorrect\b', 'let\'s examine this more closely', message, flags=re.IGNORECASE)
        
        # Use collaborative language
        message = re.sub(r'\byou should\b', 'you might consider', message, flags=re.IGNORECASE)
        message = re.sub(r'\byou must\b', 'it could be helpful to', message, flags=re.IGNORECASE)
        
        # Frame challenges as opportunities
        if 'problem' in message.lower() and emotional_state.get("support_needed", False):
            message = message.replace('problem', 'opportunity to explore')
        
        return message
    
    def _add_positive_framing(self, message: str) -> str:
        """Add positive framing to the message"""
        
        # Look for opportunities to highlight positive aspects
        positive_indicators = [
            ('question', 'thoughtful question'),
            ('think', 'carefully consider'),
            ('idea', 'interesting idea'),
            ('point', 'important point')
        ]
        
        for original, positive in positive_indicators:
            if original in message.lower():
                message = message.replace(original, positive)
                break
        
        return message
    
    def _random_choice(self, choices: List[str]) -> str:
        """Select a random choice from a list (simple implementation)"""
        import random
        return random.choice(choices) if choices else ""
    
    def validate_tone_appropriateness(self, message: str, target_tone: ToneType) -> Dict[str, Any]:
        """Validate that the message matches the intended tone"""
        
        validation = {
            "tone_match": True,
            "issues": [],
            "suggestions": []
        }
        
        message_lower = message.lower()
        
        # Check for tone-inappropriate language
        inappropriate_patterns = {
            ToneType.ENCOURAGING: [
                r'\bwrong\b', r'\bincorrect\b', r'\bbad\b', r'\bpoor\b'
            ],
            ToneType.SUPPORTIVE: [
                r'\bobviously\b', r'\bclearly\b', r'\bsimply\b'
            ],
            ToneType.CONSTRUCTIVE: [
                r'\bstupid\b', r'\bridiculous\b', r'\bnonsense\b'
            ]
        }
        
        if target_tone in inappropriate_patterns:
            for pattern in inappropriate_patterns[target_tone]:
                if re.search(pattern, message_lower):
                    validation["tone_match"] = False
                    validation["issues"].append(f"Contains inappropriate language for {target_tone.value} tone")
                    validation["suggestions"].append("Consider more supportive language")
        
        # Check for presence of expected tone markers
        expected_markers = self.tone_patterns.get(target_tone.value, {}).get("markers", [])
        has_expected_markers = any(marker in message_lower for marker in expected_markers)
        
        if not has_expected_markers and len(expected_markers) > 0:
            validation["suggestions"].append(f"Consider adding {target_tone.value} language elements")
        
        return validation
    
    def generate_tone_report(self, dialogue_messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate a report on tone usage throughout the dialogue"""
        
        tutor_messages = [msg for msg in dialogue_messages if msg.get("role") == "tutor"]
        
        tone_usage = {
            "total_messages": len(tutor_messages),
            "tone_distribution": {},
            "emotional_responsiveness": 0,
            "constructiveness_score": 0,
            "encouragement_frequency": 0
        }
        
        # Analyze each message for tone characteristics
        for msg in tutor_messages:
            content = msg.get("content", "").lower()
            
            # Count encouraging phrases
            encouraging_count = sum(1 for phrase in self.encouragement_phrases["progress_acknowledgment"] 
                                  if any(word in content for word in phrase.lower().split()[:3]))
            
            tone_usage["encouragement_frequency"] += encouraging_count
        
        # Calculate metrics
        if tone_usage["total_messages"] > 0:
            tone_usage["encouragement_frequency"] = tone_usage["encouragement_frequency"] / tone_usage["total_messages"]
            tone_usage["constructiveness_score"] = min(1.0, tone_usage["encouragement_frequency"] * 2)
        
        return tone_usage