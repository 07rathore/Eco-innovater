@echo off
echo ========================================
echo AgriTech GenAI Backend Setup & Run
echo ========================================
echo.

REM Change to script directory
cd /d %~dp0

REM Check if venv exists
if not exist "backend\venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Creating virtual environment...
    python -m venv backend\venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        echo Make sure Python is installed and in PATH
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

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
python -m pip install --upgrade pip --quiet

REM Install/upgrade dependencies
echo.
echo Installing dependencies from requirements.txt...
python -m pip install -r backend\requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist "backend\.env" (
    echo.
    echo WARNING: .env file not found in backend directory!
    echo Please create backend\.env file with your GEMINI_API_KEY
    echo Example content:
    echo GEMINI_API_KEY=your_api_key_here
    echo.
    pause
)

REM Run the Flask app
echo.
echo ========================================
echo Starting Flask Backend Server...
echo ========================================
echo.
python backend\app.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo Backend stopped with an error.
    pause
)

