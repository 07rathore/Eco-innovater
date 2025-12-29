"""
Flask Backend for AgriTech GenAI Platform
REST API endpoints for AI-driven agricultural intelligence
"""
import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from flask import Flask, request, jsonify
from flask_cors import CORS
from backend.services.crop_advisor import get_crop_advice
from backend.services.weather_advisor import get_weather_alert
from backend.services.fertilizer_advisor import get_fertilizer_guidance
from backend.services.market_advisor import get_market_insights
from backend.services.alert_service import get_farmer_alerts, get_all_alerts
from backend.config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG, CORS_ORIGINS

app = Flask(__name__)
# Allow all origins in development mode for easier testing
if FLASK_DEBUG:
    CORS(app, origins='*')
else:
    CORS(app, origins=CORS_ORIGINS)


@app.route('/api/crop-advice', methods=['POST'])
def crop_advice():
    """API endpoint for crop advisory"""
    import json
    log_path = Path(__file__).parent.parent / '.cursor' / 'debug.log'
    try:
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:26','message':'Route /api/crop-advice called','data':{},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'A'})+'\n')
        # #endregion
        
        data = request.get_json()
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:30','message':'Request data received','data':{'hasData':bool(data),'keys':list(data.keys()) if data else []},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'D'})+'\n')
        # #endregion
        
        # Validate inputs
        crop_name = data.get('crop_name', '').strip()
        location = data.get('location', '').strip()
        month_season = data.get('month_season', '').strip()
        language = data.get('language', 'en').strip()  # Default to English
        
        if not all([crop_name, location, month_season]):
            # #region agent log
            with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:36','message':'Validation failed','data':{'crop_name':crop_name,'location':location,'month_season':month_season},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'D'})+'\n')
            # #endregion
            return jsonify({
                'success': False,
                'error': 'Missing required fields: crop_name, location, month_season'
            }), 400
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:43','message':'Calling get_crop_advice service','data':{'crop_name':crop_name,'location':location,'month_season':month_season,'language':language},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Get AI advice
        result = get_crop_advice(crop_name, location, month_season, language)
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:46','message':'Service returned result','data':{'success':result.get('success'),'hasError':bool(result.get('error')),'error':result.get('error','')[:100] if result.get('error') else ''},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    
    except Exception as e:
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:50','message':'Exception in route handler','data':{'errorType':type(e).__name__,'errorMessage':str(e)},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'E'})+'\n')
        # #endregion
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Internal server error'
        }), 500


@app.route('/api/weather-alert', methods=['POST'])
def weather_alert():
    """API endpoint for weather alerts"""
    import json
    log_path = Path(__file__).parent.parent / '.cursor' / 'debug.log'
    try:
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:59','message':'Route /api/weather-alert called','data':{},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'A'})+'\n')
        # #endregion
        
        data = request.get_json()
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:63','message':'Request data received','data':{'hasData':bool(data),'keys':list(data.keys()) if data else []},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'D'})+'\n')
        # #endregion
        
        # Validate inputs
        location = data.get('location', '').strip()
        language = data.get('language', 'en').strip()  # Default to English
        
        if not location:
            # #region agent log
            with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:69','message':'Validation failed','data':{'location':location},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'D'})+'\n')
            # #endregion
            return jsonify({
                'success': False,
                'error': 'Missing required field: location'
            }), 400
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:76','message':'Calling get_weather_alert service','data':{'location':location,'language':language},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        # Get AI weather advisory
        result = get_weather_alert(location, language)
        
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:79','message':'Service returned result','data':{'success':result.get('success'),'hasError':bool(result.get('error')),'error':result.get('error','')[:100] if result.get('error') else ''},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'C'})+'\n')
        # #endregion
        
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    
    except Exception as e:
        # #region agent log
        with open(log_path, 'a', encoding='utf-8') as f: f.write(json.dumps({'location':'app.py:83','message':'Exception in route handler','data':{'errorType':type(e).__name__,'errorMessage':str(e)},'timestamp':int(__import__('time').time()*1000),'sessionId':'debug-session','runId':'run1','hypothesisId':'E'})+'\n')
        # #endregion
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Internal server error'
        }), 500


@app.route('/api/fertilizer', methods=['POST'])
def fertilizer():
    """API endpoint for fertilizer guidance"""
    try:
        data = request.get_json()
        
        # Validate inputs
        crop = data.get('crop', '').strip()
        growth_stage = data.get('growth_stage', '').strip()
        language = data.get('language', 'en').strip()  # Default to English
        
        if not all([crop, growth_stage]):
            return jsonify({
                'success': False,
                'error': 'Missing required fields: crop, growth_stage'
            }), 400
        
        # Get AI fertilizer guidance
        result = get_fertilizer_guidance(crop, growth_stage, language)
        
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Internal server error'
        }), 500


@app.route('/api/market', methods=['POST'])
def market():
    """API endpoint for market price insights"""
    try:
        data = request.get_json()
        
        # Validate inputs
        crop = data.get('crop', '').strip()
        market_district = data.get('market_district', '').strip()
        language = data.get('language', 'en').strip()  # Default to English
        
        if not all([crop, market_district]):
            return jsonify({
                'success': False,
                'error': 'Missing required fields: crop, market_district'
            }), 400
        
        # Get AI market insights
        result = get_market_insights(crop, market_district, language)
        
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Internal server error'
        }), 500


@app.route('/api/alerts', methods=['POST'])
def alerts():
    """API endpoint for farmer alerts"""
    try:
        data = request.get_json() or {}
        
        # Optional inputs
        location = data.get('location', '').strip() or None
        language = data.get('language', 'en').strip()  # Default to English
        get_all = data.get('get_all', False)  # Get multiple alerts for demo
        
        if get_all:
            # Get multiple alerts for alerts page
            result = get_all_alerts(language)
        else:
            # Get single alert
            result = get_farmer_alerts(location, language)
        
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Internal server error'
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AgriTech GenAI Platform API'
    }), 200


if __name__ == '__main__':
    print("🌱 Starting AgriTech GenAI Platform Backend...")
    print(f"📍 Server running at http://{FLASK_HOST}:{FLASK_PORT}")
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)

