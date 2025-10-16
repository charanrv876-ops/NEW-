#!/usr/bin/env python3
"""
Demo script for the Socratic Dialogue Tutor
Shows the system capabilities without requiring OpenAI API key
"""

import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from topic_models import TopicManager
from reasoning_trace import ReasoningTrace
from feedback_system import FeedbackSystem

def demo_topic_selection():
    """Demonstrate topic selection and data"""
    print("🎯 TOPIC SELECTION DEMO")
    print("=" * 50)
    
    topic_manager = TopicManager()
    topics = topic_manager.get_available_topics()
    
    print(f"📚 Available Topics ({len(topics)}):")
    for i, topic in enumerate(topics, 1):
        print(f"   {i}. {topic['name']} ({topic['difficulty_level']})")
        print(f"      {topic['description']}")
        print(f"      Key concepts: {', '.join(topic['key_concepts'])}")
        print()
    
    # Show detailed topic data
    justice_data = topic_manager.get_topic_data("justice")
    print("🔍 Detailed Topic Data (Justice):")
    print(f"   Common Misconceptions:")
    for misconception in justice_data['common_misconceptions'][:3]:
        print(f"      • {misconception}")
    print(f"   Common Fallacies:")
    for fallacy in justice_data['common_fallacies'][:3]:
        print(f"      • {fallacy}")
    print()

def demo_reasoning_trace():
    """Demonstrate reasoning trace functionality"""
    print("🧠 REASONING TRACE DEMO")
    print("=" * 50)
    
    reasoning_trace = ReasoningTrace()
    
    # Simulate a dialogue
    student_responses = [
        "Justice is about treating everyone equally",
        "Well, maybe not always equally, but fairly based on what they deserve",
        "I think it depends on the situation and context"
    ]
    
    mock_analyses = [
        {
            "claims": ["Justice is about treating everyone equally"],
            "assumptions": ["Equality is always fair"],
            "fallacies": ["overgeneralization"],
            "contradictions": [],
            "evidence_quality": "weak",
            "emotional_tone": "confident",
            "reasoning_strength": "weak"
        },
        {
            "claims": ["Justice involves fairness based on desert"],
            "assumptions": ["Desert can be objectively determined"],
            "fallacies": [],
            "contradictions": ["Previous claim about equality"],
            "evidence_quality": "moderate",
            "emotional_tone": "uncertain",
            "reasoning_strength": "moderate"
        },
        {
            "claims": ["Justice is context-dependent"],
            "assumptions": ["Context matters for moral judgments"],
            "fallacies": [],
            "contradictions": [],
            "evidence_quality": "strong",
            "emotional_tone": "thoughtful",
            "reasoning_strength": "strong"
        }
    ]
    
    print("📝 Simulating Student Dialogue:")
    for i, (response, analysis) in enumerate(zip(student_responses, mock_analyses), 1):
        print(f"   Exchange {i}:")
        print(f"   Student: \"{response}\"")
        print(f"   Analysis: {len(analysis['claims'])} claims, {len(analysis['assumptions'])} assumptions, {len(analysis['fallacies'])} fallacies")
        
        step_id = reasoning_trace.add_student_response(response, analysis)
        print(f"   Step ID: {step_id}")
        print()
    
    # Show reasoning trace state
    state = reasoning_trace.get_current_state()
    print("📊 Reasoning Trace State:")
    print(f"   Total Steps: {state['total_steps']}")
    print(f"   Argument Nodes: {state['argument_nodes']}")
    print(f"   Fallacy Counts: {state['fallacy_counts']}")
    print(f"   Assumption Chain: {len(state['assumption_chain'])} assumptions")
    print(f"   Contradictions: {state['contradictions']}")
    print()
    
    # Show intervention points
    print("🎯 Recent Intervention Points:")
    for point in state['recent_intervention_points'][:3]:
        print(f"   • {point}")
    print()

def demo_feedback_system():
    """Demonstrate feedback generation"""
    print("📋 FEEDBACK SYSTEM DEMO")
    print("=" * 50)
    
    feedback_system = FeedbackSystem()
    
    # Create mock dialogue history
    mock_dialogue = [
        {
            "speaker": "tutor",
            "content": "What is justice?",
            "timestamp": "2024-01-01T10:00:00"
        },
        {
            "speaker": "student",
            "content": "Justice is about treating everyone equally, regardless of their background or circumstances.",
            "timestamp": "2024-01-01T10:01:00"
        },
        {
            "speaker": "tutor",
            "content": "What makes equal treatment just?",
            "timestamp": "2024-01-01T10:02:00"
        },
        {
            "speaker": "student",
            "content": "Well, I think it's fair because everyone should have the same opportunities. But maybe I need to think about this more - what if someone has different needs?",
            "timestamp": "2024-01-01T10:03:00"
        },
        {
            "speaker": "tutor",
            "content": "How might different needs affect your understanding of justice?",
            "timestamp": "2024-01-01T10:04:00"
        },
        {
            "speaker": "student",
            "content": "I'm realizing that justice might be more complex than I initially thought. It's not just about equality, but about fairness that considers individual circumstances and needs.",
            "timestamp": "2024-01-01T10:05:00"
        }
    ]
    
    print("💬 Mock Dialogue:")
    for entry in mock_dialogue:
        speaker = "🧠 Tutor" if entry["speaker"] == "tutor" else "👤 Student"
        print(f"   {speaker}: {entry['content']}")
    print()
    
    # Generate feedback
    feedback = feedback_system.generate_feedback(mock_dialogue)
    
    print("📊 Generated Feedback:")
    print(f"   Session Summary: {feedback['summary'].total_exchanges} exchanges, {feedback['summary'].duration_minutes} minutes")
    print()
    
    print("⭐ Strengths:")
    for strength in feedback['strengths']:
        print(f"   • {strength}")
    print()
    
    print("🎯 Areas for Improvement:")
    for improvement in feedback['areas_for_improvement']:
        print(f"   • {improvement}")
    print()
    
    print("💡 Recommendations:")
    for recommendation in feedback['recommendations'][:3]:
        print(f"   • {recommendation}")
    print()

def demo_socratic_questioning():
    """Demonstrate Socratic questioning patterns"""
    print("❓ SOCRATIC QUESTIONING DEMO")
    print("=" * 50)
    
    print("🎯 Question Types and Examples:")
    print()
    
    question_patterns = [
        {
            "type": "Clarification Questions",
            "examples": [
                "What do you mean when you say...?",
                "Can you give me an example of...?",
                "How would you define...?"
            ]
        },
        {
            "type": "Assumption Questions", 
            "examples": [
                "What assumptions are you making?",
                "Why do you think that assumption is valid?",
                "What if that assumption were false?"
            ]
        },
        {
            "type": "Evidence Questions",
            "examples": [
                "What evidence supports your claim?",
                "How do you know that's true?",
                "What would convince you otherwise?"
            ]
        },
        {
            "type": "Perspective Questions",
            "examples": [
                "How might someone else see this?",
                "What would someone who disagrees say?",
                "What are the alternative viewpoints?"
            ]
        },
        {
            "type": "Consequence Questions",
            "examples": [
                "What would follow from that?",
                "What are the implications?",
                "How would that affect...?"
            ]
        }
    ]
    
    for pattern in question_patterns:
        print(f"   {pattern['type']}:")
        for example in pattern['examples']:
            print(f"      • \"{example}\"")
        print()

def main():
    """Run the complete demo"""
    print("🧠 AI-POWERED SOCRATIC DIALOGUE TUTOR")
    print("=" * 60)
    print("A sophisticated system for developing critical thinking through guided discovery")
    print("=" * 60)
    print()
    
    try:
        demo_topic_selection()
        demo_reasoning_trace()
        demo_feedback_system()
        demo_socratic_questioning()
        
        print("🎉 DEMO COMPLETE!")
        print("=" * 60)
        print("The Socratic Dialogue Tutor is ready for use!")
        print()
        print("🚀 To start the full application:")
        print("   1. Set your OpenAI API key in .env file")
        print("   2. Run: python3 run.py")
        print("   3. Open: http://localhost:8000")
        print()
        print("📚 Features demonstrated:")
        print("   ✅ Topic modeling with fallacies and misconceptions")
        print("   ✅ Real-time reasoning trace and analysis")
        print("   ✅ Comprehensive feedback generation")
        print("   ✅ Socratic questioning methodology")
        print("   ✅ Professional web interface")
        print()
        print("🎓 Educational Philosophy:")
        print("   The system guides students to discover answers through")
        print("   thoughtful questioning rather than providing direct answers.")
        print("   This develops critical thinking, self-reflection, and")
        print("   intellectual independence.")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)