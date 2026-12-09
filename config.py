"""
Configuration settings for the Travel Concierge Agent
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

# App Configuration
APP_TITLE = "AI Travel Concierge Agent"
APP_ICON = "🧳"

# Budget levels
BUDGET_LEVELS = ["Low", "Medium", "High"]

# Available interests
INTERESTS = [
    "Adventure",
    "Food & Cuisine",
    "Shopping",
    "Nature & Hiking",
    "Culture & History",
    "Relaxation & Spa",
    "Nightlife",
    "Photography",
    "Wildlife",
    "Beach"
]

# Trip constraints
MIN_DAYS = 1
MAX_DAYS = 30
MIN_DESTINATION_LENGTH = 2
MAX_DESTINATION_LENGTH = 100
MIN_INTERESTS = 1
MAX_INTERESTS = 10

# Validation messages
VALIDATION_MESSAGES = {
    "destination_empty": "Destination cannot be empty",
    "destination_short": "Destination name too short (minimum 2 characters)",
    "destination_long": "Destination name too long (maximum 100 characters)",
    "destination_invalid": "Destination contains invalid characters",
    "days_invalid": "Trip must be between 1 and 30 days",
    "interests_empty": "Please select at least one interest",
    "interests_too_many": "Please select maximum 10 interests",
    "budget_invalid": "Invalid budget selection",
    "api_key_missing": "OpenAI API key not found in environment",
}

# Agent configuration
AGENT_TYPE = "zero-shot-react-description"
AGENT_VERBOSE = False
AGENT_HANDLE_PARSING_ERRORS = True

# Streamlit configuration
STREAMLIT_THEME = "light"
STREAMLIT_LAYOUT = "wide"

# UI Emojis and messages
UI_MESSAGES = {
    "loading": "✨ Generating your personalized travel plan...",
    "success": "✅ Your personalized travel plan is ready!",
    "error": "❌ An error occurred",
    "warning": "⚠️",
    "info": "ℹ️",
}
