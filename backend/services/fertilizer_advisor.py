"""
Fertilizer Guidance Service using Google Gemini API
Provides AI-recommended fertilizer advice for crops
"""
import google.generativeai as genai
from backend.config import GEMINI_API_KEY, GEMINI_MODEL


def get_fertilizer_guidance(crop, growth_stage, language='en'):
    """
    Get AI-recommended fertilizer guidance
    
    Args:
        crop: Name of the crop
        growth_stage: Current growth stage (e.g., "Seedling", "Vegetative", "Flowering", "Fruiting")
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Fertilizer guidance response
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
        
        # Construct prompt with structured format
        prompt = f"""You are an expert agricultural advisor specializing in fertilizer management for Indian farmers.
Provide detailed fertilizer guidance for small and marginal farmers.

IMPORTANT: You MUST respond in {response_lang} language. Use simple, farmer-friendly words suitable for Indian farmers.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Crop: {crop}
Growth Stage: {growth_stage}

You MUST format your response EXACTLY as follows:

✅ What you should do:
• [Fertilizer type and NPK ratio - specific recommendation]
• [Dosage per acre/hectare in Indian units - exact quantities]
• [Application timing - when to apply]
• [Application method - how to apply]

📌 Why this matters:
[Short explanation about why this fertilizer and timing is important for this growth stage]

⚠️ Warning:
[Safety precautions, things to avoid, risks]

🌱 Tip:
[Cost-effective alternatives, organic options, or extra helpful advice]

Additional Guidelines:
- Use Indian measurement units (kg, quintals, acres)
- Mention specific Indian fertilizer brands/types if helpful
- Provide practical, actionable advice
- Consider cost-effectiveness for small farmers
- Include organic alternatives where possible"""

        # Generate response
        response = model.generate_content(prompt)
        
        return {
            'success': True,
            'crop': crop,
            'growth_stage': growth_stage,
            'guidance': response.text,
            'ai_generated': True,
            'disclaimer': 'This is an AI-generated advisory. Please verify with local agricultural experts before application.'
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate fertilizer guidance. Please try again.'
        }


