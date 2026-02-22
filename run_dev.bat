@echo off
REM Development server runner for Windows

echo 🚀 Starting School API Development Server...
echo.

REM Check if .env exists
if not exist .env (
    echo ⚠️  .env file not found. Copying from .env.example...
    copy .env.example .env
    echo ✅ Please edit .env file with your configuration
    pause
    exit /b 1
)

REM Check if database exists
if not exist app.db (
    echo 📦 Database not found. Running seed script...
    python seed.py
)

echo.
echo 🌐 Server will start at: http://localhost:8000
echo 📚 API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
