@echo off
echo ========================================
echo AgriTech GenAI Backend Setup Script
echo ========================================
echo.

REM Change to script directory
cd /d %~dp0

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Create virtual environment if it doesn't exist
if not exist "backend\venv" (
    echo Creating virtual environment...
    python -m venv backend\venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
) else (
    echo Virtual environment already exists.
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call backend\venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies from requirements.txt...
python -m pip install -r backend\requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Check if .env file exists
echo.
if not exist "backend\.env" (
    echo WARNING: .env file not found!
    echo.
    echo Creating template .env file...
    (
        echo GEMINI_API_KEY=your_api_key_here
    ) > backend\.env
    echo Template .env file created at backend\.env
    echo Please edit it and add your Google Gemini API key
) else (
    echo .env file found ✓
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the backend, use: run_backend.bat
echo Or manually activate venv and run: python backend\app.py
echo.
pause

