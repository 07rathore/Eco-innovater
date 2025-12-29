"""
Farmer Alert Service using Google Gemini API
Provides AI-generated alerts for farmers (rainfall, heatwave, fertilizer timing, market prices)
"""
import google.generativeai as genai
from backend.config import GEMINI_API_KEY, GEMINI_MODEL
import random


def get_farmer_alerts(location=None, language='en'):
    """
    Get AI-generated farmer alerts
    
    Args:
        location: Optional location (State/District in India)
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Farmer alerts response
    """
    try:
        if not GEMINI_API_KEY:
            return {
                'success': False,
                'error': 'Gemini API key is not configured.',
                'message': 'Please set GEMINI_API_KEY in your .env file.'
            }
        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        # Language mapping
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'bh': 'Bhojpuri',
            'mt': 'Maithili'
        }
        response_lang = lang_map.get(language, 'English')
        
        # Mock alert scenarios (in production, integrate with real weather/market APIs)
        alert_scenarios = [
            {
                'type': 'rainfall',
                'icon': '🌧',
                'title': 'Excessive Rainfall Alert',
                'condition': 'Heavy rainfall expected in next 48 hours'
            },
            {
                'type': 'heatwave',
                'icon': '🔥',
                'title': 'Heatwave Warning',
                'condition': 'High temperatures above 40°C expected'
            },
            {
                'type': 'fertilizer',
                'icon': '🧪',
                'title': 'Fertilizer Timing Alert',
                'condition': 'Optimal time for fertilizer application'
            },
            {
                'type': 'market',
                'icon': '💰',
                'title': 'Market Price Alert',
                'condition': 'Significant price movement detected'
            }
        ]
        
        # Select a random alert scenario for demo
        selected_alert = random.choice(alert_scenarios)
        
        location_text = f" for {location}" if location else " in your region"
        
        # Construct prompt
        prompt = f"""You are an agricultural alert system for Indian farmers.
Generate a short, actionable alert notification.

IMPORTANT: You MUST respond in {response_lang} language. Use simple, farmer-friendly words suitable for Indian farmers.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Alert Type: {selected_alert['title']}
Condition: {selected_alert['condition']}
Location: {location_text if location else 'General region'}

Generate a short alert message (2-3 sentences maximum) that:
1. Clearly states the alert condition
2. Provides immediate action steps (what farmers should do)
3. Is urgent and action-oriented
4. Uses simple language

Format your response as a brief, direct alert message only. No headers or formatting symbols."""
        
        # Generate response
        response = model.generate_content(prompt)
        alert_message = response.text.strip()
        
        return {
            'success': True,
            'alerts': [
                {
                    'type': selected_alert['type'],
                    'icon': selected_alert['icon'],
                    'title': selected_alert['title'],
                    'message': alert_message,
                    'location': location or 'General',
                    'priority': 'high' if selected_alert['type'] in ['rainfall', 'heatwave'] else 'medium'
                }
            ],
            'disclaimer': 'This is an AI-generated alert based on mock data. For accurate alerts, consult official weather and market services.'
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate alerts. Please try again.'
        }


def get_all_alerts(language='en'):
    """
    Get multiple alerts for demo purposes
    
    Args:
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Multiple alerts response
    """
    try:
        if not GEMINI_API_KEY:
            return {
                'success': False,
                'error': 'Gemini API key is not configured.',
                'message': 'Please set GEMINI_API_KEY in your .env file.'
            }
        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        # Language mapping
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'bh': 'Bhojpuri',
            'mt': 'Maithili'
        }
        response_lang = lang_map.get(language, 'English')
        
        # Generate alerts for different types
        alert_types = [
            {'type': 'rainfall', 'icon': '🌧', 'title': 'Excessive Rainfall Alert'},
            {'type': 'heatwave', 'icon': '🔥', 'title': 'Heatwave Warning'},
            {'type': 'fertilizer', 'icon': '🧪', 'title': 'Fertilizer Timing Alert'},
            {'type': 'market', 'icon': '💰', 'title': 'Market Price Alert'}
        ]
        
        alerts = []
        for alert_info in alert_types:
            prompt = f"""Generate a short, actionable alert for Indian farmers in {response_lang} language.
Alert Type: {alert_info['title']}

IMPORTANT: Respond in {response_lang}. Use simple, farmer-friendly words.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Generate a brief alert (2-3 sentences) with:
1. Clear condition statement
2. Immediate action steps
3. Simple, urgent language

Format as brief message only."""
            
            try:
                response = model.generate_content(prompt)
                alerts.append({
                    'type': alert_info['type'],
                    'icon': alert_info['icon'],
                    'title': alert_info['title'],
                    'message': response.text.strip(),
                    'priority': 'high' if alert_info['type'] in ['rainfall', 'heatwave'] else 'medium'
                })
            except:
                # Fallback message if AI fails
                alerts.append({
                    'type': alert_info['type'],
                    'icon': alert_info['icon'],
                    'title': alert_info['title'],
                    'message': f"Important alert: {alert_info['title']}. Please take necessary precautions.",
                    'priority': 'high' if alert_info['type'] in ['rainfall', 'heatwave'] else 'medium'
                })
        
        return {
            'success': True,
            'alerts': alerts,
            'disclaimer': 'This is an AI-generated alert based on mock data. For accurate alerts, consult official weather and market services.'
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate alerts. Please try again.'
        }


