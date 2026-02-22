#!/bin/bash
# Development server runner

echo "🚀 Starting School API Development Server..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Copying from .env.example..."
    cp .env.example .env
    echo "✅ Please edit .env file with your configuration"
    exit 1
fi

# Check if database exists
if [ ! -f app.db ]; then
    echo "📦 Database not found. Running seed script..."
    python seed.py
fi

echo ""
echo "🌐 Server will start at: http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
