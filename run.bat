@echo off
REM Socratic Dialogue Tutor - Run Script for Windows
REM This script sets up and runs the application

echo 🎓 Starting Socratic Dialogue Tutor...
echo.

REM Check if .env exists
if not exist .env (
    echo ⚠️  Warning: .env file not found!
    echo Creating .env from .env.example...
    copy .env.example .env
    echo 📝 Please edit .env and add your OpenAI API key
    echo.
)

REM Check if virtual environment exists
if not exist venv (
    echo 📦 Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo 📥 Installing dependencies...
pip install -q -r requirements.txt

echo.
echo ✅ Setup complete!
echo.
echo 🚀 Starting application...
echo 📍 Open http://localhost:5000 in your browser
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the application
python app.py

pause
