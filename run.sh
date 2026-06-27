#!/bin/bash

# AI Coding Assistant - Startup Script

echo "🤖 AI Coding Assistant Startup"
echo "=============================="

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.9+"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found"
    echo "📝 Creating .env from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your OpenAI API key"
    exit 1
fi

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt -q

# Run Streamlit
echo "🚀 Starting AI Coding Assistant..."
echo "🌐 Open http://localhost:8501 in your browser"
streamlit run app.py
