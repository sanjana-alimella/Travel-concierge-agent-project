#!/bin/bash

# Travel Concierge Agent - Startup Script for macOS/Linux

echo ""
echo "============================================"
echo "   AI Travel Concierge Agent"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Check if .env file exists
if [ ! -f .env ]; then
    echo ""
    echo "WARNING: .env file not found!"
    echo "Please create a .env file with your OpenAI API key:"
    echo ""
    echo "  1. Copy .env.example to .env"
    echo "  2. Add your OpenAI API key: OPENAI_API_KEY=sk-..."
    echo ""
fi

# Check if virtual environment exists
if [ ! -d venv ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
source venv/bin/activate

# Install/update requirements
echo ""
echo "Installing required packages..."
pip install -q -r requirements.txt

# Run the Streamlit app
echo ""
echo "Starting Travel Concierge Agent..."
echo "The app will open in your browser at http://localhost:8501"
echo ""
streamlit run app.py
