@echo off
REM AI Coding Assistant - Startup Script for Windows

echo.
echo 🤖 AI Coding Assistant Startup
echo ==============================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.9+
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo ✅ Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  .env file not found
    echo 📝 Creating .env from .env.example...
    copy .env.example .env
    echo ⚠️  Please edit .env and add your OpenAI API key
    exit /b 1
)

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt -q

REM Run Streamlit
echo.
echo 🚀 Starting AI Coding Assistant...
echo 🌐 Open http://localhost:8501 in your browser
echo.
streamlit run app.py

pause
