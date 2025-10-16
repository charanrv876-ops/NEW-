"""
Reasoning Trace System - Maps student's argument and identifies intervention points
Tracks the evolution of reasoning throughout the dialogue
"""

from typing import List, Dict, Any
from datetime import datetime
import re


class ReasoningTrace:
    """
    Tracks and analyzes the reasoning structure of student arguments
    Identifies assumptions, contradictions, and areas for intervention
    """
    
    def __init__(self, topic_id: str):
        self.topic_id = topic_id
        self.statements = []
        self.assumptions = []
        self.contradictions = []
        self.reasoning_chain = []
        self.depth_levels = []
        
    def analyze_statement(self, statement: str) -> Dict[str, Any]:
        """
        Analyze a student statement and update the reasoning trace
        Returns analysis with intervention points
        """
        
        # Store the statement
        statement_entry = {
            'content': statement,
            'timestamp': datetime.now().isoformat(),
            'turn': len(self.statements) + 1
        }
        
        # Detect reasoning patterns
        reasoning_type = self._identify_reasoning_type(statement)
        
        # Extract assumptions
        detected_assumptions = self._extract_assumptions(statement)
        self.assumptions.extend(detected_assumptions)
        
        # Check for contradictions with previous statements
        detected_contradictions = self._check_contradictions(statement)
        if detected_contradictions:
            self.contradictions.extend(detected_contradictions)
        
        # Assess depth level
        depth_level = self._assess_depth(statement)
        self.depth_levels.append(depth_level)
        
        # Add to reasoning chain
        self.reasoning_chain.append({
            'statement': statement,
            'reasoning_type': reasoning_type,
            'assumptions': detected_assumptions,
            'depth': depth_level
        })
        
        statement_entry.update({
            'reasoning_type': reasoning_type,
            'assumptions': detected_assumptions,
            'depth_level': depth_level
        })
        
        self.statements.append(statement_entry)
        
        return {
            'reasoning_type': reasoning_type,
            'assumptions': detected_assumptions,
            'contradictions': detected_contradictions,
            'depth_level': depth_level,
            'intervention_points': self._identify_intervention_points(statement_entry)
        }
    
    def _identify_reasoning_type(self, statement: str) -> str:
        """Identify the type of reasoning used"""
        
        statement_lower = statement.lower()
        
        # Deductive reasoning patterns
        if any(word in statement_lower for word in ['therefore', 'thus', 'hence', 'consequently']):
            return 'deductive'
        
        # Inductive reasoning patterns
        if any(word in statement_lower for word in ['probably', 'likely', 'usually', 'generally', 'most']):
            return 'inductive'
        
        # Analogical reasoning
        if any(phrase in statement_lower for phrase in ['like', 'similar to', 'just as', 'analogous to']):
            return 'analogical'
        
        # Appeal to authority
        if any(phrase in statement_lower for phrase in ['experts say', 'studies show', 'according to']):
            return 'appeal_to_authority'
        
        # Normative reasoning
        if any(word in statement_lower for word in ['should', 'ought', 'must', 'right', 'wrong']):
            return 'normative'
        
        # Definition/conceptual
        if any(word in statement_lower for word in ['means', 'defined as', 'is when', 'refers to']):
            return 'definitional'
        
        return 'unclear'
    
    def _extract_assumptions(self, statement: str) -> List[str]:
        """Extract unstated assumptions from the statement"""
        
        assumptions = []
        statement_lower = statement.lower()
        
        # Check for common assumption patterns
        
        # Causal assumptions (X causes Y without justification)
        if any(word in statement_lower for word in ['because', 'causes', 'leads to', 'results in']):
            if 'evidence' not in statement_lower and 'shown' not in statement_lower:
                assumptions.append("Assumes causal relationship without providing evidence")
        
        # Universal generalizations
        if any(word in statement_lower for word in ['always', 'never', 'everyone', 'no one', 'all']):
            assumptions.append("Makes universal claim without acknowledging exceptions")
        
        # Value assumptions
        if any(word in statement_lower for word in ['good', 'bad', 'right', 'wrong', 'should', 'ought']):
            if 'why' not in statement_lower and 'because' not in statement_lower:
                assumptions.append("Assumes shared values without justification")
        
        # Binary thinking
        if any(phrase in statement_lower for phrase in ['either', 'or', 'only two']):
            assumptions.append("May be presenting false dichotomy")
        
        # Nature assumptions
        if any(phrase in statement_lower for phrase in ['natural', 'human nature', 'just how']):
            assumptions.append("Appeals to nature without examining if natural equals good/right")
        
        # Authority assumptions
        if any(phrase in statement_lower for phrase in ['obvious', 'clearly', 'everyone knows']):
            assumptions.append("Assumes claim is self-evident without argument")
        
        return assumptions
    
    def _check_contradictions(self, current_statement: str) -> List[Dict[str, str]]:
        """Check for contradictions with previous statements"""
        
        contradictions = []
        current_lower = current_statement.lower()
        
        # Look for direct contradictions in key terms
        for prev in self.statements[-3:]:  # Check last 3 statements
            prev_lower = prev['content'].lower()
            
            # Check for contradictory positions
            contradiction_pairs = [
                (['always', 'must', 'necessarily'], ['sometimes', 'might', 'could']),
                (['objective', 'universal'], ['subjective', 'relative']),
                (['free will', 'choice'], ['determined', 'no choice']),
                (['equal', 'same'], ['unequal', 'different']),
            ]
            
            for positive_terms, negative_terms in contradiction_pairs:
                has_positive_now = any(term in current_lower for term in positive_terms)
                has_negative_now = any(term in current_lower for term in negative_terms)
                has_positive_before = any(term in prev_lower for term in positive_terms)
                has_negative_before = any(term in prev_lower for term in negative_terms)
                
                if (has_positive_now and has_negative_before) or (has_negative_now and has_positive_before):
                    contradictions.append({
                        'current': current_statement[:100],
                        'previous': prev['content'][:100],
                        'type': 'position_shift'
                    })
        
        return contradictions
    
    def _assess_depth(self, statement: str) -> str:
        """Assess the depth of reasoning in the statement"""
        
        statement_lower = statement.lower()
        depth_score = 0
        
        # Indicators of deeper thinking
        depth_indicators = [
            ('questions own position', ['however', 'on the other hand', 'but what if']),
            ('acknowledges complexity', ['complex', 'nuanced', 'depends on', 'context']),
            ('considers counterarguments', ['although', 'even though', 'critics might say']),
            ('examines implications', ['this means', 'implies', 'follows that', 'consequence']),
            ('seeks definitions', ['what do we mean by', 'define', 'how do we understand']),
            ('explores assumptions', ['assumes', 'presupposes', 'takes for granted'])
        ]
        
        for indicator_type, keywords in depth_indicators:
            if any(keyword in statement_lower for keyword in keywords):
                depth_score += 1
        
        # Length and complexity
        if len(statement.split()) > 30:
            depth_score += 1
        
        if depth_score >= 4:
            return 'deep'
        elif depth_score >= 2:
            return 'moderate'
        else:
            return 'surface'
    
    def _identify_intervention_points(self, statement_entry: Dict) -> List[str]:
        """Identify specific points where the tutor should intervene"""
        
        intervention_points = []
        
        # Intervene on assumptions
        if statement_entry['assumptions']:
            intervention_points.append('unstated_assumptions')
        
        # Intervene on shallow reasoning
        if statement_entry['depth_level'] == 'surface' and len(self.statements) > 3:
            intervention_points.append('needs_deeper_analysis')
        
        # Intervene on unclear reasoning
        if statement_entry['reasoning_type'] == 'unclear':
            intervention_points.append('clarify_reasoning')
        
        # Intervene on contradictions
        if any(c['current'][:50] in statement_entry['content'][:50] for c in self.contradictions[-2:]):
            intervention_points.append('explore_contradiction')
        
        return intervention_points
    
    def get_progress(self) -> Dict[str, Any]:
        """Get current progress metrics"""
        
        if not self.depth_levels:
            return {'depth_trend': 'starting', 'engagement': 'initial'}
        
        # Calculate depth trend
        recent_depth = self.depth_levels[-3:] if len(self.depth_levels) >= 3 else self.depth_levels
        depth_score = sum(2 if d == 'deep' else 1 if d == 'moderate' else 0 for d in recent_depth)
        depth_trend = 'improving' if depth_score > len(recent_depth) else 'steady'
        
        return {
            'depth_trend': depth_trend,
            'total_turns': len(self.statements),
            'assumptions_identified': len(self.assumptions),
            'contradictions_found': len(self.contradictions)
        }
    
    def get_evolution_summary(self) -> str:
        """Get a summary of how reasoning has evolved"""
        
        if not self.statements:
            return "No statements yet"
        
        summary = []
        summary.append(f"Total statements: {len(self.statements)}")
        summary.append(f"Reasoning types used: {', '.join(set(s['reasoning_type'] for s in self.statements))}")
        summary.append(f"Depth progression: {' -> '.join(self.depth_levels)}")
        summary.append(f"Assumptions identified: {len(self.assumptions)}")
        
        if self.contradictions:
            summary.append(f"Contradictions explored: {len(self.contradictions)}")
        
        return "\n".join(summary)
    
    def get_depth_score(self) -> float:
        """Calculate overall depth score for the session"""
        
        if not self.depth_levels:
            return 0.0
        
        score = sum(1.0 if d == 'deep' else 0.5 if d == 'moderate' else 0.0 for d in self.depth_levels)
        return score / len(self.depth_levels)
    
    def get_all_assumptions(self) -> List[str]:
        """Get all identified assumptions"""
        return self.assumptions
    
    def get_contradictions(self) -> List[Dict]:
        """Get all identified contradictions"""
        return self.contradictions
