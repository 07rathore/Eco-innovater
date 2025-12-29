# Virtual Environment Setup Guide

## Is it an issue?

**Short answer:** Not critical, but **recommended** for best practices.

Installing packages globally (without venv) works, but:
- ✅ **Works fine** if you only have one Python project
- ⚠️ **Can cause conflicts** if you have multiple projects with different package versions
- ⚠️ **Harder to manage** dependencies

## Option 1: Keep it as-is (if working)

If your backend is running fine, you can continue without venv. Just make sure:
- All packages are installed: `pip list` should show Flask, flask-cors, google-generativeai, python-dotenv
- Backend starts without import errors

## Option 2: Set up Virtual Environment (Recommended)

### Step 1: Create Virtual Environment

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# You should see (venv) in your prompt
```

### Step 2: Install Packages in Venv

```bash
# Make sure venv is activated (you should see (venv))
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
pip list
# Should show: Flask, flask-cors, google-generativeai, python-dotenv
```

### Step 4: Run Backend

```bash
# Go back to project root
cd ..

# Run backend (venv should still be active)
python backend\app.py
```

### Step 5: Deactivate (when done)

```bash
deactivate
```

## Quick Check: Are packages installed?

Run this to check:
```bash
python -c "import flask; print('Flask: OK')"
python -c "import flask_cors; print('flask-cors: OK')"
python -c "import google.generativeai; print('google-generativeai: OK')"
python -c "import dotenv; print('python-dotenv: OK')"
```

If all print "OK", you're good to go!

## Troubleshooting

### If backend won't start due to missing packages:

```bash
# Install all at once
pip install Flask==3.0.0 flask-cors==4.0.0 google-generativeai==0.3.2 python-dotenv==1.0.0
```

### If you want to clean up and start fresh with venv:

```bash
# 1. Create venv
cd backend
python -m venv venv
venv\Scripts\activate

# 2. Install packages
pip install -r requirements.txt

# 3. Test
python ..\backend\app.py
```

## Recommendation

For a hackathon project, **either approach works**. If it's running fine now, you can keep it. But if you want to be more organized, set up venv - it only takes 2 minutes!


