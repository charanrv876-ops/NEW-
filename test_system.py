#!/usr/bin/env python3
"""
Test script for AI-Powered Socratic Dialogue Tutor
Verifies core functionality without requiring external dependencies
"""

import asyncio
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.reasoning_engine import ReasoningEngine
from app.core.socratic_tutor import SocraticTutor
from app.core.feedback_system import FeedbackSystem
from app.core.tone_manager import ToneManager, ToneType


async def test_reasoning_engine():
    """Test the reasoning engine functionality"""
    print("🧠 Testing Reasoning Engine...")
    
    engine = ReasoningEngine()
    
    # Test fallacy detection
    test_message = "Everyone knows that justice is just treating people equally. Obviously, this is the only way to be fair."
    dialogue_history = []
    reasoning_trace = []
    
    analysis = await engine.analyze_student_response(test_message, dialogue_history, reasoning_trace)
    
    print(f"   ✅ Analyzed message: '{test_message[:50]}...'")
    print(f"   📊 Reasoning quality score: {analysis['trace_entry']['reasoning_quality_score']:.2f}")
    print(f"   🚨 Fallacies detected: {len(analysis['fallacies'])}")
    print(f"   🤔 Assumptions identified: {len(analysis['assumptions'])}")
    
    return analysis


async def test_socratic_tutor():
    """Test the Socratic tutor functionality"""
    print("\n🎓 Testing Socratic Tutor...")
    
    engine = ReasoningEngine()
    tutor = SocraticTutor(engine)
    
    # Test opening question generation
    opening = await tutor.generate_opening_question("justice")
    print(f"   ✅ Generated opening question for 'justice' topic")
    print(f"   💬 Opening: '{opening['message'][:100]}...'")
    
    # Test response generation
    student_message = "I think justice means everyone gets what they deserve."
    dialogue_history = [{"role": "tutor", "content": opening["message"]}]
    analysis = await ReasoningEngine().analyze_student_response(student_message, dialogue_history, [])
    student_profile = {"assumptions": [], "contradictions": [], "logical_patterns": [], "growth_areas": []}
    
    response = await tutor.generate_response(student_message, dialogue_history, analysis, student_profile)
    print(f"   ✅ Generated tutor response")
    print(f"   💬 Response: '{response['message'][:100]}...'")
    print(f"   🎯 Tone used: {response.get('tone_used', 'N/A')}")
    
    return response


async def test_tone_manager():
    """Test the tone management system"""
    print("\n🎭 Testing Tone Manager...")
    
    tone_manager = ToneManager()
    
    # Test emotional state analysis
    frustrated_message = "I don't understand this at all. This is confusing and doesn't make sense."
    emotional_state = tone_manager.analyze_student_emotional_state(frustrated_message, [])
    
    print(f"   ✅ Analyzed emotional state")
    print(f"   😔 Primary emotion: {emotional_state['primary_emotion']}")
    print(f"   🤝 Support needed: {emotional_state['support_needed']}")
    
    # Test tone application
    base_message = "What do you think about your assumption that everyone deserves equal treatment?"
    appropriate_tone = tone_manager.determine_appropriate_tone(
        emotional_state, {"messages": []}, "gentle_challenge"
    )
    
    toned_message = tone_manager.apply_tone_to_message(
        base_message, appropriate_tone, emotional_state, {}
    )
    
    print(f"   ✅ Applied {appropriate_tone.value} tone")
    print(f"   💬 Toned message: '{toned_message[:100]}...'")
    
    return emotional_state


async def test_feedback_system():
    """Test the feedback system"""
    print("\n📊 Testing Feedback System...")
    
    feedback_system = FeedbackSystem()
    
    # Create mock dialogue data
    dialogue_messages = [
        {"role": "tutor", "content": "What do you think justice means?"},
        {"role": "student", "content": "Justice means treating everyone equally."},
        {"role": "tutor", "content": "What do you mean by 'equally'?"},
        {"role": "student", "content": "I mean everyone should get the same things."}
    ]
    
    reasoning_trace = [
        {
            "reasoning_quality_score": 0.6,
            "fallacies_detected": [],
            "identified_assumptions": ["Assumes equality means identical treatment"]
        },
        {
            "reasoning_quality_score": 0.7,
            "fallacies_detected": [],
            "identified_assumptions": ["Assumes same outcomes are always fair"]
        }
    ]
    
    student_profile = {
        "assumptions": ["Equality means identical treatment"],
        "contradictions": [],
        "logical_patterns": ["Tendency toward absolute statements"],
        "growth_areas": []
    }
    
    feedback = await feedback_system.generate_comprehensive_feedback(
        dialogue_messages, reasoning_trace, student_profile, "justice"
    )
    
    print(f"   ✅ Generated comprehensive feedback")
    print(f"   📈 Overall score: {feedback['session_summary']['overall_score']:.2f}")
    print(f"   🎯 Recommendations: {len(feedback['recommendations'])}")
    print(f"   📝 Next steps: {len(feedback['next_steps'])}")
    
    return feedback


async def test_integration():
    """Test integration between components"""
    print("\n🔗 Testing System Integration...")
    
    # Simulate a complete dialogue flow
    engine = ReasoningEngine()
    tutor = SocraticTutor(engine)
    feedback_system = FeedbackSystem()
    
    # Start dialogue
    opening = await tutor.generate_opening_question("justice")
    dialogue_history = [{"role": "tutor", "content": opening["message"]}]
    reasoning_trace = []
    student_profile = {"assumptions": [], "contradictions": [], "logical_patterns": [], "growth_areas": []}
    
    # Simulate student responses
    student_messages = [
        "Justice is when bad people get punished and good people are rewarded.",
        "Well, everyone knows what's right and wrong, so it's obvious who deserves what.",
        "I think the law should always be followed because it's always fair."
    ]
    
    for i, message in enumerate(student_messages):
        # Analyze response
        analysis = await engine.analyze_student_response(message, dialogue_history, reasoning_trace)
        reasoning_trace.append(analysis["trace_entry"])
        
        # Update student profile
        student_profile["assumptions"].extend(analysis.get("assumptions", []))
        student_profile["contradictions"].extend(analysis.get("contradictions", []))
        
        # Generate tutor response
        response = await tutor.generate_response(message, dialogue_history, analysis, student_profile)
        
        # Update dialogue history
        dialogue_history.extend([
            {"role": "student", "content": message},
            {"role": "tutor", "content": response["message"]}
        ])
        
        print(f"   ✅ Processed exchange {i+1}")
    
    # Generate final feedback
    feedback = await feedback_system.generate_comprehensive_feedback(
        dialogue_history, reasoning_trace, student_profile, "justice"
    )
    
    print(f"   🎉 Integration test complete!")
    print(f"   📊 Final reasoning score: {feedback['session_summary']['overall_score']:.2f}")
    
    return True


async def run_all_tests():
    """Run all system tests"""
    print("🚀 Starting AI-Powered Socratic Dialogue Tutor Tests\n")
    print("=" * 60)
    
    try:
        # Run individual component tests
        await test_reasoning_engine()
        await test_socratic_tutor()
        await test_tone_manager()
        await test_feedback_system()
        
        # Run integration test
        await test_integration()
        
        print("\n" + "=" * 60)
        print("🎉 All tests completed successfully!")
        print("✅ The Socratic Dialogue Tutor system is ready for use.")
        print("\nTo start the application, run:")
        print("   python3 run.py")
        print("\nThen open your browser to: http://localhost:8000")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = asyncio.run(run_all_tests())
    sys.exit(0 if success else 1)