"""
Logical Fallacy Detector - Identifies common logical fallacies in student reasoning
Provides educational feedback on reasoning errors
"""

from typing import List, Dict
import re


class FallacyDetector:
    """
    Detects logical fallacies and reasoning errors in student statements
    Provides context-aware identification of flawed reasoning patterns
    """
    
    def __init__(self):
        self.fallacy_patterns = self._initialize_fallacy_patterns()
    
    def _initialize_fallacy_patterns(self) -> Dict[str, Dict]:
        """Initialize patterns for detecting various logical fallacies"""
        
        return {
            'ad_hominem': {
                'patterns': [
                    r'\b(you|people who|those who).*\b(stupid|ignorant|biased|uneducated)\b',
                    r'\bcan\'t trust\b.*\bbecause\b.*\b(is|are)\b',
                ],
                'keywords': ['you are', 'people who believe', 'ignorant', 'biased'],
                'description': 'Attacking the person instead of the argument',
                'severity': 'high'
            },
            'straw_man': {
                'patterns': [
                    r'\bso you\'re saying\b',
                    r'\byou think\b.*\b(all|every|never)\b',
                ],
                'keywords': ['so you\'re saying', 'you think', 'you believe'],
                'description': 'Misrepresenting an argument to make it easier to attack',
                'severity': 'high'
            },
            'false_dichotomy': {
                'patterns': [
                    r'\b(either|only two).*\bor\b',
                    r'\bmust be\b.*\bor\b',
                ],
                'keywords': ['either', 'or', 'only two options', 'must be one or'],
                'description': 'Presenting only two options when more exist',
                'severity': 'medium'
            },
            'appeal_to_nature': {
                'patterns': [
                    r'\bnatural\b.*\b(good|better|right)\b',
                    r'\b(good|right)\b.*\bnatural\b',
                    r'\bhuman nature\b.*\b(so|therefore|thus)\b',
                ],
                'keywords': ['natural is', 'naturally', 'human nature', 'way nature intended'],
                'description': 'Assuming natural equals good or right',
                'severity': 'medium'
            },
            'appeal_to_tradition': {
                'patterns': [
                    r'\balways been\b.*\bso\b',
                    r'\btraditionally\b.*\b(right|good|correct)\b',
                ],
                'keywords': ['always been', 'tradition', 'traditionally', 'the way we\'ve always'],
                'description': 'Arguing something is right because it\'s traditional',
                'severity': 'medium'
            },
            'appeal_to_popularity': {
                'patterns': [
                    r'\beveryone\b.*\b(believes|knows|thinks)\b',
                    r'\bmost people\b.*\b(so|therefore)\b',
                ],
                'keywords': ['everyone', 'most people', 'popular', 'majority'],
                'description': 'Arguing something is true because many believe it',
                'severity': 'medium'
            },
            'appeal_to_emotion': {
                'patterns': [
                    r'\bimagine if\b.*\b(child|mother|family)\b',
                    r'\bhow would you feel\b',
                ],
                'keywords': ['imagine if', 'how would you feel', 'think of the'],
                'description': 'Using emotional appeals instead of logical arguments',
                'severity': 'medium'
            },
            'slippery_slope': {
                'patterns': [
                    r'\bif we\b.*\bthen\b.*\bthen\b.*\bthen\b',
                    r'\bwill lead to\b.*\band eventually\b',
                ],
                'keywords': ['will lead to', 'next thing', 'eventually', 'slippery slope'],
                'description': 'Arguing that one step will lead to extreme consequences',
                'severity': 'medium'
            },
            'hasty_generalization': {
                'patterns': [
                    r'\ball\b.*\b(are|do|have)\b',
                    r'\bevery\b.*\b(is|are)\b',
                    r'\bnone\b.*\b(are|do|have)\b',
                ],
                'keywords': ['all', 'every', 'none', 'always', 'never'],
                'description': 'Drawing broad conclusion from limited evidence',
                'severity': 'medium'
            },
            'circular_reasoning': {
                'patterns': [
                    r'\bbecause\b.*\b(it is|that\'s|which is)\b',
                ],
                'keywords': ['because it is', 'that\'s what it', 'by definition'],
                'description': 'Using the conclusion as a premise (begging the question)',
                'severity': 'high'
            },
            'false_cause': {
                'patterns': [
                    r'\b(causes|leads to|results in)\b',
                    r'\bafter\b.*\b(so|therefore|thus)\b',
                ],
                'keywords': ['causes', 'because of', 'leads to', 'results in'],
                'description': 'Assuming correlation implies causation',
                'severity': 'high'
            },
            'appeal_to_ignorance': {
                'patterns': [
                    r'\bno evidence\b.*\b(so|therefore|thus)\b',
                    r'\bcan\'t prove\b.*\b(so|must be)\b',
                ],
                'keywords': ['no evidence', 'can\'t prove', 'hasn\'t been disproven'],
                'description': 'Claiming something is true because it hasn\'t been proven false',
                'severity': 'medium'
            },
            'red_herring': {
                'patterns': [
                    r'\bbut what about\b',
                    r'\bthe real issue is\b',
                ],
                'keywords': ['but what about', 'real issue', 'let\'s talk about'],
                'description': 'Introducing irrelevant information to distract',
                'severity': 'low'
            },
            'appeal_to_authority': {
                'patterns': [
                    r'\bexperts say\b',
                    r'\bstudies show\b',
                    r'\bscience proves\b',
                ],
                'keywords': ['experts', 'studies show', 'scientists say', 'research shows'],
                'description': 'Relying on authority without examining the argument',
                'severity': 'low'
            }
        }
    
    def detect(self, statement: str) -> List[Dict[str, str]]:
        """
        Detect logical fallacies in a statement
        Returns list of detected fallacies with details
        """
        
        detected_fallacies = []
        statement_lower = statement.lower()
        
        for fallacy_type, fallacy_info in self.fallacy_patterns.items():
            # Check regex patterns
            pattern_match = False
            for pattern in fallacy_info['patterns']:
                if re.search(pattern, statement_lower):
                    pattern_match = True
                    break
            
            # Check keywords
            keyword_match = any(keyword in statement_lower for keyword in fallacy_info['keywords'])
            
            # Require both pattern and keyword match for higher confidence
            # Or strong pattern match alone for regex-based detection
            if pattern_match and keyword_match:
                # Additional context validation to reduce false positives
                if self._validate_fallacy(fallacy_type, statement_lower):
                    detected_fallacies.append({
                        'type': fallacy_type,
                        'description': fallacy_info['description'],
                        'severity': fallacy_info['severity'],
                        'educational_note': self._get_educational_note(fallacy_type)
                    })
        
        return detected_fallacies
    
    def _validate_fallacy(self, fallacy_type: str, statement: str) -> bool:
        """
        Additional validation to reduce false positives
        Some phrases can be used legitimately
        """
        
        # Reduce false positives for specific fallacies
        
        if fallacy_type == 'appeal_to_authority':
            # Allow if they're critically examining the authority
            if any(word in statement for word in ['however', 'but', 'question', 'examine']):
                return False
        
        if fallacy_type == 'hasty_generalization':
            # Allow if they acknowledge it's a generalization
            if any(phrase in statement for phrase in ['generally', 'usually', 'tend to', 'often']):
                return False
        
        if fallacy_type == 'false_cause':
            # Allow if they provide evidence or acknowledge correlation
            if any(word in statement for word in ['evidence', 'data', 'correlation', 'suggests']):
                return False
        
        return True
    
    def _get_educational_note(self, fallacy_type: str) -> str:
        """Get educational guidance for addressing the fallacy"""
        
        notes = {
            'ad_hominem': 'Focus on the argument itself, not the person making it.',
            'straw_man': 'Ensure you\'re addressing the actual argument, not a distorted version.',
            'false_dichotomy': 'Consider whether there might be other options beyond these two.',
            'appeal_to_nature': 'Question whether "natural" necessarily means "good" or "right".',
            'appeal_to_tradition': 'Consider that traditional doesn\'t always mean correct.',
            'appeal_to_popularity': 'Truth isn\'t determined by popularity or consensus.',
            'appeal_to_emotion': 'Consider whether emotion is replacing logical argument.',
            'slippery_slope': 'Examine whether each step necessarily follows from the previous.',
            'hasty_generalization': 'Consider whether the evidence supports such a broad claim.',
            'circular_reasoning': 'Check if your premise assumes what you\'re trying to prove.',
            'false_cause': 'Distinguish between correlation and causation.',
            'appeal_to_ignorance': 'Lack of evidence against isn\'t evidence for.',
            'red_herring': 'Stay focused on the main question.',
            'appeal_to_authority': 'Examine the reasoning, not just who said it.'
        }
        
        return notes.get(fallacy_type, 'Examine the logical structure of this argument.')
    
    def get_fallacy_summary(self, fallacies: List[Dict]) -> str:
        """Generate a summary of detected fallacies for feedback"""
        
        if not fallacies:
            return "No major logical fallacies detected."
        
        summary = []
        for fallacy in fallacies:
            summary.append(f"- {fallacy['type'].replace('_', ' ').title()}: {fallacy['description']}")
        
        return "\n".join(summary)
