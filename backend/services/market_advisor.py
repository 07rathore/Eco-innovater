"""
Market Price Insights Service using Google Gemini API
Provides AI-explained market trends and selling advice
"""
import google.generativeai as genai
from backend.config import GEMINI_API_KEY, GEMINI_MODEL


def get_market_insights(crop, market_district, language='en'):
    """
    Get AI-explained market price insights and selling advice
    
    Args:
        crop: Name of the crop
        market_district: Market or district name
        language: Response language ('en', 'hi', 'bh', 'mt')
    
    Returns:
        dict: Market insights response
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
        
        # Mock market data (in production, integrate with real market APIs)
        mock_price_data = {
            'current_price_range': '₹2,500 - ₹3,000 per quintal',
            'trend': 'Stable to slightly increasing',
            'market_activity': 'Moderate'
        }
        
        # Language mapping
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'bh': 'Bhojpuri',
            'mt': 'Maithili'
        }
        response_lang = lang_map.get(language, 'English')
        
        # Construct prompt with structured format
        prompt = f"""You are a market analyst and agricultural advisor for Indian farmers.
Analyze market conditions and provide selling advice for farmers.

IMPORTANT: You MUST respond in {response_lang} language. Use simple, farmer-friendly words suitable for Indian farmers.
If {response_lang} is Bhojpuri or Maithili, use natural conversational language, NOT literal translations.

Crop: {crop}
Market/District: {market_district}

Market Data (for reference):
- Current Price Range: {mock_price_data['current_price_range']}
- Trend: {mock_price_data['trend']}
- Market Activity: {mock_price_data['market_activity']}

You MUST format your response EXACTLY as follows:

✅ What you should do:
• [Selling strategy action 1]
• [Selling strategy action 2]
• [Timing recommendation]

📌 Why this matters:
[Short explanation about market trends and factors affecting prices]

⚠️ Warning:
[Market risks, price volatility warnings, important considerations]

🌱 Tip:
[Practical selling advice, market insights, or extra guidance]

Additional Guidelines:
- Focus on advisory, not predictions or guarantees
- Consider seasonal patterns in Indian agriculture
- Provide practical, actionable advice
- Emphasize that prices are variable and market-dependent"""

        # Generate response
        response = model.generate_content(prompt)
        
        return {
            'success': True,
            'crop': crop,
            'market': market_district,
            'price_data': mock_price_data,
            'insights': response.text,
            'disclaimer': '⚠️ IMPORTANT: This is AI-generated advisory based on mock data. Market prices are highly variable. This is NOT financial advice. Always verify current prices with local markets and consult with agricultural marketing experts before making selling decisions. Prices can change rapidly and are subject to market conditions.',
            'risk_warning': 'Market prices are unpredictable and subject to various factors. Past trends do not guarantee future prices.'
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': 'Failed to generate market insights. Please try again.'
        }


