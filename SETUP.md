# Quick Setup Guide

## 1. Backend Setup (5 minutes)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo GEMINI_API_KEY=your_api_key_here > .env

# Run the server (from project root)
cd ..
python backend/app.py
```

## 2. Frontend Setup (2 minutes)

**Option 1: VS Code Live Server (Recommended)**
1. Install "Live Server" extension
2. Right-click `frontend/pages/index.html`
3. Select "Open with Live Server"

**Option 2: Python HTTP Server**
```bash
cd frontend
python -m http.server 8000
# Open http://localhost:8000/pages/index.html
```

## 3. Get API Key

1. Visit: https://makersuite.google.com/app/apikey
2. Sign in and create API key
3. Add to `backend/.env`:
   ```
   GEMINI_API_KEY=your_actual_key_here
   ```

## 4. Test

1. Backend running on `http://127.0.0.1:5000`
2. Frontend open in browser
3. Go to "Crop Advisory" page
4. Enter: Crop=Wheat, Location=Punjab, Season=Rabi
5. Click "Get AI Advice"

Done! 🎉


