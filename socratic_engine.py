"""
Socratic Engine - Core LLM-based Socratic questioning system
Generates context-aware questions that guide students to discover answers
"""

import openai
from typing import List, Dict, Any
import json


class SocraticEngine:
    """
    Advanced Socratic questioning engine that uses LLM to generate
    probing questions without giving direct answers
    """
    
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
        self.topics = self._load_topic_knowledge()
    
    def _load_topic_knowledge(self) -> Dict[str, Dict]:
        """Load knowledge base for each topic including common fallacies"""
        return {
            'justice': {
                'key_concepts': [
                    'fairness', 'equality', 'equity', 'rights', 'desert',
                    'distributive justice', 'retributive justice', 'procedural justice'
                ],
                'common_fallacies': [
                    'appeal to tradition', 'naturalistic fallacy', 'false dichotomy',
                    'hasty generalization', 'appeal to emotion'
                ],
                'probing_areas': [
                    'definition and scope', 'subjective vs objective',
                    'individual vs collective', 'theoretical vs practical'
                ]
            },
            'free_will': {
                'key_concepts': [
                    'determinism', 'choice', 'causation', 'moral responsibility',
                    'compatibilism', 'libertarian free will', 'hard determinism'
                ],
                'common_fallacies': [
                    'false dichotomy', 'begging the question', 'appeal to consequences',
                    'conflating correlation with causation'
                ],
                'probing_areas': [
                    'definition of free will', 'physical determinism',
                    'predictability and choice', 'moral implications'
                ]
            },
            'truth': {
                'key_concepts': [
                    'objective truth', 'subjective experience', 'correspondence theory',
                    'coherence theory', 'pragmatic theory', 'relativism', 'perspectivism'
                ],
                'common_fallacies': [
                    'appeal to authority', 'appeal to popularity', 'false equivalence',
                    'relativist fallacy'
                ],
                'probing_areas': [
                    'definition of truth', 'verification methods',
                    'truth vs belief', 'limits of knowledge'
                ]
            },
            'ethical_ai': {
                'key_concepts': [
                    'autonomy', 'accountability', 'transparency', 'bias',
                    'consequentialism', 'deontology', 'rights', 'harm'
                ],
                'common_fallacies': [
                    'appeal to novelty', 'slippery slope', 'appeal to fear',
                    'false analogy', 'straw man'
                ],
                'probing_areas': [
                    'defining ethical AI', 'moral agency', 'unintended consequences',
                    'human values alignment'
                ]
            },
            'rights': {
                'key_concepts': [
                    'natural rights', 'legal rights', 'positive rights',
                    'negative rights', 'universalism', 'cultural relativism'
                ],
                'common_fallacies': [
                    'appeal to nature', 'appeal to tradition', 'is-ought fallacy',
                    'false dichotomy'
                ],
                'probing_areas': [
                    'origin of rights', 'universality vs cultural specificity',
                    'conflicting rights', 'enforcement mechanisms'
                ]
            },
            'consciousness': {
                'key_concepts': [
                    'qualia', 'phenomenology', 'mind-body problem', 'emergentism',
                    'dualism', 'physicalism', 'functionalism', 'hard problem'
                ],
                'common_fallacies': [
                    'begging the question', 'category mistake', 'reification',
                    'argument from ignorance'
                ],
                'probing_areas': [
                    'definition of consciousness', 'first-person vs third-person',
                    'consciousness in non-humans', 'relationship to physical brain'
                ]
            }
        }
    
    def generate_opening_question(self, topic_id: str) -> str:
        """Generate an engaging opening question for the topic"""
        
        topic_info = self.topics.get(topic_id, {})
        
        system_prompt = """You are a Socratic tutor. Your role is to guide students to discover 
answers through questioning, never by giving direct answers. You ask probing, open-ended 
questions that challenge assumptions and expose contradictions. You maintain an encouraging, 
constructive tone."""
        
        user_prompt = f"""Generate an engaging opening question for a Socratic dialogue on the topic: {topic_id}.

The question should:
1. Be completely open-ended with no implied answer
2. Invite the student to share their initial thoughts
3. Be accessible yet thought-provoking
4. Set a welcoming, curious tone

Keep it concise and direct. Do NOT provide any answers or hints."""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.8,
                max_tokens=200
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            # Fallback questions if API fails
            fallback_questions = {
                'justice': "What does justice mean to you? When you think about a just society, what comes to mind?",
                'free_will': "Do you believe you have free will? What makes you think your choices are truly yours?",
                'truth': "What is truth? How do you know when something is true?",
                'ethical_ai': "Is it possible for artificial intelligence to be ethical? What would that even mean?",
                'rights': "What are human rights? Where do they come from?",
                'consciousness': "What is consciousness? How would you describe your own experience of being aware?"
            }
            return fallback_questions.get(topic_id, "Let's explore this topic together. What are your initial thoughts?")
    
    def generate_response(
        self,
        topic_id: str,
        dialogue_history: List[Dict],
        analysis: Dict,
        fallacies: List[Dict],
        turn_count: int
    ) -> Dict[str, Any]:
        """
        Generate a Socratic response based on the student's statement
        
        This is the core of the Socratic method - analyzing the student's reasoning
        and asking questions that guide them to deeper understanding
        """
        
        topic_info = self.topics.get(topic_id, {})
        student_last_message = dialogue_history[-1]['content']
        
        # Build conversation context
        conversation_context = self._build_conversation_context(dialogue_history[-6:])
        
        # Prepare analysis context
        analysis_context = f"""
Reasoning Analysis:
- Assumptions detected: {', '.join(analysis.get('assumptions', []))}
- Reasoning type: {analysis.get('reasoning_type', 'unclear')}
- Contradictions: {', '.join(analysis.get('contradictions', []))}
- Depth level: {analysis.get('depth_level', 'surface')}
"""
        
        fallacy_context = ""
        if fallacies:
            fallacy_context = f"\nLogical issues detected: {', '.join([f['type'] for f in fallacies])}"
        
        system_prompt = """You are a master Socratic tutor. Your ONLY tool is asking questions.

Core Principles:
1. NEVER give direct answers or provide information
2. Ask ONE focused question at a time
3. Challenge assumptions and expose contradictions
4. Guide the student to think more deeply
5. Be encouraging and constructive, never condescending
6. Make questions specific to what the student just said

Your questions should:
- Target unstated assumptions
- Expose logical inconsistencies
- Request clarification on vague terms
- Explore counterexamples
- Push for deeper justification
- Connect to broader implications

Remember: Your goal is GUIDED DISCOVERY, not teaching facts."""
        
        user_prompt = f"""Topic: {topic_id}

Recent conversation:
{conversation_context}

Student's latest response: "{student_last_message}"

{analysis_context}
{fallacy_context}

Key concepts for this topic: {', '.join(topic_info.get('key_concepts', []))}

Based on the student's response, generate ONE Socratic question that:
1. Addresses the most important issue in their reasoning
2. Is specific to what they said (use their words)
3. Guides them toward a deeper understanding
4. Does NOT give any answers or information

Turn {turn_count} - {"Early stage: build understanding" if turn_count < 5 else "Later stage: deepen and challenge"}

Respond in this JSON format:
{{
    "message": "Your Socratic question here",
    "insight": "Brief note on what this question targets (for internal tracking)"
}}"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=300
            )
            
            content = response.choices[0].message.content.strip()
            
            # Try to parse JSON response
            try:
                result = json.loads(content)
                return result
            except json.JSONDecodeError:
                # If not JSON, treat entire response as message
                return {
                    "message": content,
                    "insight": "Question generation"
                }
                
        except Exception as e:
            print(f"Error generating response: {e}")
            return {
                "message": "That's an interesting point. Can you explain your reasoning behind that claim?",
                "insight": "Fallback question"
            }
    
    def generate_summary(
        self,
        dialogue_history: List[Dict],
        reasoning_trace: Any,
        topic_id: str
    ) -> Dict[str, Any]:
        """
        Generate comprehensive summary of the dialogue session
        Highlights evolution of student's thinking and areas for improvement
        """
        
        # Extract student statements only
        student_statements = [
            msg['content'] for msg in dialogue_history 
            if msg['role'] == 'student'
        ]
        
        conversation_summary = self._build_conversation_context(dialogue_history)
        reasoning_evolution = reasoning_trace.get_evolution_summary()
        
        system_prompt = """You are an educational evaluator analyzing a Socratic dialogue session.
Provide constructive, encouraging feedback that helps the student improve their critical thinking."""
        
        user_prompt = f"""Analyze this Socratic dialogue session on the topic: {topic_id}

Full conversation:
{conversation_summary}

Reasoning evolution:
{reasoning_evolution}

Provide a comprehensive summary with:

1. **Argument Evolution**: How did the student's thinking change throughout the dialogue?
2. **Strengths**: What did the student do well in their reasoning?
3. **Logical Issues**: What fallacies or weak reasoning appeared? (Be specific and educational)
4. **Unstated Assumptions**: What important assumptions did the student make?
5. **Areas for Growth**: What aspects of critical thinking should they develop?
6. **Key Insights**: What important realizations did the student have (or get close to)?
7. **Next Steps**: What questions should they continue exploring?

Be encouraging and constructive. Focus on growth, not criticism.

Return as JSON with keys: argument_evolution, strengths, logical_issues, assumptions, growth_areas, key_insights, next_steps"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content.strip()
            
            try:
                summary = json.loads(content)
            except json.JSONDecodeError:
                summary = {
                    "argument_evolution": content,
                    "strengths": "Engaged thoughtfully with the questions",
                    "logical_issues": "Various aspects explored",
                    "assumptions": "Multiple assumptions identified during dialogue",
                    "growth_areas": "Continue practicing critical analysis",
                    "key_insights": "Developing deeper understanding",
                    "next_steps": "Continue exploring these questions"
                }
            
            # Add quantitative metrics
            summary['metrics'] = {
                'total_turns': len(student_statements),
                'depth_progression': reasoning_trace.get_depth_score(),
                'assumptions_identified': len(reasoning_trace.get_all_assumptions()),
                'contradictions_explored': len(reasoning_trace.get_contradictions())
            }
            
            return summary
            
        except Exception as e:
            print(f"Error generating summary: {e}")
            return {
                "argument_evolution": "Thank you for engaging in this dialogue.",
                "strengths": "You participated thoughtfully.",
                "logical_issues": "Several areas explored.",
                "assumptions": "Various assumptions discussed.",
                "growth_areas": "Continue developing critical thinking skills.",
                "key_insights": "Explored important aspects of the topic.",
                "next_steps": "Keep questioning and analyzing.",
                "metrics": {
                    'total_turns': len(student_statements),
                    'depth_progression': 0.5,
                    'assumptions_identified': 0,
                    'contradictions_explored': 0
                }
            }
    
    def _build_conversation_context(self, messages: List[Dict]) -> str:
        """Build formatted conversation context from message history"""
        context = []
        for msg in messages:
            role = "Tutor" if msg['role'] == 'tutor' else "Student"
            context.append(f"{role}: {msg['content']}")
        return "\n".join(context)
