"""
Socratic Tutor - Core questioning and dialogue management system
Implements the Socratic method for guided discovery learning
"""

import json
import random
from typing import List, Dict, Any, Optional
from datetime import datetime

from .reasoning_engine import ReasoningEngine
from .tone_manager import ToneManager, ToneType


class SocraticTutor:
    """
    Advanced Socratic questioning system that guides students through critical thinking
    without providing direct answers
    """
    
    def __init__(self, reasoning_engine: ReasoningEngine):
        self.reasoning_engine = reasoning_engine
        self.tone_manager = ToneManager()
        self.question_strategies = self._initialize_question_strategies()
        self.topic_frameworks = self._initialize_topic_frameworks()
        self.intervention_strategies = self._initialize_intervention_strategies()
        self.tone_guidelines = self._initialize_tone_guidelines()
    
    def _initialize_question_strategies(self) -> Dict[str, Dict[str, Any]]:
        """Initialize different types of Socratic questioning strategies"""
        return {
            "clarification": {
                "purpose": "Clarify meaning and understanding",
                "templates": [
                    "What do you mean when you say '{statement}'?",
                    "Can you give me an example of {concept}?",
                    "How does {concept} relate to what we discussed earlier?",
                    "Could you explain {concept} in different words?",
                    "What are you assuming here?"
                ],
                "triggers": ["vague_statement", "undefined_term", "assumption_detected"]
            },
            "assumption_challenge": {
                "purpose": "Expose and examine unstated assumptions",
                "templates": [
                    "What assumptions are you making about {topic}?",
                    "What if we assumed the opposite - that {opposite_assumption}?",
                    "Why do you think {assumption} is necessarily true?",
                    "What evidence supports your assumption that {assumption}?",
                    "How might someone who disagrees with {assumption} respond?"
                ],
                "triggers": ["assumption_detected", "unstated_premise"]
            },
            "evidence_inquiry": {
                "purpose": "Examine evidence and reasoning",
                "templates": [
                    "What evidence supports your view that {claim}?",
                    "How do you know that {statement} is true?",
                    "What might someone who disagrees point to as counter-evidence?",
                    "How reliable is this evidence?",
                    "What other evidence should we consider?"
                ],
                "triggers": ["unsupported_claim", "weak_evidence", "generalization"]
            },
            "perspective_shift": {
                "purpose": "Encourage consideration of alternative viewpoints",
                "templates": [
                    "How might someone from a different background view {topic}?",
                    "What would {opposing_viewpoint} say about your argument?",
                    "Can you think of a situation where {claim} might not be true?",
                    "What are the strongest objections to your position?",
                    "How would you respond to someone who argues {counterargument}?"
                ],
                "triggers": ["narrow_perspective", "lack_of_counterarguments"]
            },
            "implication_exploration": {
                "purpose": "Explore logical consequences and implications",
                "templates": [
                    "If {premise} is true, what would that mean for {related_concept}?",
                    "What are the logical consequences of your argument?",
                    "If we accept {conclusion}, how might that change {related_area}?",
                    "What would happen if everyone believed {belief}?",
                    "How does your conclusion affect {stakeholder_group}?"
                ],
                "triggers": ["incomplete_reasoning", "unexplored_consequences"]
            },
            "contradiction_exposure": {
                "purpose": "Highlight contradictions in reasoning",
                "templates": [
                    "Earlier you said {previous_statement}, but now you're saying {current_statement}. How do these fit together?",
                    "I notice a tension between {statement_a} and {statement_b}. Can you help me understand?",
                    "How do you reconcile {belief_a} with {belief_b}?",
                    "If {premise} is true, wouldn't that contradict {conclusion}?",
                    "Can both {statement_a} and {statement_b} be true at the same time?"
                ],
                "triggers": ["contradiction_detected", "inconsistent_reasoning"]
            },
            "meta_reasoning": {
                "purpose": "Encourage reflection on thinking process",
                "templates": [
                    "How did you arrive at that conclusion?",
                    "What led you to change your mind about {topic}?",
                    "What kind of reasoning are you using here?",
                    "How confident are you in this argument, and why?",
                    "What would it take to change your mind about {belief}?"
                ],
                "triggers": ["complex_reasoning", "belief_change", "confidence_assessment"]
            }
        }
    
    def _initialize_topic_frameworks(self) -> Dict[str, Dict[str, Any]]:
        """Initialize frameworks for specific philosophical topics"""
        return {
            "justice": {
                "core_concepts": ["fairness", "equality", "desert", "rights", "punishment", "distribution"],
                "common_fallacies": ["appeal_to_consequences", "false_equivalence", "naturalistic_fallacy"],
                "key_tensions": [
                    "individual rights vs. collective good",
                    "equality vs. merit",
                    "retributive vs. restorative justice",
                    "procedural vs. substantive justice"
                ],
                "opening_questions": [
                    "When you think about justice, what comes to mind first?",
                    "Can you describe a situation where you felt something was unjust?",
                    "Is justice the same as fairness, or are they different?",
                    "Should everyone be treated equally, or should treatment depend on individual circumstances?"
                ],
                "probing_sequences": {
                    "equality_focus": [
                        "What does it mean to treat people equally?",
                        "Should equal treatment always lead to equal outcomes?",
                        "When, if ever, is unequal treatment justified?"
                    ],
                    "punishment_focus": [
                        "What is the purpose of punishment?",
                        "How should the severity of punishment relate to the crime?",
                        "Can punishment ever be too harsh, even for serious crimes?"
                    ]
                }
            },
            "free_will": {
                "core_concepts": ["choice", "determinism", "responsibility", "causation", "agency"],
                "common_fallacies": ["false_dichotomy", "appeal_to_consequences", "confusion_of_levels"],
                "key_tensions": [
                    "determinism vs. libertarian free will",
                    "moral responsibility vs. causal determination",
                    "prediction vs. choice",
                    "neuroscience vs. experience"
                ],
                "opening_questions": [
                    "Do you believe you have free will? What makes you think so?",
                    "Think of a recent decision you made. Could you have chosen differently?",
                    "If everything has a cause, how can our choices be truly free?",
                    "What would it mean for moral responsibility if free will doesn't exist?"
                ]
            },
            "truth": {
                "core_concepts": ["knowledge", "belief", "evidence", "certainty", "objectivity", "subjectivity"],
                "common_fallacies": ["relativistic_fallacy", "appeal_to_ignorance", "false_precision"],
                "key_tensions": [
                    "objective vs. subjective truth",
                    "absolute vs. relative truth",
                    "correspondence vs. coherence theories",
                    "empirical vs. rational knowledge"
                ],
                "opening_questions": [
                    "What does it mean for something to be true?",
                    "Can something be true for one person but not another?",
                    "How do you know when you know something?",
                    "Is there a difference between truth and knowledge?"
                ]
            }
        }
    
    def _initialize_intervention_strategies(self) -> Dict[str, Dict[str, Any]]:
        """Initialize strategies for different types of interventions"""
        return {
            "gentle_challenge": {
                "when_to_use": ["first_time_fallacy", "minor_assumption", "student_confidence_low"],
                "approach": "Soft questioning that preserves student confidence",
                "example_phrases": [
                    "I'm curious about...",
                    "Help me understand...",
                    "What do you think about...",
                    "I wonder if..."
                ]
            },
            "direct_challenge": {
                "when_to_use": ["repeated_fallacy", "major_contradiction", "student_confidence_high"],
                "approach": "More direct questioning that pushes deeper thinking",
                "example_phrases": [
                    "Let's examine this more closely...",
                    "I notice a potential issue with...",
                    "This seems to conflict with...",
                    "Can you defend this position against..."
                ]
            },
            "reframe_perspective": {
                "when_to_use": ["stuck_thinking", "narrow_viewpoint", "need_breakthrough"],
                "approach": "Shift the frame of reference to unlock new thinking",
                "example_phrases": [
                    "What if we looked at this from...",
                    "Imagine you're in the position of...",
                    "Consider how this might appear to...",
                    "Let's step back and think about..."
                ]
            },
            "build_confidence": {
                "when_to_use": ["student_struggling", "multiple_errors", "low_engagement"],
                "approach": "Acknowledge progress and guide toward success",
                "example_phrases": [
                    "You're making good progress with...",
                    "That's an interesting point about...",
                    "I can see you're thinking carefully about...",
                    "You've identified something important when you said..."
                ]
            }
        }
    
    def _initialize_tone_guidelines(self) -> Dict[str, List[str]]:
        """Initialize guidelines for maintaining appropriate tone"""
        return {
            "encouraging": [
                "Acknowledge student insights",
                "Celebrate intellectual curiosity",
                "Frame challenges as opportunities",
                "Use collaborative language ('let's explore', 'we might consider')"
            ],
            "respectful": [
                "Never dismiss student ideas outright",
                "Ask permission before challenging deeply held beliefs",
                "Acknowledge the difficulty of the questions",
                "Validate the thinking process even when conclusions are flawed"
            ],
            "constructive": [
                "Focus on reasoning process, not personal judgment",
                "Offer specific guidance for improvement",
                "Connect current discussion to broader learning goals",
                "Provide scaffolding for complex concepts"
            ],
            "patient": [
                "Allow time for deep thinking",
                "Repeat important questions in different ways",
                "Break complex issues into smaller parts",
                "Return to fundamental concepts when needed"
            ]
        }
    
    async def generate_opening_question(self, topic: str) -> Dict[str, Any]:
        """Generate an engaging opening question for the dialogue"""
        framework = self.topic_frameworks.get(topic, {})
        opening_questions = framework.get("opening_questions", [
            "What are your initial thoughts on this topic?",
            "How would you begin to approach this question?",
            "What experiences have shaped your thinking about this?"
        ])
        
        selected_question = random.choice(opening_questions)
        
        return {
            "message": f"Welcome to our Socratic dialogue on {topic}! I'm here to guide you through exploring this complex topic by asking questions that will help you discover insights on your own.\n\n{selected_question}",
            "reasoning": f"Opening with an accessible question to establish the student's initial position on {topic}",
            "suggestions": [
                "Share your honest first thoughts",
                "Use examples from your own experience",
                "Don't worry about having the 'right' answer"
            ]
        }
    
    async def generate_response(
        self,
        student_message: str,
        dialogue_history: List[Dict[str, Any]],
        analysis: Dict[str, Any],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate a Socratic response based on analysis of student's message"""
        
        # Analyze student's emotional state
        emotional_state = self.tone_manager.analyze_student_emotional_state(
            student_message, dialogue_history
        )
        
        # Determine primary intervention strategy
        intervention_type = self._select_intervention_strategy(analysis, student_profile)
        
        # Determine appropriate tone
        appropriate_tone = self.tone_manager.determine_appropriate_tone(
            emotional_state, 
            {"messages": dialogue_history}, 
            intervention_type
        )
        
        # Select appropriate questioning strategy
        question_strategy = self._select_question_strategy(analysis, intervention_type)
        
        # Generate the question
        question = await self._generate_question(
            student_message, 
            analysis, 
            question_strategy, 
            intervention_type,
            dialogue_history
        )
        
        # Add encouraging elements
        encouragement = self._generate_encouragement(analysis, student_profile)
        
        # Combine into full response
        full_response = self._construct_full_response(encouragement, question, analysis)
        
        # Apply tone management
        final_response = self.tone_manager.apply_tone_to_message(
            full_response,
            appropriate_tone,
            emotional_state,
            {"has_made_progress": analysis.get("reasoning_quality_score", 0) > 0.6}
        )
        
        return {
            "message": final_response,
            "reasoning": f"Using {question_strategy} strategy with {intervention_type} approach and {appropriate_tone.value} tone to address {', '.join(analysis.get('intervention_points', []))}",
            "intervention_type": intervention_type,
            "tone_used": appropriate_tone.value,
            "emotional_state": emotional_state,
            "suggestions": self._generate_suggestions(question_strategy, analysis)
        }
    
    def _select_intervention_strategy(self, analysis: Dict[str, Any], student_profile: Dict[str, Any]) -> str:
        """Select appropriate intervention strategy based on analysis"""
        
        # Check for high-priority interventions
        if analysis.get("contradictions"):
            return "direct_challenge"
        
        if len(analysis.get("fallacies", [])) >= 2:
            return "direct_challenge"
        
        # Check student profile for confidence level
        error_count = len(student_profile.get("contradictions", [])) + len(student_profile.get("assumptions", []))
        
        if error_count >= 5:
            return "build_confidence"
        
        # Check for stuck thinking patterns
        patterns = analysis.get("patterns", [])
        if "Repeating similar logical errors" in patterns:
            return "reframe_perspective"
        
        # Default to gentle challenge
        return "gentle_challenge"
    
    def _select_question_strategy(self, analysis: Dict[str, Any], intervention_type: str) -> str:
        """Select questioning strategy based on analysis and intervention type"""
        
        # Priority order based on analysis
        if analysis.get("contradictions"):
            return "contradiction_exposure"
        
        if analysis.get("assumptions"):
            return "assumption_challenge"
        
        if analysis.get("fallacies"):
            fallacy_types = [f["name"] for f in analysis["fallacies"]]
            if "Hasty Generalization" in fallacy_types:
                return "evidence_inquiry"
            elif "False Dichotomy" in fallacy_types:
                return "perspective_shift"
        
        if analysis.get("argument_structure", {}).get("strength") == "weak":
            return "clarification"
        
        # Default strategy based on intervention type
        strategy_mapping = {
            "gentle_challenge": "clarification",
            "direct_challenge": "assumption_challenge",
            "reframe_perspective": "perspective_shift",
            "build_confidence": "clarification"
        }
        
        return strategy_mapping.get(intervention_type, "clarification")
    
    async def _generate_question(
        self,
        student_message: str,
        analysis: Dict[str, Any],
        question_strategy: str,
        intervention_type: str,
        dialogue_history: List[Dict[str, Any]]
    ) -> str:
        """Generate specific question based on strategy and analysis"""
        
        strategy_data = self.question_strategies[question_strategy]
        templates = strategy_data["templates"]
        
        # Select appropriate template
        template = random.choice(templates)
        
        # Extract key elements for template filling
        key_elements = self._extract_key_elements(student_message, analysis)
        
        # Fill template with context-specific content
        question = self._fill_template(template, key_elements, analysis)
        
        return question
    
    def _extract_key_elements(self, student_message: str, analysis: Dict[str, Any]) -> Dict[str, str]:
        """Extract key elements from student message for question generation"""
        elements = {}
        
        # Extract main claim/statement
        sentences = [s.strip() for s in student_message.split('.') if s.strip()]
        if sentences:
            elements["statement"] = sentences[0]
            if len(sentences) > 1:
                elements["conclusion"] = sentences[-1]
        
        # Extract key concepts (simple keyword extraction)
        important_words = []
        words = student_message.lower().split()
        
        # Look for philosophical/abstract concepts
        concept_indicators = [
            "justice", "fairness", "right", "wrong", "good", "bad", "should", "ought",
            "always", "never", "everyone", "no one", "truth", "belief", "know",
            "free will", "choice", "responsibility", "cause", "effect"
        ]
        
        for word in words:
            if word in concept_indicators or len(word) > 6:  # Longer words often concepts
                important_words.append(word)
        
        if important_words:
            elements["concept"] = important_words[0]
        
        # Extract assumptions from analysis
        if analysis.get("assumptions"):
            elements["assumption"] = analysis["assumptions"][0].replace("Assumes: ", "")
        
        # Extract contradictions
        if analysis.get("contradictions"):
            contradiction = analysis["contradictions"][0]
            if "Current:" in contradiction and "previous:" in contradiction:
                parts = contradiction.split("previous:")
                elements["current_statement"] = parts[0].replace("Current: '", "").replace("' contradicts ", "")
                elements["previous_statement"] = parts[1].replace("'", "").strip()
        
        return elements
    
    def _fill_template(self, template: str, elements: Dict[str, str], analysis: Dict[str, Any]) -> str:
        """Fill question template with extracted elements"""
        
        # Replace placeholders with actual content
        filled = template
        
        for placeholder, value in elements.items():
            filled = filled.replace(f"{{{placeholder}}}", value)
        
        # Handle special cases
        if "{topic}" in filled:
            filled = filled.replace("{topic}", "this topic")
        
        if "{related_concept}" in filled:
            filled = filled.replace("{related_concept}", "other areas of ethics")
        
        if "{stakeholder_group}" in filled:
            filled = filled.replace("{stakeholder_group}", "different groups of people")
        
        # Remove any remaining unfilled placeholders
        import re
        filled = re.sub(r'\{[^}]+\}', "this", filled)
        
        return filled
    
    def _generate_encouragement(self, analysis: Dict[str, Any], student_profile: Dict[str, Any]) -> str:
        """Generate encouraging opening for the response"""
        
        # Identify positive aspects to acknowledge
        positive_aspects = []
        
        if analysis.get("argument_structure", {}).get("strength") in ["moderate", "strong"]:
            positive_aspects.append("clear reasoning structure")
        
        if len(analysis.get("fallacies", [])) == 0:
            positive_aspects.append("logical consistency")
        
        if analysis.get("reasoning_quality_score", 0) > 0.7:
            positive_aspects.append("thoughtful analysis")
        
        # Generate encouragement based on positive aspects
        if positive_aspects:
            encouragements = [
                f"I appreciate your {positive_aspects[0]}.",
                f"You're demonstrating {positive_aspects[0]} in your thinking.",
                f"Your {positive_aspects[0]} shows careful consideration."
            ]
            return random.choice(encouragements)
        
        # Default encouragements
        default_encouragements = [
            "Thank you for sharing your thoughts.",
            "I can see you're thinking carefully about this.",
            "That's an interesting perspective.",
            "You're engaging with some complex ideas here."
        ]
        
        return random.choice(default_encouragements)
    
    def _construct_full_response(self, encouragement: str, question: str, analysis: Dict[str, Any]) -> str:
        """Construct the full response combining encouragement and question"""
        
        # Add transitional phrases for natural flow
        transitions = [
            "Let me ask you this:",
            "I'm curious:",
            "Consider this:",
            "Here's what I'm wondering:"
        ]
        
        # Check if we need to address specific issues
        if analysis.get("fallacies") and analysis["fallacies"][0]["severity"] == "high":
            transition = "I'd like to explore something with you:"
        elif analysis.get("contradictions"):
            transition = "I noticed something I'd like to discuss:"
        else:
            transition = random.choice(transitions)
        
        return f"{encouragement} {transition} {question}"
    
    def _generate_suggestions(self, question_strategy: str, analysis: Dict[str, Any]) -> List[str]:
        """Generate helpful suggestions for the student"""
        
        strategy_suggestions = {
            "clarification": [
                "Try to be as specific as possible",
                "Use concrete examples to illustrate your points",
                "Define key terms in your own words"
            ],
            "assumption_challenge": [
                "Consider what you're taking for granted",
                "Think about alternative possibilities",
                "Question your initial intuitions"
            ],
            "evidence_inquiry": [
                "Consider what evidence supports your view",
                "Think about potential counter-evidence",
                "Distinguish between facts and opinions"
            ],
            "perspective_shift": [
                "Try to see this from different viewpoints",
                "Consider how others might disagree",
                "Think about edge cases or exceptions"
            ],
            "contradiction_exposure": [
                "Take time to think through the consistency of your views",
                "Consider how different parts of your argument fit together",
                "It's okay to revise your position based on new insights"
            ],
            "meta_reasoning": [
                "Reflect on your thinking process",
                "Consider how confident you are and why",
                "Think about what might change your mind"
            ]
        }
        
        return strategy_suggestions.get(question_strategy, [
            "Take your time to think deeply",
            "There's no rush to find the perfect answer",
            "Focus on the reasoning process, not just the conclusion"
        ])