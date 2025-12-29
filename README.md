# 🌱 AgriTech GenAI Platform

A hackathon-ready, AI-powered agricultural intelligence platform for Indian farmers, built with Google Gemini API.

## 🎯 Project Overview

AgriTech GenAI is a full-stack web platform that leverages Generative AI to provide personalized agricultural advice to Indian farmers. The platform offers four core features:

1. **🌱 AI Crop Advisory** - Personalized crop advice based on location, season, and crop type
2. **🌦️ Weather-Based Alerts** - AI-explained weather conditions with preventive farming advice
3. **🧪 Fertilizer Guidance System** - Smart fertilizer recommendations with dosage and timing
4. **💰 Market Price Insights** - AI-explained price trends and selling strategy advice

## 🛠️ Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern, responsive design with animations
- **JavaScript (ES6+)** - Interactive UI and API communication
- **No heavy frameworks** - Lightweight, hackathon-friendly

### Backend
- **Python 3.8+** - Core language
- **Flask** - REST API framework
- **Google Gemini API** - AI model (gemini-1.5-flash)
- **flask-cors** - CORS handling

### AI
- **Google Gemini 1.5 Flash** - Fast, efficient AI responses
- **Role-based prompting** - Context-aware for Indian farmers
- **Safety disclaimers** - Built into all responses

## 📁 Project Structure

```
agri-genai-platform/
│
├── backend/
│   ├── app.py                 # Flask application and API routes
│   ├── config.py              # Configuration and environment variables
│   ├── requirements.txt       # Python dependencies
│   └── services/
│       ├── crop_advisor.py    # Crop advisory service
│       ├── weather_advisor.py # Weather alert service
│       ├── fertilizer_advisor.py # Fertilizer guidance service
│       └── market_advisor.py  # Market insights service
│
├── frontend/
│   ├── pages/
│   │   ├── index.html         # Home page
│   │   ├── crop.html          # Crop advisory page
│   │   ├── weather.html       # Weather alerts page
│   │   ├── fertilizer.html    # Fertilizer guide page
│   │   ├── market.html        # Market prices page
│   │   └── about.html         # About/Vision page
│   │
│   ├── css/
│   │   ├── main.css           # Main stylesheet
│   │   └── animations.css     # Animation styles
│   │
│   ├── js/
│   │   ├── api.js             # API communication
│   │   ├── ui.js              # UI interactions
│   │   └── animations.js      # Animation utilities
│   │
│   └── assets/
│       └── icons/             # Icon assets (if any)
│
├── README.md                  # This file
└── .gitignore                 # Git ignore rules
```


### Security Best Practices

- ✅ Store API key in `.env` file (already in `.gitignore`)
- ✅ Never commit API keys to version control
- ✅ Never expose API keys in frontend code
- ✅ Use environment variables for production

## 📡 API Endpoints

### Base URL
```
http://127.0.0.1:5000
```

### Endpoints

#### 1. Crop Advice
```
POST /api/crop-advice
Body: {
  "crop_name": "Wheat",
  "location": "Punjab",
  "month_season": "Rabi"
}
```

#### 2. Weather Alert
```
POST /api/weather-alert
Body: {
  "location": "Punjab"
}
```

#### 3. Fertilizer Guidance
```
POST /api/fertilizer
Body: {
  "crop": "Wheat",
  "growth_stage": "Vegetative"
}
```

#### 4. Market Insights
```
POST /api/market
Body: {
  "crop": "Wheat",
  "market_district": "Ludhiana, Punjab"
}
```

#### 5. Health Check
```
GET /api/health
```

## 🎨 Features

### Frontend Features
- ✅ Responsive design (mobile-first)
- ✅ Smooth page transitions
- ✅ Animated cards and buttons
- ✅ Loading states
- ✅ Error handling UI
- ✅ AI response typing effect
- ✅ Mobile hamburger menu

### Backend Features
- ✅ RESTful API architecture
- ✅ Modular service structure
- ✅ Error handling
- ✅ CORS enabled
- ✅ Environment-based configuration
- ✅ Role-based AI prompting

### AI Features
- ✅ Context-aware responses for Indian farmers
- ✅ Farmer-friendly language
- ✅ Safety disclaimers
- ✅ No hallucinated guarantees
- ✅ Regional considerations

## 🎯 Hackathon Pitch Summary

**Problem:** Small and marginal farmers in India lack access to timely, expert agricultural advice, leading to suboptimal farming decisions.

**Solution:** AgriTech GenAI leverages Google Gemini AI to provide instant, personalized agricultural intelligence through an easy-to-use web platform.

**Key Differentiators:**
- AI-powered, not rule-based
- Farmer-friendly language
- Multi-feature platform (crop, weather, fertilizer, market)
- Hackathon-ready (minimal setup)
- Scalable architecture

**Impact:** Empowers farmers with AI-driven insights for better crop management, weather preparedness, fertilizer optimization, and market timing.

## 🔮 Future Scope

- **WhatsApp Integration** - Deliver advice via WhatsApp
- **Voice Interface** - Voice queries in regional languages
- **Regional Languages** - Hindi, Punjabi, Tamil, Telugu support
- **Real Weather APIs** - IMD integration
- **Real Market Data** - Agricultural market API integration
- **Mobile App** - Native mobile application
- **Offline Mode** - Cached advice for low connectivity areas

## ⚠️ Important Disclaimers

1. **AI-Generated Content:** All advisories are AI-generated and for guidance purposes only.
2. **Mock Data:** Weather and market data in this demo are mock data. Production would use real APIs.
3. **Not Financial Advice:** Market insights are advisory, not financial predictions.
4. **Consult Experts:** Always consult local agricultural experts for critical decisions.



## 📝 Development Notes

- Backend runs on Flask development server (not production-ready)
- Frontend uses vanilla JavaScript (no build step required)
- All AI prompts are role-based and context-aware
- Error handling is implemented at both frontend and backend
- Responsive design tested on mobile and desktop

## 🤝 Contributing

This is a hackathon project. For improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is built for hackathon demonstration purposes.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- Indian farmers for inspiration
- Open-source community for tools and libraries

---

**Built with ❤️ for Indian Farmers**

For questions or issues, please check the troubleshooting section or review the code comments.

