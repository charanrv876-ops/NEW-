"""
Comprehensive Feedback System for Socratic Dialogue Tutor
Analyzes dialogue sessions and provides detailed feedback on reasoning development
"""

import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from collections import Counter, defaultdict


class FeedbackSystem:
    """
    Advanced feedback system that analyzes the evolution of student reasoning
    and provides comprehensive insights for improvement
    """
    
    def __init__(self):
        self.feedback_categories = self._initialize_feedback_categories()
        self.growth_indicators = self._initialize_growth_indicators()
        self.improvement_strategies = self._initialize_improvement_strategies()
    
    def _initialize_feedback_categories(self) -> Dict[str, Dict[str, Any]]:
        """Initialize categories for comprehensive feedback analysis"""
        return {
            "logical_reasoning": {
                "description": "Quality of logical structure and argumentation",
                "metrics": ["fallacy_reduction", "argument_strength", "consistency"],
                "weight": 0.3
            },
            "critical_thinking": {
                "description": "Depth of analysis and questioning assumptions",
                "metrics": ["assumption_awareness", "perspective_taking", "evidence_evaluation"],
                "weight": 0.25
            },
            "intellectual_growth": {
                "description": "Evolution of thinking throughout the dialogue",
                "metrics": ["position_refinement", "complexity_increase", "self_correction"],
                "weight": 0.2
            },
            "engagement_quality": {
                "description": "Quality of participation and responsiveness",
                "metrics": ["question_engagement", "depth_of_responses", "curiosity_indicators"],
                "weight": 0.15
            },
            "metacognition": {
                "description": "Awareness of own thinking processes",
                "metrics": ["reasoning_reflection", "confidence_calibration", "learning_awareness"],
                "weight": 0.1
            }
        }
    
    def _initialize_growth_indicators(self) -> Dict[str, List[str]]:
        """Initialize indicators of intellectual growth"""
        return {
            "positive_indicators": [
                "Reduced logical fallacies over time",
                "Increased argument complexity",
                "Self-correction of previous statements",
                "Acknowledgment of uncertainty",
                "Consideration of counterarguments",
                "Question asking behavior",
                "Nuanced position development",
                "Evidence-based reasoning",
                "Assumption recognition",
                "Perspective flexibility"
            ],
            "areas_for_improvement": [
                "Persistent logical fallacies",
                "Oversimplified arguments",
                "Resistance to alternative views",
                "Overconfidence in uncertain areas",
                "Lack of evidence consideration",
                "Circular reasoning patterns",
                "Absolute thinking tendencies",
                "Assumption blindness",
                "Defensive responses to challenges",
                "Surface-level engagement"
            ]
        }
    
    def _initialize_improvement_strategies(self) -> Dict[str, Dict[str, Any]]:
        """Initialize specific improvement strategies for different issues"""
        return {
            "logical_fallacies": {
                "strategies": [
                    "Practice identifying fallacies in everyday arguments",
                    "Study common fallacy types with examples",
                    "Slow down reasoning process to catch errors",
                    "Seek feedback on argument structure"
                ],
                "resources": [
                    "Logical fallacy reference guides",
                    "Critical thinking exercises",
                    "Argument mapping tools"
                ]
            },
            "assumption_awareness": {
                "strategies": [
                    "Regularly ask 'What am I assuming here?'",
                    "Practice devil's advocate exercises",
                    "Examine beliefs from different cultural perspectives",
                    "Question 'obvious' or 'common sense' statements"
                ],
                "resources": [
                    "Philosophical thought experiments",
                    "Cross-cultural case studies",
                    "Assumption-checking frameworks"
                ]
            },
            "evidence_evaluation": {
                "strategies": [
                    "Practice distinguishing facts from opinions",
                    "Learn to assess source credibility",
                    "Seek out contradictory evidence",
                    "Quantify confidence levels in claims"
                ],
                "resources": [
                    "Evidence evaluation frameworks",
                    "Scientific method tutorials",
                    "Media literacy guides"
                ]
            },
            "perspective_taking": {
                "strategies": [
                    "Actively seek out opposing viewpoints",
                    "Practice steelmanning arguments you disagree with",
                    "Engage with diverse communities and ideas",
                    "Role-play different stakeholder positions"
                ],
                "resources": [
                    "Perspective-taking exercises",
                    "Diverse philosophical texts",
                    "Debate and discussion forums"
                ]
            }
        }
    
    async def generate_comprehensive_feedback(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any],
        topic: str
    ) -> Dict[str, Any]:
        """Generate comprehensive feedback for the entire dialogue session"""
        
        # Analyze dialogue progression
        progression_analysis = await self._analyze_dialogue_progression(
            dialogue_messages, reasoning_trace
        )
        
        # Calculate category scores
        category_scores = await self._calculate_category_scores(
            dialogue_messages, reasoning_trace, student_profile
        )
        
        # Identify growth patterns
        growth_analysis = await self._analyze_growth_patterns(
            reasoning_trace, student_profile
        )
        
        # Generate specific recommendations
        recommendations = await self._generate_recommendations(
            category_scores, growth_analysis, student_profile
        )
        
        # Create visual summary data
        visual_summary = await self._create_visual_summary(
            progression_analysis, category_scores, reasoning_trace
        )
        
        # Generate narrative feedback
        narrative_feedback = await self._generate_narrative_feedback(
            progression_analysis, growth_analysis, category_scores, topic
        )
        
        return {
            "session_summary": {
                "topic": topic,
                "duration_minutes": self._calculate_session_duration(dialogue_messages),
                "message_count": len([m for m in dialogue_messages if m.get("role") == "student"]),
                "reasoning_quality_trend": progression_analysis["quality_trend"],
                "overall_score": self._calculate_overall_score(category_scores)
            },
            "category_scores": category_scores,
            "growth_analysis": growth_analysis,
            "progression_analysis": progression_analysis,
            "recommendations": recommendations,
            "visual_summary": visual_summary,
            "narrative_feedback": narrative_feedback,
            "next_steps": self._generate_next_steps(recommendations, growth_analysis)
        }
    
    async def _analyze_dialogue_progression(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze how the student's reasoning evolved throughout the dialogue"""
        
        student_messages = [m for m in dialogue_messages if m.get("role") == "student"]
        
        if not student_messages or not reasoning_trace:
            return {"quality_trend": "insufficient_data", "progression_points": []}
        
        # Track reasoning quality over time
        quality_scores = []
        progression_points = []
        
        for i, trace_entry in enumerate(reasoning_trace):
            score = trace_entry.get("reasoning_quality_score", 0.5)
            quality_scores.append(score)
            
            # Identify significant progression points
            if i > 0:
                previous_score = quality_scores[i-1]
                improvement = score - previous_score
                
                if improvement >= 0.2:
                    progression_points.append({
                        "type": "significant_improvement",
                        "message_index": i,
                        "improvement": improvement,
                        "description": "Notable improvement in reasoning quality"
                    })
                elif improvement <= -0.2:
                    progression_points.append({
                        "type": "regression",
                        "message_index": i,
                        "regression": abs(improvement),
                        "description": "Temporary dip in reasoning quality"
                    })
        
        # Determine overall trend
        if len(quality_scores) >= 3:
            early_avg = sum(quality_scores[:len(quality_scores)//2]) / (len(quality_scores)//2)
            late_avg = sum(quality_scores[len(quality_scores)//2:]) / (len(quality_scores) - len(quality_scores)//2)
            
            if late_avg > early_avg + 0.1:
                trend = "improving"
            elif late_avg < early_avg - 0.1:
                trend = "declining"
            else:
                trend = "stable"
        else:
            trend = "insufficient_data"
        
        return {
            "quality_trend": trend,
            "quality_scores": quality_scores,
            "progression_points": progression_points,
            "initial_quality": quality_scores[0] if quality_scores else 0,
            "final_quality": quality_scores[-1] if quality_scores else 0,
            "max_quality": max(quality_scores) if quality_scores else 0,
            "quality_variance": self._calculate_variance(quality_scores) if quality_scores else 0
        }
    
    async def _calculate_category_scores(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate scores for each feedback category"""
        
        scores = {}
        
        # Logical Reasoning Score
        scores["logical_reasoning"] = await self._calculate_logical_reasoning_score(
            reasoning_trace, student_profile
        )
        
        # Critical Thinking Score
        scores["critical_thinking"] = await self._calculate_critical_thinking_score(
            dialogue_messages, reasoning_trace, student_profile
        )
        
        # Intellectual Growth Score
        scores["intellectual_growth"] = await self._calculate_intellectual_growth_score(
            reasoning_trace, student_profile
        )
        
        # Engagement Quality Score
        scores["engagement_quality"] = await self._calculate_engagement_score(
            dialogue_messages, reasoning_trace
        )
        
        # Metacognition Score
        scores["metacognition"] = await self._calculate_metacognition_score(
            dialogue_messages, reasoning_trace
        )
        
        return scores
    
    async def _calculate_logical_reasoning_score(
        self,
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate logical reasoning score and breakdown"""
        
        if not reasoning_trace:
            return {"score": 0.5, "breakdown": {}, "details": "Insufficient data"}
        
        # Count fallacies over time
        fallacy_counts = []
        total_fallacies = 0
        
        for trace in reasoning_trace:
            fallacies = trace.get("fallacies_detected", [])
            fallacy_counts.append(len(fallacies))
            total_fallacies += len(fallacies)
        
        # Calculate fallacy reduction trend
        if len(fallacy_counts) >= 2:
            early_fallacies = sum(fallacy_counts[:len(fallacy_counts)//2])
            late_fallacies = sum(fallacy_counts[len(fallacy_counts)//2:])
            fallacy_reduction = max(0, (early_fallacies - late_fallacies) / max(1, early_fallacies))
        else:
            fallacy_reduction = 0
        
        # Assess argument strength progression
        strength_scores = []
        for trace in reasoning_trace:
            structure = trace.get("logical_structure", {})
            if structure.get("strength") == "strong":
                strength_scores.append(1.0)
            elif structure.get("strength") == "moderate":
                strength_scores.append(0.7)
            else:
                strength_scores.append(0.3)
        
        avg_strength = sum(strength_scores) / len(strength_scores) if strength_scores else 0.5
        
        # Calculate consistency (lack of contradictions)
        contradiction_count = len(student_profile.get("contradictions", []))
        consistency_score = max(0, 1.0 - (contradiction_count * 0.2))
        
        # Combine scores
        fallacy_score = max(0, 1.0 - (total_fallacies * 0.15))
        
        overall_score = (
            fallacy_score * 0.4 +
            avg_strength * 0.4 +
            consistency_score * 0.2
        )
        
        return {
            "score": min(1.0, overall_score),
            "breakdown": {
                "fallacy_avoidance": fallacy_score,
                "argument_strength": avg_strength,
                "consistency": consistency_score,
                "fallacy_reduction_trend": fallacy_reduction
            },
            "details": {
                "total_fallacies": total_fallacies,
                "contradiction_count": contradiction_count,
                "strength_progression": strength_scores
            }
        }
    
    async def _calculate_critical_thinking_score(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate critical thinking score"""
        
        student_messages = [m for m in dialogue_messages if m.get("role") == "student"]
        
        if not student_messages:
            return {"score": 0.5, "breakdown": {}, "details": "No student messages"}
        
        # Assumption awareness (lower assumption count over time is better)
        assumption_counts = []
        for trace in reasoning_trace:
            assumptions = trace.get("identified_assumptions", [])
            assumption_counts.append(len(assumptions))
        
        assumption_awareness = 1.0 - min(1.0, sum(assumption_counts) * 0.1)
        
        # Perspective taking (look for consideration of alternatives)
        perspective_indicators = [
            "however", "on the other hand", "alternatively", "some might argue",
            "from another perspective", "others believe", "counterargument"
        ]
        
        perspective_count = 0
        total_words = 0
        
        for message in student_messages:
            content = message["content"].lower()
            total_words += len(content.split())
            for indicator in perspective_indicators:
                if indicator in content:
                    perspective_count += 1
        
        perspective_taking = min(1.0, perspective_count / max(1, len(student_messages)))
        
        # Evidence evaluation (look for evidence-based language)
        evidence_indicators = [
            "evidence", "research", "studies", "data", "facts", "proof",
            "because", "since", "due to", "research shows"
        ]
        
        evidence_count = 0
        for message in student_messages:
            content = message["content"].lower()
            for indicator in evidence_indicators:
                if indicator in content:
                    evidence_count += 1
        
        evidence_evaluation = min(1.0, evidence_count / max(1, len(student_messages)))
        
        overall_score = (
            assumption_awareness * 0.4 +
            perspective_taking * 0.35 +
            evidence_evaluation * 0.25
        )
        
        return {
            "score": overall_score,
            "breakdown": {
                "assumption_awareness": assumption_awareness,
                "perspective_taking": perspective_taking,
                "evidence_evaluation": evidence_evaluation
            },
            "details": {
                "assumption_counts": assumption_counts,
                "perspective_indicators_found": perspective_count,
                "evidence_indicators_found": evidence_count
            }
        }
    
    async def _calculate_intellectual_growth_score(
        self,
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate intellectual growth score"""
        
        if len(reasoning_trace) < 2:
            return {"score": 0.5, "breakdown": {}, "details": "Insufficient data for growth analysis"}
        
        # Position refinement (evolution of arguments)
        quality_scores = [trace.get("reasoning_quality_score", 0.5) for trace in reasoning_trace]
        
        if len(quality_scores) >= 2:
            initial_quality = sum(quality_scores[:2]) / 2
            final_quality = sum(quality_scores[-2:]) / 2
            position_refinement = max(0, min(1, (final_quality - initial_quality + 0.5)))
        else:
            position_refinement = 0.5
        
        # Complexity increase (more nuanced arguments over time)
        complexity_scores = []
        for trace in reasoning_trace:
            structure = trace.get("logical_structure", {})
            premises = structure.get("premises", [])
            complexity = min(1.0, len(premises) / 3)  # Normalize to 0-1
            complexity_scores.append(complexity)
        
        if len(complexity_scores) >= 2:
            complexity_trend = (complexity_scores[-1] - complexity_scores[0]) / max(0.1, complexity_scores[0])
            complexity_increase = max(0, min(1, complexity_trend / 2 + 0.5))
        else:
            complexity_increase = 0.5
        
        # Self-correction (acknowledgment of previous errors)
        self_correction_indicators = [
            "i was wrong", "i realize", "actually", "on second thought",
            "i need to reconsider", "that's not quite right"
        ]
        
        # This would need to be tracked in the dialogue messages
        # For now, use a placeholder based on reasoning quality improvement
        self_correction = min(1.0, max(0, position_refinement))
        
        overall_score = (
            position_refinement * 0.4 +
            complexity_increase * 0.35 +
            self_correction * 0.25
        )
        
        return {
            "score": overall_score,
            "breakdown": {
                "position_refinement": position_refinement,
                "complexity_increase": complexity_increase,
                "self_correction": self_correction
            },
            "details": {
                "quality_progression": quality_scores,
                "complexity_progression": complexity_scores,
                "initial_vs_final_quality": (quality_scores[0], quality_scores[-1])
            }
        }
    
    async def _calculate_engagement_score(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Calculate engagement quality score"""
        
        student_messages = [m for m in dialogue_messages if m.get("role") == "student"]
        
        if not student_messages:
            return {"score": 0, "breakdown": {}, "details": "No student messages"}
        
        # Question engagement (responsiveness to tutor questions)
        tutor_questions = [m for m in dialogue_messages if m.get("role") == "tutor"]
        
        # Simple heuristic: longer responses generally indicate better engagement
        response_lengths = [len(m["content"].split()) for m in student_messages]
        avg_response_length = sum(response_lengths) / len(response_lengths)
        
        # Normalize response length (assume 20 words is good engagement)
        question_engagement = min(1.0, avg_response_length / 20)
        
        # Depth of responses (look for thoughtful language)
        depth_indicators = [
            "because", "therefore", "however", "although", "consider",
            "think about", "realize", "understand", "complex", "nuanced"
        ]
        
        depth_count = 0
        for message in student_messages:
            content = message["content"].lower()
            for indicator in depth_indicators:
                if indicator in content:
                    depth_count += 1
        
        depth_of_responses = min(1.0, depth_count / max(1, len(student_messages)))
        
        # Curiosity indicators (questions asked by student)
        curiosity_count = 0
        for message in student_messages:
            content = message["content"]
            curiosity_count += content.count("?")
            
            # Look for curiosity language
            curiosity_phrases = ["why", "how", "what if", "i wonder", "curious"]
            for phrase in curiosity_phrases:
                if phrase in content.lower():
                    curiosity_count += 0.5
        
        curiosity_indicators = min(1.0, curiosity_count / max(1, len(student_messages)))
        
        overall_score = (
            question_engagement * 0.4 +
            depth_of_responses * 0.4 +
            curiosity_indicators * 0.2
        )
        
        return {
            "score": overall_score,
            "breakdown": {
                "question_engagement": question_engagement,
                "depth_of_responses": depth_of_responses,
                "curiosity_indicators": curiosity_indicators
            },
            "details": {
                "avg_response_length": avg_response_length,
                "depth_indicator_count": depth_count,
                "curiosity_count": curiosity_count
            }
        }
    
    async def _calculate_metacognition_score(
        self,
        dialogue_messages: List[Dict[str, Any]],
        reasoning_trace: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Calculate metacognition score"""
        
        student_messages = [m for m in dialogue_messages if m.get("role") == "student"]
        
        if not student_messages:
            return {"score": 0, "breakdown": {}, "details": "No student messages"}
        
        # Reasoning reflection (awareness of own thinking)
        reflection_indicators = [
            "i think", "i believe", "i'm not sure", "i realize",
            "my reasoning", "i'm assuming", "i could be wrong"
        ]
        
        reflection_count = 0
        for message in student_messages:
            content = message["content"].lower()
            for indicator in reflection_indicators:
                if indicator in content:
                    reflection_count += 1
        
        reasoning_reflection = min(1.0, reflection_count / max(1, len(student_messages)))
        
        # Confidence calibration (appropriate uncertainty)
        confidence_indicators = [
            "definitely", "certainly", "absolutely", "without doubt",
            "obviously", "clearly", "undoubtedly"
        ]
        
        uncertainty_indicators = [
            "maybe", "perhaps", "possibly", "might", "could be",
            "i'm not certain", "i think", "seems like"
        ]
        
        confidence_count = 0
        uncertainty_count = 0
        
        for message in student_messages:
            content = message["content"].lower()
            for indicator in confidence_indicators:
                if indicator in content:
                    confidence_count += 1
            for indicator in uncertainty_indicators:
                if indicator in content:
                    uncertainty_count += 1
        
        # Good calibration means balanced confidence and uncertainty
        total_indicators = confidence_count + uncertainty_count
        if total_indicators > 0:
            confidence_ratio = confidence_count / total_indicators
            # Optimal ratio is around 0.3-0.7 (some confidence, some uncertainty)
            if 0.3 <= confidence_ratio <= 0.7:
                confidence_calibration = 1.0
            else:
                confidence_calibration = 1.0 - abs(confidence_ratio - 0.5) * 2
        else:
            confidence_calibration = 0.5
        
        # Learning awareness (recognition of learning process)
        learning_indicators = [
            "i learned", "now i understand", "this helps me see",
            "i didn't realize", "this makes me think", "i'm starting to see"
        ]
        
        learning_count = 0
        for message in student_messages:
            content = message["content"].lower()
            for indicator in learning_indicators:
                if indicator in content:
                    learning_count += 1
        
        learning_awareness = min(1.0, learning_count / max(1, len(student_messages)))
        
        overall_score = (
            reasoning_reflection * 0.4 +
            confidence_calibration * 0.35 +
            learning_awareness * 0.25
        )
        
        return {
            "score": overall_score,
            "breakdown": {
                "reasoning_reflection": reasoning_reflection,
                "confidence_calibration": confidence_calibration,
                "learning_awareness": learning_awareness
            },
            "details": {
                "reflection_count": reflection_count,
                "confidence_count": confidence_count,
                "uncertainty_count": uncertainty_count,
                "learning_count": learning_count
            }
        }
    
    async def _analyze_growth_patterns(
        self,
        reasoning_trace: List[Dict[str, Any]],
        student_profile: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze patterns of growth and areas needing improvement"""
        
        growth_patterns = {
            "strengths": [],
            "growth_areas": [],
            "patterns": [],
            "recommendations": []
        }
        
        if not reasoning_trace:
            return growth_patterns
        
        # Analyze fallacy patterns
        fallacy_types = []
        for trace in reasoning_trace:
            fallacies = trace.get("fallacies_detected", [])
            fallacy_types.extend([f.get("name", "") for f in fallacies])
        
        fallacy_counter = Counter(fallacy_types)
        
        # Identify persistent issues
        if fallacy_counter:
            most_common_fallacy = fallacy_counter.most_common(1)[0]
            if most_common_fallacy[1] >= 2:
                growth_patterns["growth_areas"].append(
                    f"Tendency toward {most_common_fallacy[0]} - appeared {most_common_fallacy[1]} times"
                )
        
        # Analyze reasoning quality trend
        quality_scores = [trace.get("reasoning_quality_score", 0.5) for trace in reasoning_trace]
        
        if len(quality_scores) >= 2:
            if quality_scores[-1] > quality_scores[0]:
                growth_patterns["strengths"].append("Improving reasoning quality over time")
            elif quality_scores[-1] < quality_scores[0]:
                growth_patterns["growth_areas"].append("Reasoning quality declined during session")
        
        # Check for self-correction patterns
        contradiction_count = len(student_profile.get("contradictions", []))
        if contradiction_count == 0:
            growth_patterns["strengths"].append("Maintained logical consistency throughout")
        elif contradiction_count >= 3:
            growth_patterns["growth_areas"].append("Multiple contradictions in reasoning")
        
        return growth_patterns
    
    async def _generate_recommendations(
        self,
        category_scores: Dict[str, Any],
        growth_analysis: Dict[str, Any],
        student_profile: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate specific recommendations for improvement"""
        
        recommendations = []
        
        # Analyze each category for recommendations
        for category, score_data in category_scores.items():
            score = score_data.get("score", 0)
            
            if score < 0.6:  # Needs improvement
                if category == "logical_reasoning":
                    recommendations.append({
                        "category": "Logical Reasoning",
                        "priority": "high",
                        "issue": "Frequent logical errors detected",
                        "strategies": self.improvement_strategies["logical_fallacies"]["strategies"],
                        "resources": self.improvement_strategies["logical_fallacies"]["resources"]
                    })
                
                elif category == "critical_thinking":
                    recommendations.append({
                        "category": "Critical Thinking",
                        "priority": "medium",
                        "issue": "Limited consideration of alternatives and evidence",
                        "strategies": self.improvement_strategies["assumption_awareness"]["strategies"] + 
                                   self.improvement_strategies["evidence_evaluation"]["strategies"][:2],
                        "resources": self.improvement_strategies["assumption_awareness"]["resources"]
                    })
        
        # Add specific recommendations based on growth analysis
        for growth_area in growth_analysis.get("growth_areas", []):
            if "fallacy" in growth_area.lower():
                recommendations.append({
                    "category": "Fallacy Awareness",
                    "priority": "high",
                    "issue": growth_area,
                    "strategies": [
                        "Study the specific fallacy type mentioned",
                        "Practice identifying this fallacy in media and conversations",
                        "Slow down reasoning to catch this error pattern"
                    ],
                    "resources": ["Logical fallacy guides", "Critical thinking exercises"]
                })
        
        return recommendations
    
    async def _create_visual_summary(
        self,
        progression_analysis: Dict[str, Any],
        category_scores: Dict[str, Any],
        reasoning_trace: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Create data for visual representation of the session"""
        
        return {
            "reasoning_quality_over_time": {
                "scores": progression_analysis.get("quality_scores", []),
                "trend": progression_analysis.get("quality_trend", "stable")
            },
            "category_radar_chart": {
                category: scores.get("score", 0) 
                for category, scores in category_scores.items()
            },
            "fallacy_timeline": [
                {
                    "message_index": i,
                    "fallacies": len(trace.get("fallacies_detected", []))
                }
                for i, trace in enumerate(reasoning_trace)
            ],
            "engagement_metrics": {
                "total_exchanges": len(reasoning_trace),
                "avg_reasoning_score": sum(
                    trace.get("reasoning_quality_score", 0) for trace in reasoning_trace
                ) / max(1, len(reasoning_trace))
            }
        }
    
    async def _generate_narrative_feedback(
        self,
        progression_analysis: Dict[str, Any],
        growth_analysis: Dict[str, Any],
        category_scores: Dict[str, Any],
        topic: str
    ) -> str:
        """Generate narrative feedback summary"""
        
        # Start with overall performance
        overall_score = self._calculate_overall_score(category_scores)
        
        if overall_score >= 0.8:
            performance_level = "excellent"
        elif overall_score >= 0.6:
            performance_level = "good"
        elif overall_score >= 0.4:
            performance_level = "developing"
        else:
            performance_level = "needs improvement"
        
        narrative = f"Your exploration of {topic} demonstrated {performance_level} critical thinking skills. "
        
        # Add progression commentary
        trend = progression_analysis.get("quality_trend", "stable")
        if trend == "improving":
            narrative += "You showed clear improvement in reasoning quality throughout our dialogue, which indicates strong learning and adaptation. "
        elif trend == "declining":
            narrative += "Your reasoning quality fluctuated during our dialogue, which is normal as you grappled with complex ideas. "
        else:
            narrative += "You maintained consistent reasoning quality throughout our discussion. "
        
        # Highlight strengths
        strengths = growth_analysis.get("strengths", [])
        if strengths:
            narrative += f"Your key strengths included: {', '.join(strengths[:2])}. "
        
        # Address growth areas
        growth_areas = growth_analysis.get("growth_areas", [])
        if growth_areas:
            narrative += f"Areas for continued development include: {', '.join(growth_areas[:2])}. "
        
        # End with encouragement
        narrative += "Remember that developing critical thinking skills is an ongoing process, and engaging with challenging questions like these is an important part of intellectual growth."
        
        return narrative
    
    def _generate_next_steps(
        self,
        recommendations: List[Dict[str, Any]],
        growth_analysis: Dict[str, Any]
    ) -> List[str]:
        """Generate specific next steps for continued learning"""
        
        next_steps = []
        
        # Add top recommendations as next steps
        high_priority_recs = [r for r in recommendations if r.get("priority") == "high"]
        
        for rec in high_priority_recs[:2]:
            next_steps.extend(rec.get("strategies", [])[:2])
        
        # Add general next steps
        next_steps.extend([
            "Continue practicing Socratic dialogue on related topics",
            "Seek out opposing viewpoints on issues you feel strongly about",
            "Practice identifying assumptions in everyday conversations"
        ])
        
        return next_steps[:5]  # Limit to 5 next steps
    
    def _calculate_session_duration(self, dialogue_messages: List[Dict[str, Any]]) -> int:
        """Calculate session duration in minutes"""
        if len(dialogue_messages) < 2:
            return 0
        
        # Simple estimation: assume 2 minutes per exchange
        student_messages = [m for m in dialogue_messages if m.get("role") == "student"]
        return len(student_messages) * 2
    
    def _calculate_overall_score(self, category_scores: Dict[str, Any]) -> float:
        """Calculate weighted overall score"""
        total_score = 0
        total_weight = 0
        
        for category, score_data in category_scores.items():
            score = score_data.get("score", 0)
            weight = self.feedback_categories.get(category, {}).get("weight", 0.2)
            
            total_score += score * weight
            total_weight += weight
        
        return total_score / max(total_weight, 1)
    
    def _calculate_variance(self, scores: List[float]) -> float:
        """Calculate variance of scores"""
        if len(scores) < 2:
            return 0
        
        mean = sum(scores) / len(scores)
        variance = sum((x - mean) ** 2 for x in scores) / len(scores)
        return variance