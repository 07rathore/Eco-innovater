# How to Start the Backend

## Correct Command (from project root)

Make sure you're in: `F:\PROGRAMMING\Agritech`

Then run:
```bash
python backend\app.py
```

OR use the batch file:
```bash
run_backend.bat
```

## Common Errors

### Error: "can't open file 'backend\\backend\\app.py'"
**Cause:** You're running the command from inside the `backend` folder
**Solution:** Go back to project root (`F:\PROGRAMMING\Agritech`) and run `python backend\app.py`

### Error: "ModuleNotFoundError"
**Cause:** Dependencies not installed
**Solution:** 
```bash
cd backend
pip install -r requirements.txt
cd ..
python backend\app.py
```

### Error: "GEMINI_API_KEY not found"
**Cause:** .env file missing or wrong location
**Solution:** Create `backend\.env` file with:
```
GEMINI_API_KEY=your_actual_key_here
```

## Step-by-Step

1. Open terminal/PowerShell
2. Navigate to project root:
   ```bash
   cd F:\PROGRAMMING\Agritech
   ```
3. Run backend:
   ```bash
   python backend\app.py
   ```
4. You should see:
   ```
   🌱 Starting AgriTech GenAI Platform Backend...
   📍 Server running at http://127.0.0.1:5000
   ```

