#!/usr/bin/env python3
"""
Socratic Dialogue Tutor - Main Application Runner
"""

import os
import sys
import uvicorn
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

def main():
    """Main entry point for the Socratic Tutor application"""
    
    # Check if .env file exists
    env_file = Path(__file__).parent / ".env"
    if not env_file.exists():
        print("⚠️  Warning: .env file not found. Please create one from .env.example")
        print("   You'll need to set your OPENAI_API_KEY to use the application.")
        print()
    
    # Set default environment variables
    os.environ.setdefault("HOST", "0.0.0.0")
    os.environ.setdefault("PORT", "8000")
    os.environ.setdefault("DEBUG", "True")
    
    # Get configuration from environment
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    print("🧠 Starting Socratic Dialogue Tutor...")
    print(f"   Host: {host}")
    print(f"   Port: {port}")
    print(f"   Debug: {debug}")
    print()
    print("📚 Available topics:")
    print("   • Justice and Ethics")
    print("   • Free Will and Determinism") 
    print("   • Truth and Knowledge")
    print("   • Moral Responsibility")
    print("   • The Nature of Reality")
    print("   • Political Authority")
    print()
    print(f"🌐 Application will be available at: http://{host}:{port}")
    print("   Press Ctrl+C to stop the server")
    print()
    
    # Start the server
    try:
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            reload=debug,
            log_level="info" if not debug else "debug"
        )
    except KeyboardInterrupt:
        print("\n👋 Socratic Tutor stopped. Thank you for using the application!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()