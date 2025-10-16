#!/usr/bin/env python3
"""
Startup script for AI-Powered Socratic Dialogue Tutor
"""

import uvicorn
import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    # Configuration
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    reload = os.getenv("RELOAD", "true").lower() == "true"
    
    print("🧠 Starting AI-Powered Socratic Dialogue Tutor...")
    print(f"📍 Server will be available at: http://{host}:{port}")
    print("🎯 Ready to guide students through critical thinking!")
    
    # Start the server
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=reload,
        log_level="info"
    )