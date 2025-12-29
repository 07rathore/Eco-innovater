"""
Weather Advisory Service using Google Gemini API
Provides AI-explained weather alerts and preventive advice
"""
import google.generativeai as genai
import requests
from backend.config import GEMINI_API_KEY, GEMINI_MODEL, WEATHERAPI_KEY


def _get_weatherapi_data(location):
    """
    Get current weather data using WeatherAPI.com.
    """
    print(f"DEBUG: Using WEATHERAPI_KEY: {WEATHERAPI_KEY[:5]}... for location: {location}") # Debug print
    WEATHERAPI_URL = f"http://api.weatherapi.com/v1/current.json?key={WEATHERAPI_KEY}&q={location}"
    response = requests.get(WEATHERAPI_URL)
    response.raise_for_status()
    data = response.json()
    
    # Check for API-specific error message
    if "error" in data:
        error_message = data["error"]["message"]
        raise requests.exceptions.RequestException(f"WeatherAPI Error: {error_message}")

    try:
        # Extract relevant data
        weather_data = {
            'temperature': f"{data['current']['temp_c']}°C",
            'humidity': f"{data['current']['humidity']}%",
            'wind_speed': f"{data['current']['wind_kph']} km/h",
            'condition': data['current']['condition']['text'].capitalize(),
            'city_name': data['location']['name']
        }
        # WeatherAPI.com current API does not directly provide rainfall probability,
        # but we can infer or use a placeholder
        weather_data['rainfall_probability'] = 'N/A' 
        
        return weather_data
    except KeyError as e:
        raise ValueError(f"Failed to parse weather data from WeatherAPI.com response: Missing key {e}. Response: {data}")



def get_weather_alert(location, language='en'):
    """
    Get AI-explained weather alerts and preventive advice
    
    Args:
        location: State/District in India
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Weather alert and advisory response
    """
    import traceback # Import traceback module for detailed error logging
    try: # Outer try block to catch any unexpected errors
        if not WEATHERAPI_KEY:
            return {
                'success': False,
                'error': 'WeatherAPI.com API key is not configured.',
                'message': 'Please set WEATHERAPI_KEY in your .env file.'
            }
        
        if not GEMINI_API_KEY:
            return {
                'success': False,
                'error': 'Gemini API key is not configured.',
                'message': 'Please set GEMINI_API_KEY in your .env file.'
            }

        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        # Get real weather data from WeatherAPI.com
        real_weather_data = _get_weatherapi_data(location)
        
        # Language mapping
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'bh': 'Bhojpuri',
            'mt': 'Maithili'
        }
        response_lang = lang_map.get(language, 'English')
        
        # Construct prompt with structured format
        prompt = f"""You are a weather and agricultural expert for Indian farmers.
Analyze the following weather conditions for {real_weather_data['city_name']} and provide actionable advice.

IMPORTANT: You MUST respond in {response_lang} language. Use simple, farmer-friendly words suitable for Indian farmers.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Weather Data:
- Temperature: {real_weather_data['temperature']}
- Humidity: {real_weather_data['humidity']}
- Rainfall Probability: {real_weather_data['rainfall_probability']}
- Wind Speed: {real_weather_data['wind_speed']}
- Condition: {real_weather_data['condition']}

You MUST format your response EXACTLY as follows:

✅ What you should do:
• [Action 1 - specific protective measure]
• [Action 2 - specific protective measure]
• [Action 3 - timing or activity recommendation]

📌 Why this matters:
[Short explanation about how weather conditions affect farming in this location]

⚠️ Warning:
[Specific weather alerts, risks, or things to avoid]

🌱 Tip:
[Best times for activities, cost-effective measures, or extra advice]

Additional Guidelines:
- Use simple, clear language
- Focus on practical, immediate actions
- Consider regional farming patterns in {location}
- Include cost-effective protective measures"""

        # Generate response
        response = model.generate_content(prompt)
        
        return {
            'success': True,
            'location': real_weather_data['city_name'],
            'weather_data': real_weather_data,
            'explanation': response.text,
            'disclaimer': 'This is an AI-generated advisory based on real-time WeatherAPI.com data. For critical decisions, always consult local agricultural experts and official weather forecasts.'
        }
    
    except requests.exceptions.RequestException as req_err:
        return {
            'success': False,
            'error': str(req_err),
            'message': 'Failed to retrieve weather data from WeatherAPI.com. Please check your API key or internet connection.'
        }
    except Exception as e:
        # Log the full traceback for any unexpected errors
        print("ERROR: An unexpected error occurred in get_weather_alert:")
        traceback.print_exc() # This prints the full traceback
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate weather advisory due to an internal error. Check backend logs for details.'
        }


