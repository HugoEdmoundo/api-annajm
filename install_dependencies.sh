#!/bin/bash
# Script untuk install semua dependencies menggunakan uv

echo "📦 Installing dependencies with uv..."

uv add fastapi
uv add "uvicorn[standard]"
uv add sqlmodel
uv add alembic
uv add "python-jose[cryptography]"
uv add "passlib[bcrypt]"
uv add python-multipart
uv add python-dotenv
uv add pydantic-settings
uv add slowapi
uv add scalar-fastapi
uv add gunicorn

echo ""
echo "✅ All dependencies installed successfully!"
echo ""
echo "📝 Next steps:"
echo "1. Copy .env.example to .env and configure your settings"
echo "2. Run: python seed.py (to seed initial data)"
echo "3. Run: uvicorn app.main:app --reload (for development)"
echo "4. Visit: http://localhost:8000/docs (Scalar API Documentation)"
