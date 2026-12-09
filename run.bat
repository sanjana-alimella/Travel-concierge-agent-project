@echo off
REM Travel Concierge Agent - Startup Script for Windows

echo.
echo ============================================
echo   AI Travel Concierge Agent
echo ============================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist .env (
    echo.
    echo WARNING: .env file not found!
    echo Please create a .env file with your OpenAI API key:
    echo.
    echo   1. Copy .env.example to .env
    echo   2. Add your OpenAI API key: OPENAI_API_KEY=sk-...
    echo.
    pause
)

REM Check if virtual environment exists
if not exist venv (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo.
echo Installing required packages...
pip install -q -r requirements.txt

REM Run the Streamlit app
echo.
echo Starting Travel Concierge Agent...
echo The app will open in your browser at http://localhost:8501
echo.
streamlit run app.py

pause
