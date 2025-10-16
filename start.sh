#!/bin/bash

# Socratic Dialogue Tutor - Startup Script

echo "🧠 AI-Powered Socratic Dialogue Tutor"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    echo "   Please install Python 3.8 or higher and try again."
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.8 or higher is required. Found: $python_version"
    exit 1
fi

echo "✅ Python $python_version detected"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "📝 Please edit .env and add your OpenAI API key"
    echo "   You can get an API key from: https://platform.openai.com/api-keys"
    echo ""
    echo "Press Enter when you've added your API key..."
    read
fi

# Check if OpenAI API key is set
if ! grep -q "OPENAI_API_KEY=sk-" .env; then
    echo "⚠️  OpenAI API key not found in .env file"
    echo "   Please add your API key to the .env file"
    echo "   You can get an API key from: https://platform.openai.com/api-keys"
    exit 1
fi

echo "✅ Configuration complete"
echo ""

# Start the application
echo "🚀 Starting Socratic Dialogue Tutor..."
echo "   The application will be available at: http://localhost:8000"
echo "   Press Ctrl+C to stop the server"
echo ""

python run.py