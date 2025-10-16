import openai
import json
import re
from typing import Dict, List, Any, Optional
from datetime import datetime
import os
from topic_models import TopicManager
from reasoning_trace import ReasoningTrace

class SocraticTutor:
    """
    Core Socratic tutoring system that generates context-aware questions
    and guides students through critical thinking without providing direct answers.
    """
    
    def __init__(self, topic: str):
        self.topic = topic
        self.topic_manager = TopicManager()
        self.dialogue_history = []
        self.current_reasoning_state = {}
        self.question_count = 0
        self.encouragement_level = "neutral"
        
        # Initialize OpenAI client
        openai.api_key = os.getenv("OPENAI_API_KEY")
        
        # Load topic-specific knowledge
        self.topic_data = self.topic_manager.get_topic_data(topic)
        
    def get_initial_question(self) -> str:
        """Generate the opening question to start the Socratic dialogue"""
        prompt = f"""
        You are a Socratic tutor specializing in {self.topic}. Your goal is to guide students 
        to discover answers through questioning, not to provide direct answers.
        
        Topic: {self.topic}
        Common misconceptions: {', '.join(self.topic_data.get('common_misconceptions', []))}
        Key concepts: {', '.join(self.topic_data.get('key_concepts', []))}
        
        Generate an engaging, open-ended initial question that will:
        1. Invite the student to share their current understanding
        2. Be broad enough to allow for various perspectives
        3. Encourage critical thinking
        4. Set a welcoming, curious tone
        
        The question should be 1-2 sentences and end with a question mark.
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.7
            )
            
            question = response.choices[0].message.content.strip()
            self._record_interaction("tutor", question)
            return question
            
        except Exception as e:
            return f"What are your initial thoughts about {self.topic}? I'm curious to hear your perspective on this complex topic."
    
    async def process_student_response(self, student_response: str, reasoning_trace: 'ReasoningTrace') -> Dict[str, Any]:
        """Process student response and generate next Socratic question"""
        
        # Record student response
        self._record_interaction("student", student_response)
        
        # Analyze the response for reasoning patterns and fallacies
        analysis = await self._analyze_student_response(student_response, reasoning_trace)
        
        # Generate appropriate Socratic question
        next_question = await self._generate_socratic_question(student_response, analysis)
        
        # Update encouragement level based on student engagement
        self._update_encouragement_level(student_response, analysis)
        
        # Record tutor question
        self._record_interaction("tutor", next_question)
        
        return {
            "question": next_question,
            "reasoning_trace": analysis["reasoning_trace"],
            "fallacies_detected": analysis["fallacies_detected"],
            "encouragement_level": self.encouragement_level
        }
    
    async def _analyze_student_response(self, response: str, reasoning_trace: 'ReasoningTrace') -> Dict[str, Any]:
        """Analyze student response for logical patterns, assumptions, and potential fallacies"""
        
        analysis_prompt = f"""
        Analyze this student response about {self.topic} for:
        1. Key claims and arguments made
        2. Unstated assumptions
        3. Logical fallacies or reasoning errors
        4. Areas of confusion or contradiction
        5. Evidence or examples used
        6. Emotional undertones
        
        Student response: "{response}"
        
        Topic context: {self.topic_data.get('description', '')}
        Common fallacies in this topic: {', '.join(self.topic_data.get('common_fallacies', []))}
        
        Provide analysis in JSON format:
        {{
            "claims": ["claim1", "claim2"],
            "assumptions": ["assumption1", "assumption2"],
            "fallacies": ["fallacy1", "fallacy2"],
            "contradictions": ["contradiction1"],
            "evidence_quality": "strong/weak/missing",
            "emotional_tone": "confident/uncertain/defensive/curious",
            "reasoning_strength": "strong/moderate/weak"
        }}
        """
        
        try:
            response_analysis = openai.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": analysis_prompt}],
                max_tokens=500,
                temperature=0.3
            )
            
            analysis_text = response_analysis.choices[0].message.content.strip()
            
            # Extract JSON from response
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                analysis = json.loads(json_match.group())
            else:
                analysis = self._fallback_analysis(response)
            
            # Update reasoning trace
            reasoning_trace.add_student_response(response, analysis)
            
            return {
                "reasoning_trace": reasoning_trace.get_current_state(),
                "fallacies_detected": analysis.get("fallacies", []),
                "analysis": analysis
            }
            
        except Exception as e:
            return {
                "reasoning_trace": reasoning_trace.get_current_state(),
                "fallacies_detected": [],
                "analysis": self._fallback_analysis(response)
            }
    
    async def _generate_socratic_question(self, student_response: str, analysis: Dict[str, Any]) -> str:
        """Generate a context-aware Socratic question based on student response analysis"""
        
        question_prompt = f"""
        You are a Socratic tutor. Generate a probing question that will help the student 
        think more deeply about {self.topic}.
        
        Student's response: "{student_response}"
        
        Analysis of their response:
        - Claims: {analysis['analysis'].get('claims', [])}
        - Assumptions: {analysis['analysis'].get('assumptions', [])}
        - Fallacies detected: {analysis['fallacies_detected']}
        - Reasoning strength: {analysis['analysis'].get('reasoning_strength', 'unknown')}
        
        Current dialogue history: {len(self.dialogue_history)} exchanges
        
        Generate a Socratic question that:
        1. Builds on their current thinking
        2. Challenges assumptions or fallacies gently
        3. Encourages deeper reflection
        4. Maintains a curious, non-confrontational tone
        5. Is open-ended and thought-provoking
        6. Avoids giving direct answers or hints
        
        The question should be 1-2 sentences and end with a question mark.
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": question_prompt}],
                max_tokens=200,
                temperature=0.8
            )
            
            question = response.choices[0].message.content.strip()
            self.question_count += 1
            return question
            
        except Exception as e:
            return self._generate_fallback_question(analysis)
    
    def _generate_fallback_question(self, analysis: Dict[str, Any]) -> str:
        """Generate a fallback question when API fails"""
        fallacies = analysis['fallacies_detected']
        assumptions = analysis['analysis'].get('assumptions', [])
        
        if fallacies:
            return f"I notice you mentioned {fallacies[0]}. Can you help me understand how you arrived at that conclusion?"
        elif assumptions:
            return f"That's an interesting perspective. What makes you think that {assumptions[0]}?"
        else:
            return f"Can you elaborate on that point? I'd like to understand your reasoning better."
    
    def _fallback_analysis(self, response: str) -> Dict[str, Any]:
        """Fallback analysis when API fails"""
        return {
            "claims": [response[:100] + "..." if len(response) > 100 else response],
            "assumptions": [],
            "fallacies": [],
            "contradictions": [],
            "evidence_quality": "unknown",
            "emotional_tone": "neutral",
            "reasoning_strength": "unknown"
        }
    
    def _update_encouragement_level(self, response: str, analysis: Dict[str, Any]):
        """Update encouragement level based on student engagement"""
        response_length = len(response.split())
        emotional_tone = analysis['analysis'].get('emotional_tone', 'neutral')
        reasoning_strength = analysis['analysis'].get('reasoning_strength', 'unknown')
        
        if response_length < 10 or emotional_tone == 'defensive':
            self.encouragement_level = "encouraging"
        elif reasoning_strength == 'strong' or emotional_tone == 'curious':
            self.encouragement_level = "affirming"
        else:
            self.encouragement_level = "neutral"
    
    def _record_interaction(self, speaker: str, content: str):
        """Record dialogue interaction"""
        self.dialogue_history.append({
            "speaker": speaker,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "question_number": self.question_count if speaker == "tutor" else None
        })
    
    def get_dialogue_history(self) -> List[Dict[str, Any]]:
        """Get complete dialogue history"""
        return self.dialogue_history
    
    def get_session_summary(self) -> Dict[str, Any]:
        """Get summary of current session"""
        return {
            "topic": self.topic,
            "total_exchanges": len(self.dialogue_history) // 2,
            "question_count": self.question_count,
            "encouragement_level": self.encouragement_level,
            "session_duration": self._calculate_session_duration()
        }
    
    def _calculate_session_duration(self) -> str:
        """Calculate session duration"""
        if len(self.dialogue_history) < 2:
            return "0 minutes"
        
        start_time = datetime.fromisoformat(self.dialogue_history[0]["timestamp"])
        end_time = datetime.fromisoformat(self.dialogue_history[-1]["timestamp"])
        duration = end_time - start_time
        
        minutes = int(duration.total_seconds() / 60)
        return f"{minutes} minutes"