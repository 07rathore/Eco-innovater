"""
Crop Advisory Service using Google Gemini API
Provides AI-driven crop advice for Indian farmers
"""
import google.generativeai as genai
from backend.config import GEMINI_API_KEY, GEMINI_MODEL


def get_crop_advice(crop_name, location, month_season, language='en'):
    """
    Get AI-generated crop advisory based on inputs
    
    Args:
        crop_name: Name of the crop
        location: State/District in India
        month_season: Month or season (e.g., "January", "Rabi", "Kharif")
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Structured crop advisory response
    """
    from pathlib import Path
    log_path = Path(__file__).parent.parent.parent / '.cursor' / 'debug.log'
    try:
        if not GEMINI_API_KEY:
            return {
                'success': False,
                'error': 'Gemini API key is not configured.',
                'message': 'Please set GEMINI_API_KEY in your .env file.'
            }

        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:21','message':'get_crop_advice called','data':{'crop_name':crop_name,'location':location,'month_season':month_season},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:23','message':'Checking API key and model','data':{'hasKey':bool(GEMINI_API_KEY),'keyLength':len(GEMINI_API_KEY) if GEMINI_API_KEY else 0,'modelName':GEMINI_MODEL,'modelType':type(GEMINI_MODEL).__name__},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Use the configured model name directly (gemini-2.5-flash as confirmed working)
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:25','message':'Gemini model configured','data':{'model':GEMINI_MODEL,'modelNameFromConfig':GEMINI_MODEL},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Language mapping
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'bh': 'Bhojpuri',
            'mt': 'Maithili'
        }
        response_lang = lang_map.get(language, 'English')
        
        # Construct prompt with role-based context and structured format
        prompt = f"""You are an expert agricultural advisor specializing in Indian farming practices. 
Provide practical, farmer-friendly advice for small and marginal farmers in India.

IMPORTANT: You MUST respond in {response_lang} language. Use simple, farmer-friendly words suitable for Indian farmers.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Crop: {crop_name}
Location: {location}
Season/Month: {month_season}

You MUST format your response EXACTLY as follows:

✅ What you should do:
• [Action 1 - clear and specific]
• [Action 2 - clear and specific]
• [Action 3 - clear and specific]

📌 Why this matters:
[Short explanation paragraph about why these actions are important]

⚠️ Warning:
[Important risks or things to avoid]

🌱 Tip:
[Extra helpful advice]

Additional Guidelines:
- Use simple, clear language that Indian farmers can understand
- Focus on cost-effective solutions suitable for small farmers
- Mention specific Indian fertilizer brands/types if relevant
- Include regional considerations for the location
- Avoid making guarantees or predictions
- Keep each section concise and actionable"""

        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:51','message':'Calling Gemini API','data':{'promptLength':len(prompt)},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Generate response
        response = model.generate_content(prompt)
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:54','message':'Gemini response received','data':{'hasResponse':bool(response),'hasText':bool(response.text) if response else False},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Extract text
        advice_text = response.text
        
        # Structure the response
        return {
            'success': True,
            'crop': crop_name,
            'location': location,
            'season': month_season,
            'advice': advice_text,
            'disclaimer': 'This is an AI-generated advisory. Please consult local agricultural experts for critical decisions.'
        }
    
    except Exception as e:
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'crop_advisor.py:66','message':'Exception in get_crop_advice','data':{'errorType':type(e).__name__,'errorMessage':str(e)},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate crop advice. Please try again.'
        }

