#!/usr/bin/env python3
"""
Test script for the Socratic Dialogue Tutor system
"""

import sys
import os
import asyncio
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from topic_models import TopicManager
from reasoning_trace import ReasoningTrace
from feedback_system import FeedbackSystem

def test_topic_manager():
    """Test the topic management system"""
    print("🧪 Testing Topic Manager...")
    
    try:
        topic_manager = TopicManager()
        
        # Test getting available topics
        topics = topic_manager.get_available_topics()
        assert len(topics) > 0, "Should have topics available"
        print(f"   ✅ Found {len(topics)} topics")
        
        # Test getting specific topic data
        topic_data = topic_manager.get_topic_data("justice")
        assert "name" in topic_data, "Topic data should have name"
        assert "key_concepts" in topic_data, "Topic data should have key concepts"
        assert "common_fallacies" in topic_data, "Topic data should have common fallacies"
        print(f"   ✅ Topic 'justice' loaded with {len(topic_data['key_concepts'])} concepts")
        
        # Test search functionality
        search_results = topic_manager.search_topics("justice")
        assert len(search_results) > 0, "Should find justice in search"
        print(f"   ✅ Search found {len(search_results)} results for 'justice'")
        
        print("   🎉 Topic Manager tests passed!")
        return True
        
    except Exception as e:
        print(f"   ❌ Topic Manager test failed: {e}")
        return False

def test_reasoning_trace():
    """Test the reasoning trace system"""
    print("🧪 Testing Reasoning Trace...")
    
    try:
        reasoning_trace = ReasoningTrace()
        
        # Test adding student response
        mock_analysis = {
            "claims": ["Justice is about fairness"],
            "assumptions": ["Fairness is objective"],
            "fallacies": ["overgeneralization"],
            "contradictions": [],
            "evidence_quality": "weak",
            "emotional_tone": "confident",
            "reasoning_strength": "moderate"
        }
        
        step_id = reasoning_trace.add_student_response("Justice is about fairness", mock_analysis)
        assert step_id is not None, "Should return step ID"
        print(f"   ✅ Added student response with step ID: {step_id}")
        
        # Test getting current state
        state = reasoning_trace.get_current_state()
        assert "total_steps" in state, "State should have total_steps"
        assert state["total_steps"] == 1, "Should have 1 step"
        print(f"   ✅ Current state: {state['total_steps']} steps")
        
        # Test detailed analysis
        detailed_analysis = reasoning_trace.get_detailed_analysis()
        assert "reasoning_steps" in detailed_analysis, "Should have reasoning steps"
        print(f"   ✅ Detailed analysis generated")
        
        print("   🎉 Reasoning Trace tests passed!")
        return True
        
    except Exception as e:
        print(f"   ❌ Reasoning Trace test failed: {e}")
        return False

def test_feedback_system():
    """Test the feedback system"""
    print("🧪 Testing Feedback System...")
    
    try:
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
                "content": "Justice is about fairness and treating everyone equally",
                "timestamp": "2024-01-01T10:01:00"
            },
            {
                "speaker": "tutor",
                "content": "What makes something fair?",
                "timestamp": "2024-01-01T10:02:00"
            },
            {
                "speaker": "student",
                "content": "Fairness means everyone gets the same treatment regardless of their situation",
                "timestamp": "2024-01-01T10:03:00"
            }
        ]
        
        # Generate feedback
        feedback = feedback_system.generate_feedback(mock_dialogue)
        
        # Check feedback structure
        assert "summary" in feedback, "Feedback should have summary"
        assert "strengths" in feedback, "Feedback should have strengths"
        assert "areas_for_improvement" in feedback, "Feedback should have improvement areas"
        assert "recommendations" in feedback, "Feedback should have recommendations"
        
        print(f"   ✅ Generated feedback with {len(feedback['strengths'])} strengths")
        print(f"   ✅ Found {len(feedback['areas_for_improvement'])} improvement areas")
        print(f"   ✅ Provided {len(feedback['recommendations'])} recommendations")
        
        print("   🎉 Feedback System tests passed!")
        return True
        
    except Exception as e:
        print(f"   ❌ Feedback System test failed: {e}")
        return False

def test_imports():
    """Test that all modules can be imported"""
    print("🧪 Testing Module Imports...")
    
    try:
        # Test backend imports
        from backend.main import app
        from backend.socratic_tutor import SocraticTutor
        from backend.topic_models import TopicManager
        from backend.reasoning_trace import ReasoningTrace
        from backend.feedback_system import FeedbackSystem
        
        print("   ✅ All backend modules imported successfully")
        
        # Test that FastAPI app can be created
        assert app is not None, "FastAPI app should be created"
        print("   ✅ FastAPI application created")
        
        print("   🎉 Import tests passed!")
        return True
        
    except Exception as e:
        print(f"   ❌ Import test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Socratic Dialogue Tutor System Tests")
    print("=" * 50)
    print("")
    
    tests = [
        test_imports,
        test_topic_manager,
        test_reasoning_trace,
        test_feedback_system
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"   ❌ Test {test.__name__} crashed: {e}")
        print("")
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        print("")
        print("🚀 To start the application:")
        print("   1. Set your OpenAI API key in .env file")
        print("   2. Run: python run.py")
        print("   3. Open: http://localhost:8000")
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)