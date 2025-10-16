import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass

@dataclass
class DialogueSummary:
    """Summary of a completed dialogue session"""
    topic: str
    total_exchanges: int
    duration_minutes: int
    key_insights: List[str]
    areas_for_improvement: List[str]
    reasoning_evolution: Dict[str, Any]
    fallacies_addressed: List[str]
    assumptions_explored: List[str]
    overall_assessment: str

class FeedbackSystem:
    """
    Generates comprehensive feedback on the student's dialogue performance,
    highlighting areas of improvement and celebrating progress.
    """
    
    def __init__(self):
        self.feedback_templates = self._initialize_feedback_templates()
    
    def _initialize_feedback_templates(self) -> Dict[str, List[str]]:
        """Initialize templates for different types of feedback"""
        return {
            "encouraging_openings": [
                "Great work engaging with this complex topic!",
                "I can see you've been thinking deeply about this issue.",
                "Your willingness to explore different perspectives is commendable.",
                "You've shown real intellectual curiosity throughout our discussion."
            ],
            "strength_acknowledgments": [
                "You demonstrated strong critical thinking when you...",
                "I was impressed by how you...",
                "Your ability to... shows real intellectual maturity.",
                "You made an excellent point when you said..."
            ],
            "improvement_areas": [
                "Consider exploring the assumptions behind your arguments more explicitly.",
                "Try to provide more specific evidence for your claims.",
                "When you encounter contradictions, take time to resolve them rather than moving on.",
                "Practice identifying logical fallacies in your own reasoning."
            ],
            "constructive_suggestions": [
                "Next time, try asking yourself 'What evidence would change my mind?'",
                "Consider writing down your assumptions before making an argument.",
                "Practice the 'devil's advocate' approach - argue against your own position.",
                "Try to find at least one weakness in your strongest arguments."
            ]
        }
    
    def generate_feedback(self, dialogue_history: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate comprehensive feedback for a completed dialogue"""
        if not dialogue_history:
            return {"error": "No dialogue history provided"}
        
        # Analyze the dialogue
        analysis = self._analyze_dialogue(dialogue_history)
        
        # Generate different types of feedback
        summary = self._generate_dialogue_summary(dialogue_history, analysis)
        strengths = self._identify_strengths(analysis)
        improvements = self._identify_improvement_areas(analysis)
        recommendations = self._generate_recommendations(analysis)
        encouragement = self._generate_encouragement(analysis)
        
        return {
            "summary": summary,
            "strengths": strengths,
            "areas_for_improvement": improvements,
            "recommendations": recommendations,
            "encouragement": encouragement,
            "detailed_analysis": analysis,
            "next_steps": self._suggest_next_steps(analysis),
            "resources": self._suggest_resources(analysis)
        }
    
    def _analyze_dialogue(self, dialogue_history: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze the dialogue for patterns and insights"""
        student_responses = [entry for entry in dialogue_history if entry["speaker"] == "student"]
        tutor_questions = [entry for entry in dialogue_history if entry["speaker"] == "tutor"]
        
        analysis = {
            "total_exchanges": len(student_responses),
            "average_response_length": self._calculate_average_length(student_responses),
            "engagement_level": self._assess_engagement(student_responses),
            "reasoning_quality": self._assess_reasoning_quality(student_responses),
            "question_engagement": self._assess_question_engagement(student_responses, tutor_questions),
            "topic_depth": self._assess_topic_depth(student_responses),
            "critical_thinking_indicators": self._identify_critical_thinking_indicators(student_responses),
            "fallacy_patterns": self._analyze_fallacy_patterns(student_responses),
            "assumption_explicitness": self._assess_assumption_explicitness(student_responses)
        }
        
        return analysis
    
    def _calculate_average_length(self, responses: List[Dict[str, Any]]) -> float:
        """Calculate average length of student responses"""
        if not responses:
            return 0.0
        
        total_length = sum(len(response["content"].split()) for response in responses)
        return total_length / len(responses)
    
    def _assess_engagement(self, responses: List[Dict[str, Any]]) -> str:
        """Assess overall engagement level"""
        if not responses:
            return "unknown"
        
        avg_length = self._calculate_average_length(responses)
        
        # Look for engagement indicators
        engagement_indicators = 0
        for response in responses:
            content = response["content"].lower()
            if any(word in content for word in ["why", "how", "what if", "but", "however"]):
                engagement_indicators += 1
            if "?" in response["content"]:
                engagement_indicators += 1
        
        engagement_ratio = engagement_indicators / len(responses)
        
        if avg_length > 20 and engagement_ratio > 0.3:
            return "high"
        elif avg_length > 10 and engagement_ratio > 0.1:
            return "medium"
        else:
            return "low"
    
    def _assess_reasoning_quality(self, responses: List[Dict[str, Any]]) -> str:
        """Assess the quality of reasoning throughout the dialogue"""
        if not responses:
            return "unknown"
        
        quality_indicators = 0
        total_responses = len(responses)
        
        for response in responses:
            content = response["content"].lower()
            
            # Look for evidence-based reasoning
            if any(word in content for word in ["because", "evidence", "example", "data", "research"]):
                quality_indicators += 1
            
            # Look for nuanced thinking
            if any(word in content for word in ["however", "although", "on the other hand", "but"]):
                quality_indicators += 1
            
            # Look for self-reflection
            if any(word in content for word in ["i think", "i believe", "my view", "i'm not sure"]):
                quality_indicators += 1
        
        quality_ratio = quality_indicators / total_responses
        
        if quality_ratio > 0.6:
            return "high"
        elif quality_ratio > 0.3:
            return "medium"
        else:
            return "low"
    
    def _assess_question_engagement(self, responses: List[Dict[str, Any]], questions: List[Dict[str, Any]]) -> str:
        """Assess how well the student engaged with the tutor's questions"""
        if len(responses) != len(questions):
            return "unknown"
        
        direct_engagement = 0
        for i, (response, question) in enumerate(zip(responses, questions)):
            # Check if response directly addresses the question
            if self._response_addresses_question(response["content"], question["content"]):
                direct_engagement += 1
        
        engagement_ratio = direct_engagement / len(responses) if responses else 0
        
        if engagement_ratio > 0.8:
            return "excellent"
        elif engagement_ratio > 0.6:
            return "good"
        elif engagement_ratio > 0.4:
            return "fair"
        else:
            return "poor"
    
    def _response_addresses_question(self, response: str, question: str) -> bool:
        """Check if a response directly addresses the question asked"""
        # Simple heuristic - in practice, you'd use more sophisticated NLP
        question_words = ["what", "why", "how", "when", "where", "which"]
        response_lower = response.lower()
        
        # Check if response contains question-related keywords
        for word in question_words:
            if word in question.lower() and word in response_lower:
                return True
        
        # Check response length (very short responses might not address the question)
        if len(response.split()) < 5:
            return False
        
        return True
    
    def _assess_topic_depth(self, responses: List[Dict[str, Any]]) -> str:
        """Assess how deeply the student explored the topic"""
        if not responses:
            return "unknown"
        
        depth_indicators = 0
        for response in responses:
            content = response["content"].lower()
            
            # Look for depth indicators
            if any(word in content for word in ["complex", "nuanced", "complicated", "multifaceted"]):
                depth_indicators += 1
            
            if any(word in content for word in ["perspective", "viewpoint", "angle", "aspect"]):
                depth_indicators += 1
            
            if len(content.split()) > 30:  # Longer responses often indicate deeper thinking
                depth_indicators += 1
        
        depth_ratio = depth_indicators / len(responses)
        
        if depth_ratio > 0.4:
            return "deep"
        elif depth_ratio > 0.2:
            return "moderate"
        else:
            return "surface"
    
    def _identify_critical_thinking_indicators(self, responses: List[Dict[str, Any]]) -> List[str]:
        """Identify specific critical thinking indicators in the responses"""
        indicators = []
        
        for response in responses:
            content = response["content"].lower()
            
            if "assumption" in content:
                indicators.append("explicitly considers assumptions")
            
            if any(word in content for word in ["evidence", "proof", "data"]):
                indicators.append("seeks evidence")
            
            if any(word in content for word in ["alternative", "other", "different"]):
                indicators.append("considers alternatives")
            
            if any(word in content for word in ["consequence", "implication", "result"]):
                indicators.append("thinks about consequences")
            
            if "?" in response["content"]:
                indicators.append("asks questions")
        
        return list(set(indicators))  # Remove duplicates
    
    def _analyze_fallacy_patterns(self, responses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in logical fallacies"""
        # This is a simplified version - in practice, you'd use more sophisticated analysis
        fallacy_indicators = {
            "overgeneralization": 0,
            "appeal_to_emotion": 0,
            "false_dichotomy": 0,
            "straw_man": 0
        }
        
        for response in responses:
            content = response["content"].lower()
            
            if any(word in content for word in ["always", "never", "all", "none"]):
                fallacy_indicators["overgeneralization"] += 1
            
            if any(word in content for word in ["obviously", "clearly", "everyone knows"]):
                fallacy_indicators["appeal_to_emotion"] += 1
        
        return fallacy_indicators
    
    def _assess_assumption_explicitness(self, responses: List[Dict[str, Any]]) -> str:
        """Assess how explicit the student is about their assumptions"""
        assumption_mentions = 0
        
        for response in responses:
            content = response["content"].lower()
            if "assumption" in content or "assume" in content:
                assumption_mentions += 1
        
        if assumption_mentions > len(responses) * 0.3:
            return "high"
        elif assumption_mentions > len(responses) * 0.1:
            return "medium"
        else:
            return "low"
    
    def _generate_dialogue_summary(self, dialogue_history: List[Dict[str, Any]], analysis: Dict[str, Any]) -> DialogueSummary:
        """Generate a summary of the dialogue"""
        topic = "Unknown Topic"  # Would be passed from the session
        total_exchanges = analysis["total_exchanges"]
        
        # Calculate duration (simplified)
        if dialogue_history:
            start_time = datetime.fromisoformat(dialogue_history[0]["timestamp"])
            end_time = datetime.fromisoformat(dialogue_history[-1]["timestamp"])
            duration_minutes = int((end_time - start_time).total_seconds() / 60)
        else:
            duration_minutes = 0
        
        return DialogueSummary(
            topic=topic,
            total_exchanges=total_exchanges,
            duration_minutes=duration_minutes,
            key_insights=self._extract_key_insights(dialogue_history),
            areas_for_improvement=self._identify_improvement_areas(analysis),
            reasoning_evolution=analysis,
            fallacies_addressed=list(analysis["fallacy_patterns"].keys()),
            assumptions_explored=["assumption_explicitness"],
            overall_assessment=self._generate_overall_assessment(analysis)
        )
    
    def _extract_key_insights(self, dialogue_history: List[Dict[str, Any]]) -> List[str]:
        """Extract key insights from the dialogue"""
        insights = []
        student_responses = [entry for entry in dialogue_history if entry["speaker"] == "student"]
        
        for response in student_responses:
            content = response["content"]
            if len(content.split()) > 20:  # Substantial responses
                # Extract first sentence as potential insight
                first_sentence = content.split('.')[0] + '.'
                if len(first_sentence) > 20:
                    insights.append(first_sentence)
        
        return insights[:3]  # Return top 3 insights
    
    def _identify_strengths(self, analysis: Dict[str, Any]) -> List[str]:
        """Identify strengths in the student's performance"""
        strengths = []
        
        if analysis["engagement_level"] == "high":
            strengths.append("High engagement and active participation")
        
        if analysis["reasoning_quality"] == "high":
            strengths.append("Strong reasoning and evidence-based thinking")
        
        if analysis["question_engagement"] in ["excellent", "good"]:
            strengths.append("Good responsiveness to questions")
        
        if analysis["topic_depth"] == "deep":
            strengths.append("Deep exploration of the topic")
        
        critical_indicators = analysis["critical_thinking_indicators"]
        if len(critical_indicators) > 3:
            strengths.append("Demonstrates multiple critical thinking skills")
        
        if analysis["assumption_explicitness"] == "high":
            strengths.append("Explicitly considers assumptions")
        
        return strengths if strengths else ["Willingness to engage with complex topics"]
    
    def _identify_improvement_areas(self, analysis: Dict[str, Any]) -> List[str]:
        """Identify areas for improvement"""
        improvements = []
        
        if analysis["engagement_level"] == "low":
            improvements.append("Increase engagement and participation")
        
        if analysis["reasoning_quality"] == "low":
            improvements.append("Strengthen reasoning and evidence use")
        
        if analysis["question_engagement"] in ["poor", "fair"]:
            improvements.append("Better address the questions being asked")
        
        if analysis["topic_depth"] == "surface":
            improvements.append("Explore topics more deeply")
        
        if analysis["assumption_explicitness"] == "low":
            improvements.append("Make assumptions more explicit")
        
        fallacy_patterns = analysis["fallacy_patterns"]
        if any(count > 0 for count in fallacy_patterns.values()):
            improvements.append("Reduce logical fallacies in reasoning")
        
        return improvements if improvements else ["Continue developing critical thinking skills"]
    
    def _generate_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Generate specific recommendations for improvement"""
        recommendations = []
        
        if analysis["reasoning_quality"] == "low":
            recommendations.append("Practice providing evidence for your claims")
            recommendations.append("Use 'because' statements to explain your reasoning")
        
        if analysis["assumption_explicitness"] == "low":
            recommendations.append("Start responses by stating your assumptions")
            recommendations.append("Ask yourself 'What am I assuming here?'")
        
        if analysis["topic_depth"] == "surface":
            recommendations.append("Explore multiple perspectives on the topic")
            recommendations.append("Consider the complexity and nuances of the issue")
        
        fallacy_patterns = analysis["fallacy_patterns"]
        if fallacy_patterns.get("overgeneralization", 0) > 0:
            recommendations.append("Avoid words like 'always' and 'never' - look for exceptions")
        
        if analysis["question_engagement"] in ["poor", "fair"]:
            recommendations.append("Read questions carefully before responding")
            recommendations.append("Ask for clarification if you don't understand")
        
        return recommendations if recommendations else ["Continue practicing critical thinking"]
    
    def _generate_encouragement(self, analysis: Dict[str, Any]) -> str:
        """Generate encouraging feedback"""
        strengths = self._identify_strengths(analysis)
        
        if len(strengths) > 3:
            return "Excellent work! You've demonstrated strong critical thinking skills and deep engagement with the topic."
        elif len(strengths) > 1:
            return "Good work! You've shown several strengths in your thinking and engagement."
        else:
            return "Thank you for engaging with this complex topic. Every step in developing critical thinking skills is valuable."
    
    def _suggest_next_steps(self, analysis: Dict[str, Any]) -> List[str]:
        """Suggest next steps for continued learning"""
        next_steps = []
        
        if analysis["reasoning_quality"] == "low":
            next_steps.append("Practice argument construction with evidence")
        
        if analysis["assumption_explicitness"] == "low":
            next_steps.append("Work on identifying and stating assumptions explicitly")
        
        if analysis["topic_depth"] == "surface":
            next_steps.append("Explore related topics for deeper understanding")
        
        next_steps.append("Try discussing this topic with others to get different perspectives")
        next_steps.append("Read more about logical fallacies and how to avoid them")
        
        return next_steps
    
    def _suggest_resources(self, analysis: Dict[str, Any]) -> List[Dict[str, str]]:
        """Suggest relevant resources for continued learning"""
        resources = [
            {
                "title": "Critical Thinking: A Beginner's Guide",
                "type": "book",
                "description": "Learn the fundamentals of critical thinking and logical reasoning"
            },
            {
                "title": "Logical Fallacies Explained",
                "type": "website",
                "description": "Interactive guide to common logical fallacies"
            },
            {
                "title": "Philosophy 101: Introduction to Philosophy",
                "type": "course",
                "description": "Online course covering major philosophical topics"
            }
        ]
        
        if analysis["assumption_explicitness"] == "low":
            resources.append({
                "title": "Making Assumptions Explicit",
                "type": "article",
                "description": "Guide to identifying and stating assumptions in arguments"
            })
        
        return resources
    
    def _generate_overall_assessment(self, analysis: Dict[str, Any]) -> str:
        """Generate overall assessment of the dialogue"""
        strengths = self._identify_strengths(analysis)
        improvements = self._identify_improvement_areas(analysis)
        
        if len(strengths) > len(improvements):
            return "Strong performance with room for continued growth"
        elif len(strengths) == len(improvements):
            return "Balanced performance with clear areas for improvement"
        else:
            return "Good foundation with significant opportunities for development"