import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass, asdict

@dataclass
class ArgumentNode:
    """Represents a single argument or claim in the student's reasoning"""
    id: str
    content: str
    type: str  # "claim", "assumption", "evidence", "conclusion"
    confidence: float  # 0.0 to 1.0
    timestamp: str
    parent_ids: List[str]
    fallacies: List[str]
    strength: str  # "strong", "moderate", "weak"

@dataclass
class ReasoningStep:
    """Represents a step in the student's reasoning process"""
    step_id: str
    student_input: str
    analysis: Dict[str, Any]
    timestamp: str
    question_number: int
    intervention_points: List[str]

class ReasoningTrace:
    """
    Tracks and analyzes the student's reasoning process throughout the dialogue,
    identifying patterns, fallacies, and intervention opportunities.
    """
    
    def __init__(self):
        self.argument_nodes: List[ArgumentNode] = []
        self.reasoning_steps: List[ReasoningStep] = []
        self.intervention_history: List[Dict[str, Any]] = []
        self.fallacy_counts: Dict[str, int] = {}
        self.assumption_chain: List[str] = []
        self.contradiction_log: List[Dict[str, Any]] = []
        self.step_counter = 0
    
    def add_student_response(self, response: str, analysis: Dict[str, Any]) -> str:
        """Add a student response and analyze it for reasoning patterns"""
        self.step_counter += 1
        step_id = f"step_{self.step_counter}"
        
        # Create reasoning step
        reasoning_step = ReasoningStep(
            step_id=step_id,
            student_input=response,
            analysis=analysis,
            timestamp=datetime.now().isoformat(),
            question_number=self.step_counter,
            intervention_points=self._identify_intervention_points(analysis)
        )
        
        self.reasoning_steps.append(reasoning_step)
        
        # Extract and create argument nodes
        self._extract_argument_nodes(response, analysis, step_id)
        
        # Update fallacy counts
        self._update_fallacy_counts(analysis.get("fallacies", []))
        
        # Check for contradictions
        self._check_contradictions(response, analysis)
        
        # Update assumption chain
        self._update_assumption_chain(analysis.get("assumptions", []))
        
        return step_id
    
    def _extract_argument_nodes(self, response: str, analysis: Dict[str, Any], step_id: str):
        """Extract individual arguments and claims from student response"""
        claims = analysis.get("claims", [])
        assumptions = analysis.get("assumptions", [])
        
        # Create nodes for claims
        for i, claim in enumerate(claims):
            node_id = f"{step_id}_claim_{i}"
            node = ArgumentNode(
                id=node_id,
                content=claim,
                type="claim",
                confidence=self._assess_confidence(claim, analysis),
                timestamp=datetime.now().isoformat(),
                parent_ids=[],
                fallacies=self._identify_node_fallacies(claim, analysis),
                strength=analysis.get("reasoning_strength", "unknown")
            )
            self.argument_nodes.append(node)
        
        # Create nodes for assumptions
        for i, assumption in enumerate(assumptions):
            node_id = f"{step_id}_assumption_{i}"
            node = ArgumentNode(
                id=node_id,
                content=assumption,
                type="assumption",
                confidence=0.5,  # Assumptions are typically unstated
                timestamp=datetime.now().isoformat(),
                parent_ids=[],
                fallacies=[],
                strength="unknown"
            )
            self.argument_nodes.append(node)
    
    def _identify_intervention_points(self, analysis: Dict[str, Any]) -> List[str]:
        """Identify specific points where intervention would be most effective"""
        intervention_points = []
        
        # Check for fallacies
        fallacies = analysis.get("fallacies", [])
        if fallacies:
            intervention_points.append(f"Address fallacies: {', '.join(fallacies)}")
        
        # Check for unstated assumptions
        assumptions = analysis.get("assumptions", [])
        if assumptions:
            intervention_points.append(f"Explore assumptions: {', '.join(assumptions[:2])}")
        
        # Check for contradictions
        contradictions = analysis.get("contradictions", [])
        if contradictions:
            intervention_points.append(f"Resolve contradictions: {', '.join(contradictions)}")
        
        # Check for weak evidence
        evidence_quality = analysis.get("evidence_quality", "unknown")
        if evidence_quality == "weak":
            intervention_points.append("Strengthen evidence or reasoning")
        
        # Check for emotional barriers
        emotional_tone = analysis.get("emotional_tone", "neutral")
        if emotional_tone == "defensive":
            intervention_points.append("Address defensive tone - encourage openness")
        
        return intervention_points
    
    def _assess_confidence(self, claim: str, analysis: Dict[str, Any]) -> float:
        """Assess the confidence level of a claim based on various factors"""
        confidence = 0.5  # Base confidence
        
        # Adjust based on evidence quality
        evidence_quality = analysis.get("evidence_quality", "unknown")
        if evidence_quality == "strong":
            confidence += 0.3
        elif evidence_quality == "weak":
            confidence -= 0.2
        
        # Adjust based on reasoning strength
        reasoning_strength = analysis.get("reasoning_strength", "unknown")
        if reasoning_strength == "strong":
            confidence += 0.2
        elif reasoning_strength == "weak":
            confidence -= 0.3
        
        # Adjust based on fallacies
        fallacies = analysis.get("fallacies", [])
        confidence -= len(fallacies) * 0.1
        
        return max(0.0, min(1.0, confidence))
    
    def _identify_node_fallacies(self, claim: str, analysis: Dict[str, Any]) -> List[str]:
        """Identify specific fallacies in a claim"""
        # This is a simplified version - in practice, you'd use more sophisticated NLP
        fallacies = []
        claim_lower = claim.lower()
        
        # Simple pattern matching for common fallacies
        if "always" in claim_lower or "never" in claim_lower:
            fallacies.append("overgeneralization")
        
        if "everyone knows" in claim_lower or "obviously" in claim_lower:
            fallacies.append("appeal to common knowledge")
        
        if "because" in claim_lower and claim_lower.count("because") > 1:
            fallacies.append("circular reasoning")
        
        return fallacies
    
    def _update_fallacy_counts(self, fallacies: List[str]):
        """Update running count of different types of fallacies"""
        for fallacy in fallacies:
            self.fallacy_counts[fallacy] = self.fallacy_counts.get(fallacy, 0) + 1
    
    def _check_contradictions(self, response: str, analysis: Dict[str, Any]):
        """Check for contradictions with previous statements"""
        contradictions = analysis.get("contradictions", [])
        
        if contradictions:
            contradiction_entry = {
                "timestamp": datetime.now().isoformat(),
                "contradictions": contradictions,
                "response": response[:100] + "..." if len(response) > 100 else response,
                "step_id": f"step_{self.step_counter}"
            }
            self.contradiction_log.append(contradiction_entry)
    
    def _update_assumption_chain(self, assumptions: List[str]):
        """Track the chain of assumptions made by the student"""
        for assumption in assumptions:
            if assumption not in self.assumption_chain:
                self.assumption_chain.append(assumption)
    
    def get_current_state(self) -> Dict[str, Any]:
        """Get current state of the reasoning trace"""
        return {
            "total_steps": len(self.reasoning_steps),
            "argument_nodes": len(self.argument_nodes),
            "fallacy_counts": self.fallacy_counts,
            "assumption_chain": self.assumption_chain,
            "contradictions": len(self.contradiction_log),
            "recent_intervention_points": self._get_recent_intervention_points(),
            "reasoning_evolution": self._analyze_reasoning_evolution()
        }
    
    def _get_recent_intervention_points(self) -> List[str]:
        """Get intervention points from recent steps"""
        if not self.reasoning_steps:
            return []
        
        recent_steps = self.reasoning_steps[-3:]  # Last 3 steps
        all_points = []
        for step in recent_steps:
            all_points.extend(step.intervention_points)
        
        return all_points[:5]  # Return top 5 most recent
    
    def _analyze_reasoning_evolution(self) -> Dict[str, Any]:
        """Analyze how the student's reasoning has evolved"""
        if len(self.reasoning_steps) < 2:
            return {"evolution": "insufficient_data"}
        
        # Compare first and last few steps
        early_steps = self.reasoning_steps[:2]
        recent_steps = self.reasoning_steps[-2:]
        
        early_fallacies = sum(len(step.analysis.get("fallacies", [])) for step in early_steps)
        recent_fallacies = sum(len(step.analysis.get("fallacies", [])) for step in recent_steps)
        
        early_assumptions = sum(len(step.analysis.get("assumptions", [])) for step in early_steps)
        recent_assumptions = sum(len(step.analysis.get("assumptions", [])) for step in recent_steps)
        
        return {
            "fallacy_trend": "improving" if recent_fallacies < early_fallacies else "concerning",
            "assumption_trend": "more_explicit" if recent_assumptions > early_assumptions else "stable",
            "overall_progress": self._assess_overall_progress()
        }
    
    def _assess_overall_progress(self) -> str:
        """Assess overall progress in reasoning quality"""
        if len(self.reasoning_steps) < 3:
            return "early_stage"
        
        # Look at trend in reasoning strength
        recent_strengths = [
            step.analysis.get("reasoning_strength", "unknown")
            for step in self.reasoning_steps[-3:]
        ]
        
        strong_count = recent_strengths.count("strong")
        weak_count = recent_strengths.count("weak")
        
        if strong_count > weak_count:
            return "improving"
        elif weak_count > strong_count:
            return "declining"
        else:
            return "stable"
    
    def get_detailed_analysis(self) -> Dict[str, Any]:
        """Get detailed analysis of the reasoning trace"""
        return {
            "reasoning_steps": [asdict(step) for step in self.reasoning_steps],
            "argument_nodes": [asdict(node) for node in self.argument_nodes],
            "fallacy_analysis": self._analyze_fallacy_patterns(),
            "assumption_analysis": self._analyze_assumption_patterns(),
            "contradiction_analysis": self._analyze_contradiction_patterns(),
            "intervention_recommendations": self._generate_intervention_recommendations()
        }
    
    def _analyze_fallacy_patterns(self) -> Dict[str, Any]:
        """Analyze patterns in fallacy usage"""
        if not self.fallacy_counts:
            return {"total_fallacies": 0, "most_common": [], "patterns": []}
        
        total_fallacies = sum(self.fallacy_counts.values())
        most_common = sorted(
            self.fallacy_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:3]
        
        return {
            "total_fallacies": total_fallacies,
            "most_common": most_common,
            "fallacy_rate": total_fallacies / len(self.reasoning_steps) if self.reasoning_steps else 0
        }
    
    def _analyze_assumption_patterns(self) -> Dict[str, Any]:
        """Analyze patterns in assumption usage"""
        return {
            "total_assumptions": len(self.assumption_chain),
            "assumption_chain": self.assumption_chain,
            "assumption_explicitness": self._assess_assumption_explicitness()
        }
    
    def _assess_assumption_explicitness(self) -> str:
        """Assess how explicit the student is about their assumptions"""
        if not self.reasoning_steps:
            return "unknown"
        
        explicit_assumptions = sum(
            len(step.analysis.get("assumptions", []))
            for step in self.reasoning_steps
        )
        
        if explicit_assumptions > len(self.reasoning_steps) * 0.5:
            return "high"
        elif explicit_assumptions > len(self.reasoning_steps) * 0.2:
            return "moderate"
        else:
            return "low"
    
    def _analyze_contradiction_patterns(self) -> Dict[str, Any]:
        """Analyze patterns in contradictions"""
        return {
            "total_contradictions": len(self.contradiction_log),
            "contradiction_rate": len(self.contradiction_log) / len(self.reasoning_steps) if self.reasoning_steps else 0,
            "recent_contradictions": self.contradiction_log[-3:] if self.contradiction_log else []
        }
    
    def _generate_intervention_recommendations(self) -> List[Dict[str, Any]]:
        """Generate specific recommendations for intervention"""
        recommendations = []
        
        # Fallacy-based recommendations
        if self.fallacy_counts:
            most_common_fallacy = max(self.fallacy_counts.items(), key=lambda x: x[1])
            recommendations.append({
                "type": "fallacy_focus",
                "priority": "high",
                "description": f"Focus on addressing {most_common_fallacy[0]} (appears {most_common_fallacy[1]} times)",
                "suggested_questions": self._get_fallacy_questions(most_common_fallacy[0])
            })
        
        # Assumption-based recommendations
        if len(self.assumption_chain) > 3:
            recommendations.append({
                "type": "assumption_exploration",
                "priority": "medium",
                "description": "Student has made many assumptions - encourage explicit examination",
                "suggested_questions": [
                    "What assumptions are you making here?",
                    "How might someone with different assumptions see this?",
                    "What evidence supports these assumptions?"
                ]
            })
        
        # Contradiction-based recommendations
        if self.contradiction_log:
            recommendations.append({
                "type": "contradiction_resolution",
                "priority": "high",
                "description": "Student has made contradictory statements - help resolve them",
                "suggested_questions": [
                    "I notice you said X earlier, but now you're saying Y. Can you help me understand?",
                    "How do these two ideas fit together?",
                    "What changed your thinking between these statements?"
                ]
            })
        
        return recommendations
    
    def _get_fallacy_questions(self, fallacy_type: str) -> List[str]:
        """Get specific questions to address a particular fallacy type"""
        fallacy_questions = {
            "overgeneralization": [
                "Is this always true, or are there exceptions?",
                "What evidence would contradict this statement?",
                "How might this vary in different situations?"
            ],
            "appeal to common knowledge": [
                "What makes this knowledge 'common'?",
                "How do we know this is true?",
                "What evidence supports this claim?"
            ],
            "circular reasoning": [
                "How do you know that premise is true?",
                "What independent evidence supports this conclusion?",
                "Aren't you assuming what you're trying to prove?"
            ]
        }
        
        return fallacy_questions.get(fallacy_type, [
            "Can you explain your reasoning step by step?",
            "What evidence supports this claim?",
            "How do you know this is true?"
        ])