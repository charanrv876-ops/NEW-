"""
Reasoning Engine for the Socratic Dialogue Tutor
Analyzes student responses and maintains reasoning trace
"""

import json
import re
from typing import List, Dict, Any, Optional
from datetime import datetime
import asyncio

from ..models.dialogue_models import ReasoningTrace, ArgumentStructure, LogicalFallacy


class ReasoningEngine:
    """
    Core engine for analyzing student reasoning and maintaining dialogue trace
    """
    
    def __init__(self):
        self.fallacy_patterns = self._initialize_fallacy_patterns()
        self.assumption_indicators = self._initialize_assumption_indicators()
        self.logical_connectors = self._initialize_logical_connectors()
    
    def _initialize_fallacy_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Initialize patterns for detecting common logical fallacies"""
        return {
            "ad_hominem": {
                "patterns": [
                    r"you are (just|only|simply)",
                    r"people like you",
                    r"that's typical of",
                    r"coming from someone who"
                ],
                "description": "Attacking the person rather than their argument",
                "severity": "medium"
            },
            "straw_man": {
                "patterns": [
                    r"so you're saying",
                    r"what you really mean is",
                    r"you think that all",
                    r"your position is that everyone"
                ],
                "description": "Misrepresenting someone's argument to make it easier to attack",
                "severity": "high"
            },
            "false_dichotomy": {
                "patterns": [
                    r"either .+ or .+",
                    r"you have to choose",
                    r"it's (black and white|all or nothing)",
                    r"there are only two"
                ],
                "description": "Presenting only two options when more exist",
                "severity": "medium"
            },
            "appeal_to_authority": {
                "patterns": [
                    r"experts say",
                    r"studies show",
                    r"everyone knows",
                    r"it's been proven"
                ],
                "description": "Using authority as evidence without proper justification",
                "severity": "low"
            },
            "hasty_generalization": {
                "patterns": [
                    r"all .+ are",
                    r"every .+ does",
                    r"always",
                    r"never"
                ],
                "description": "Drawing broad conclusions from limited examples",
                "severity": "medium"
            },
            "circular_reasoning": {
                "patterns": [
                    r"because it is",
                    r"that's just how it is",
                    r"it's true because",
                    r"obviously"
                ],
                "description": "Using the conclusion as evidence for itself",
                "severity": "high"
            }
        }
    
    def _initialize_assumption_indicators(self) -> List[str]:
        """Initialize indicators of unstated assumptions"""
        return [
            "obviously", "clearly", "everyone knows", "it's common sense",
            "naturally", "of course", "without question", "undoubtedly",
            "it goes without saying", "needless to say"
        ]
    
    def _initialize_logical_connectors(self) -> Dict[str, List[str]]:
        """Initialize logical connectors for argument structure analysis"""
        return {
            "causal": ["because", "since", "due to", "as a result", "therefore", "thus", "hence"],
            "conditional": ["if", "unless", "provided that", "assuming", "given that"],
            "contrast": ["but", "however", "although", "despite", "nevertheless", "on the other hand"],
            "addition": ["and", "also", "furthermore", "moreover", "in addition", "besides"],
            "conclusion": ["therefore", "thus", "consequently", "as a result", "in conclusion"]
        }
    
    async def analyze_student_response(
        self, 
        response: str, 
        dialogue_history: List[Dict[str, Any]], 
        reasoning_trace: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Comprehensive analysis of student's response
        """
        analysis = {
            "timestamp": datetime.now().isoformat(),
            "response": response,
            "fallacies": [],
            "assumptions": [],
            "argument_structure": {},
            "contradictions": [],
            "patterns": [],
            "intervention_points": [],
            "trace_entry": {}
        }
        
        # Detect logical fallacies
        analysis["fallacies"] = await self._detect_fallacies(response)
        
        # Identify unstated assumptions
        analysis["assumptions"] = await self._identify_assumptions(response)
        
        # Analyze argument structure
        analysis["argument_structure"] = await self._analyze_argument_structure(response)
        
        # Check for contradictions with previous statements
        analysis["contradictions"] = await self._check_contradictions(response, dialogue_history)
        
        # Identify reasoning patterns
        analysis["patterns"] = await self._identify_reasoning_patterns(response, reasoning_trace)
        
        # Determine intervention points
        analysis["intervention_points"] = await self._determine_intervention_points(analysis)
        
        # Create reasoning trace entry
        analysis["trace_entry"] = self._create_trace_entry(analysis)
        
        return analysis
    
    async def _detect_fallacies(self, response: str) -> List[Dict[str, Any]]:
        """Detect logical fallacies in student response"""
        detected_fallacies = []
        response_lower = response.lower()
        
        for fallacy_name, fallacy_data in self.fallacy_patterns.items():
            for pattern in fallacy_data["patterns"]:
                if re.search(pattern, response_lower):
                    detected_fallacies.append({
                        "name": fallacy_name.replace("_", " ").title(),
                        "description": fallacy_data["description"],
                        "severity": fallacy_data["severity"],
                        "example": self._extract_fallacy_context(response, pattern),
                        "intervention_suggestion": self._get_fallacy_intervention(fallacy_name)
                    })
        
        return detected_fallacies
    
    async def _identify_assumptions(self, response: str) -> List[str]:
        """Identify unstated assumptions in the response"""
        assumptions = []
        response_lower = response.lower()
        
        # Check for assumption indicators
        for indicator in self.assumption_indicators:
            if indicator in response_lower:
                # Extract the statement following the indicator
                pattern = rf"{re.escape(indicator)}\s+(.+?)(?:\.|,|;|$)"
                matches = re.findall(pattern, response_lower)
                for match in matches:
                    assumptions.append(f"Assumes: {match.strip()}")
        
        # Look for implicit assumptions in causal statements
        causal_patterns = [
            r"(.+) causes (.+)",
            r"(.+) leads to (.+)",
            r"if (.+) then (.+)",
            r"(.+) results in (.+)"
        ]
        
        for pattern in causal_patterns:
            matches = re.findall(pattern, response_lower)
            for match in matches:
                assumptions.append(f"Assumes causal relationship: {match[0].strip()} → {match[1].strip()}")
        
        return assumptions
    
    async def _analyze_argument_structure(self, response: str) -> Dict[str, Any]:
        """Analyze the logical structure of the argument"""
        structure = {
            "premises": [],
            "conclusion": "",
            "logical_flow": [],
            "strength": "weak"  # weak, moderate, strong
        }
        
        sentences = [s.strip() for s in response.split('.') if s.strip()]
        
        # Identify conclusion indicators
        conclusion_indicators = ["therefore", "thus", "hence", "so", "consequently", "in conclusion"]
        
        for i, sentence in enumerate(sentences):
            sentence_lower = sentence.lower()
            
            # Check if this sentence contains a conclusion
            has_conclusion_indicator = any(indicator in sentence_lower for indicator in conclusion_indicators)
            
            if has_conclusion_indicator or i == len(sentences) - 1:
                structure["conclusion"] = sentence
            else:
                structure["premises"].append(sentence)
        
        # Analyze logical flow
        structure["logical_flow"] = self._trace_logical_flow(sentences)
        
        # Assess argument strength
        structure["strength"] = self._assess_argument_strength(structure)
        
        return structure
    
    async def _check_contradictions(self, response: str, dialogue_history: List[Dict[str, Any]]) -> List[str]:
        """Check for contradictions with previous statements"""
        contradictions = []
        
        # Extract key claims from current response
        current_claims = self._extract_claims(response)
        
        # Compare with previous student statements
        for message in dialogue_history:
            if message.get("role") == "student":
                previous_claims = self._extract_claims(message["content"])
                
                # Simple contradiction detection (can be enhanced with NLP)
                for current_claim in current_claims:
                    for previous_claim in previous_claims:
                        if self._are_contradictory(current_claim, previous_claim):
                            contradictions.append(
                                f"Current: '{current_claim}' contradicts previous: '{previous_claim}'"
                            )
        
        return contradictions
    
    async def _identify_reasoning_patterns(self, response: str, reasoning_trace: List[Dict[str, Any]]) -> List[str]:
        """Identify patterns in student's reasoning over time"""
        patterns = []
        
        # Analyze current response patterns
        if "always" in response.lower() or "never" in response.lower():
            patterns.append("Tendency toward absolute statements")
        
        if len([word for word in response.split() if word.lower() in ["feel", "think", "believe"]]) > 2:
            patterns.append("Relies heavily on personal beliefs rather than evidence")
        
        if "everyone" in response.lower() or "no one" in response.lower():
            patterns.append("Makes broad generalizations about groups")
        
        # Analyze patterns over time from reasoning trace
        if len(reasoning_trace) >= 3:
            recent_fallacies = []
            for trace in reasoning_trace[-3:]:
                if "fallacies" in trace:
                    recent_fallacies.extend([f["name"] for f in trace["fallacies"]])
            
            if len(set(recent_fallacies)) < len(recent_fallacies):
                patterns.append("Repeating similar logical errors")
        
        return patterns
    
    async def _determine_intervention_points(self, analysis: Dict[str, Any]) -> List[str]:
        """Determine where and how to intervene in the student's reasoning"""
        intervention_points = []
        
        # High-severity fallacies need immediate intervention
        high_severity_fallacies = [f for f in analysis["fallacies"] if f["severity"] == "high"]
        if high_severity_fallacies:
            intervention_points.append("Address critical logical fallacy")
        
        # Multiple assumptions suggest need for clarification
        if len(analysis["assumptions"]) >= 2:
            intervention_points.append("Challenge unstated assumptions")
        
        # Contradictions need resolution
        if analysis["contradictions"]:
            intervention_points.append("Explore contradiction in reasoning")
        
        # Weak argument structure needs strengthening
        if analysis["argument_structure"].get("strength") == "weak":
            intervention_points.append("Guide toward stronger argument structure")
        
        return intervention_points
    
    def _create_trace_entry(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Create a reasoning trace entry for this analysis"""
        return {
            "timestamp": analysis["timestamp"],
            "student_statement": analysis["response"],
            "identified_assumptions": analysis["assumptions"],
            "logical_structure": analysis["argument_structure"],
            "fallacies_detected": analysis["fallacies"],
            "intervention_points": analysis["intervention_points"],
            "reasoning_quality_score": self._calculate_reasoning_score(analysis)
        }
    
    def _extract_fallacy_context(self, response: str, pattern: str) -> str:
        """Extract context around detected fallacy"""
        match = re.search(pattern, response.lower())
        if match:
            start = max(0, match.start() - 20)
            end = min(len(response), match.end() + 20)
            return response[start:end].strip()
        return ""
    
    def _get_fallacy_intervention(self, fallacy_name: str) -> str:
        """Get intervention suggestion for specific fallacy"""
        interventions = {
            "ad_hominem": "Ask student to focus on the argument rather than the person",
            "straw_man": "Ask student to restate the original position accurately",
            "false_dichotomy": "Guide student to consider additional options",
            "appeal_to_authority": "Ask for reasoning behind the authority's position",
            "hasty_generalization": "Ask for more examples or counter-examples",
            "circular_reasoning": "Ask student to provide independent evidence"
        }
        return interventions.get(fallacy_name, "Guide student to examine their reasoning")
    
    def _trace_logical_flow(self, sentences: List[str]) -> List[Dict[str, str]]:
        """Trace the logical flow between sentences"""
        flow = []
        
        for i in range(len(sentences) - 1):
            current = sentences[i]
            next_sentence = sentences[i + 1]
            
            # Determine relationship type
            relationship = "sequential"  # default
            
            for conn_type, connectors in self.logical_connectors.items():
                if any(conn in next_sentence.lower() for conn in connectors):
                    relationship = conn_type
                    break
            
            flow.append({
                "from": current[:50] + "..." if len(current) > 50 else current,
                "to": next_sentence[:50] + "..." if len(next_sentence) > 50 else next_sentence,
                "relationship": relationship
            })
        
        return flow
    
    def _assess_argument_strength(self, structure: Dict[str, Any]) -> str:
        """Assess the strength of the argument structure"""
        score = 0
        
        # Check for premises
        if len(structure["premises"]) >= 2:
            score += 2
        elif len(structure["premises"]) == 1:
            score += 1
        
        # Check for clear conclusion
        if structure["conclusion"]:
            score += 1
        
        # Check for logical flow
        if len(structure["logical_flow"]) > 0:
            score += 1
        
        # Assess overall strength
        if score >= 4:
            return "strong"
        elif score >= 2:
            return "moderate"
        else:
            return "weak"
    
    def _extract_claims(self, text: str) -> List[str]:
        """Extract key claims from text"""
        # Simple claim extraction - can be enhanced with NLP
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        
        # Filter out questions and focus on declarative statements
        claims = []
        for sentence in sentences:
            if not sentence.endswith('?') and len(sentence.split()) >= 4:
                claims.append(sentence)
        
        return claims
    
    def _are_contradictory(self, claim1: str, claim2: str) -> bool:
        """Simple contradiction detection"""
        # Basic contradiction patterns
        contradiction_pairs = [
            ("is", "is not"), ("are", "are not"), ("can", "cannot"),
            ("should", "should not"), ("will", "will not"), ("always", "never")
        ]
        
        claim1_lower = claim1.lower()
        claim2_lower = claim2.lower()
        
        for pos, neg in contradiction_pairs:
            if pos in claim1_lower and neg in claim2_lower:
                return True
            if neg in claim1_lower and pos in claim2_lower:
                return True
        
        return False
    
    def _calculate_reasoning_score(self, analysis: Dict[str, Any]) -> float:
        """Calculate a reasoning quality score (0.0 to 1.0)"""
        score = 1.0
        
        # Deduct for fallacies
        for fallacy in analysis["fallacies"]:
            if fallacy["severity"] == "high":
                score -= 0.3
            elif fallacy["severity"] == "medium":
                score -= 0.2
            else:
                score -= 0.1
        
        # Deduct for excessive assumptions
        score -= min(0.2, len(analysis["assumptions"]) * 0.05)
        
        # Deduct for contradictions
        score -= len(analysis["contradictions"]) * 0.15
        
        # Bonus for strong argument structure
        if analysis["argument_structure"].get("strength") == "strong":
            score += 0.1
        
        return max(0.0, min(1.0, score))