"""
Configuration file for the AgriTech GenAI Platform
Handles API keys and environment settings
"""
import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env file from backend directory
backend_dir = Path(__file__).parent
env_path = backend_dir / '.env'
load_dotenv(dotenv_path=env_path)

# Google Gemini API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
# Model name - using gemini-2.5-flash as confirmed working model
GEMINI_MODEL = 'gemini-2.5-flash'

# WeatherAPI.com Configuration
# Get your API key from https://www.weatherapi.com/
WEATHERAPI_KEY = os.getenv('WEATHERAPI_KEY', '')

# Flask Configuration
FLASK_HOST = '127.0.0.1'
FLASK_PORT = 5000
FLASK_DEBUG = True

# CORS Configuration
CORS_ORIGINS = [
    'http://127.0.0.1:5500', 
    'http://localhost:5500', 
    'http://127.0.0.1:8000', 
    'http://localhost:8000',
    'http://127.0.0.1:3000',
    'http://localhost:3000'
]

