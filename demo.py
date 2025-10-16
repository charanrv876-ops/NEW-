#!/usr/bin/env python3
"""
Demo script for AI-Powered Socratic Dialogue Tutor
Showcases the system's capabilities with a sample dialogue
"""

import asyncio
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.reasoning_engine import ReasoningEngine
from app.core.socratic_tutor import SocraticTutor
from app.core.feedback_system import FeedbackSystem


async def run_demo_dialogue():
    """Run a demonstration dialogue on the topic of justice"""
    
    print("🎭 AI-Powered Socratic Dialogue Tutor - Demo")
    print("=" * 60)
    print("Topic: What is Justice?")
    print("This demo shows how the AI guides a student through critical thinking")
    print("=" * 60)
    
    # Initialize components
    engine = ReasoningEngine()
    tutor = SocraticTutor(engine)
    feedback_system = FeedbackSystem()
    
    # Start dialogue
    opening = await tutor.generate_opening_question("justice")
    dialogue_history = [{"role": "tutor", "content": opening["message"]}]
    reasoning_trace = []
    student_profile = {"assumptions": [], "contradictions": [], "logical_patterns": [], "growth_areas": []}
    
    print(f"\n🤖 TUTOR: {opening['message']}")
    print(f"💡 Reasoning: {opening['reasoning']}")
    
    # Demo student responses with different reasoning patterns
    demo_exchanges = [
        {
            "student": "Justice is simple - it's when good people get rewarded and bad people get punished. Everyone knows what's right and wrong.",
            "description": "Student shows overconfidence and hasty generalization"
        },
        {
            "student": "Well, obviously the law defines what's just. If something is legal, it's just, and if it's illegal, it's unjust.",
            "description": "Student appeals to authority and shows circular reasoning"
        },
        {
            "student": "I guess... maybe it's more complicated. What if the law is wrong? Like, slavery used to be legal.",
            "description": "Student begins to question assumptions and show growth"
        },
        {
            "student": "So justice might be about fairness, but I'm not sure what fairness means exactly. Different people might have different ideas about what's fair.",
            "description": "Student demonstrates intellectual humility and nuanced thinking"
        }
    ]
    
    for i, exchange in enumerate(demo_exchanges, 1):
        print(f"\n" + "-" * 40)
        print(f"Exchange {i}: {exchange['description']}")
        print("-" * 40)
        
        student_message = exchange["student"]
        print(f"\n👤 STUDENT: {student_message}")
        
        # Analyze student response
        analysis = await engine.analyze_student_response(student_message, dialogue_history, reasoning_trace)
        reasoning_trace.append(analysis["trace_entry"])
        
        # Update student profile
        student_profile["assumptions"].extend(analysis.get("assumptions", []))
        student_profile["contradictions"].extend(analysis.get("contradictions", []))
        student_profile["logical_patterns"].extend(analysis.get("patterns", []))
        
        # Show analysis
        print(f"\n📊 ANALYSIS:")
        print(f"   Reasoning Quality: {analysis['trace_entry']['reasoning_quality_score']:.2f}")
        if analysis.get("fallacies"):
            print(f"   Fallacies Detected: {[f['name'] for f in analysis['fallacies']]}")
        if analysis.get("assumptions"):
            print(f"   Assumptions: {len(analysis['assumptions'])} identified")
        if analysis.get("intervention_points"):
            print(f"   Intervention Points: {analysis['intervention_points']}")
        
        # Generate tutor response
        response = await tutor.generate_response(student_message, dialogue_history, analysis, student_profile)
        
        print(f"\n🤖 TUTOR: {response['message']}")
        print(f"💡 Strategy: {response.get('intervention_type', 'N/A')} with {response.get('tone_used', 'N/A')} tone")
        
        # Update dialogue history
        dialogue_history.extend([
            {"role": "student", "content": student_message},
            {"role": "tutor", "content": response["message"]}
        ])
    
    # Generate comprehensive feedback
    print(f"\n" + "=" * 60)
    print("📊 SESSION FEEDBACK")
    print("=" * 60)
    
    feedback = await feedback_system.generate_comprehensive_feedback(
        dialogue_history, reasoning_trace, student_profile, "justice"
    )
    
    # Display key metrics
    session_summary = feedback["session_summary"]
    print(f"\n📈 Overall Performance: {session_summary['overall_score']:.2f} ({session_summary['overall_score']*100:.0f}%)")
    print(f"📊 Reasoning Trend: {session_summary['reasoning_quality_trend']}")
    print(f"💬 Total Exchanges: {session_summary['message_count']}")
    
    # Show category scores
    print(f"\n🎯 Skill Assessment:")
    for category, score_data in feedback["category_scores"].items():
        category_name = category.replace("_", " ").title()
        score_pct = score_data["score"] * 100
        print(f"   {category_name}: {score_pct:.0f}%")
    
    # Show growth analysis
    print(f"\n🌱 Growth Analysis:")
    growth = feedback["growth_analysis"]
    if growth.get("strengths"):
        print(f"   Strengths: {growth['strengths']}")
    if growth.get("growth_areas"):
        print(f"   Growth Areas: {growth['growth_areas']}")
    
    # Show recommendations
    print(f"\n💡 Key Recommendations:")
    for i, rec in enumerate(feedback["recommendations"][:3], 1):
        print(f"   {i}. {rec['category']}: {rec['issue']}")
        print(f"      Strategy: {rec['strategies'][0] if rec['strategies'] else 'Continue practice'}")
    
    # Show next steps
    print(f"\n🚀 Next Steps:")
    for i, step in enumerate(feedback["next_steps"][:3], 1):
        print(f"   {i}. {step}")
    
    print(f"\n" + "=" * 60)
    print("🎉 Demo Complete!")
    print("This demonstration shows how the AI-Powered Socratic Dialogue Tutor:")
    print("• Detects logical fallacies and reasoning patterns in real-time")
    print("• Adapts questioning strategies based on student responses")
    print("• Maintains encouraging tone while challenging assumptions")
    print("• Provides comprehensive feedback on reasoning development")
    print("• Tracks intellectual growth throughout the dialogue")
    print("\nThe system is ready for educational use!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(run_demo_dialogue())