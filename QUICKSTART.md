# ⚡ Quick Start Guide

Panduan cepat untuk menjalankan School API dalam 5 menit.

## 🎯 Prerequisites

- Python 3.11+ installed
- `uv` package manager (recommended) atau `pip`

## 🚀 Installation

### Option 1: Using UV (Recommended)

```bash
# 1. Install uv (if not installed)
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Install dependencies
bash install_dependencies.sh

# Or manually:
uv add fastapi uvicorn sqlmodel alembic python-jose passlib python-multipart python-dotenv pydantic-settings slowapi scalar-fastapi gunicorn
```

### Option 2: Using Pip

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env (optional for development)
# Default values work out of the box
```

## 🗄️ Database Setup

```bash
# Seed database with initial data
python seed.py
```

This creates:
- Default users (superadmin, admin, editor)
- Sample categories
- Sample berita (news)
- Sample galeri (gallery)
- Sample guru (teachers)
- Active PPDB gelombang

## 🏃 Run Development Server

### Windows
```bash
run_dev.bat
```

### Linux/Mac
```bash
chmod +x run_dev.sh
./run_dev.sh
```

### Manual
```bash
uvicorn app.main:app --reload
```

## 🌐 Access Application

- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000

## 🔐 Default Credentials

| Role | Username | Password |
|------|----------|----------|
| Superadmin | `superadmin` | `superadmin123` |
| Admin | `admin` | `admin123` |
| Editor | `editor` | `editor123` |

⚠️ **IMPORTANT**: Change these passwords in production!

## 🧪 Test API

### 1. Login

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Response:
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 2. Get Berita (Public)

```bash
curl "http://localhost:8000/api/berita"
```

### 3. Create Berita (Protected)

```bash
curl -X POST "http://localhost:8000/api/berita" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Berita",
    "slug": "test-berita",
    "content": "Ini adalah test berita",
    "category_id": "CATEGORY_ID",
    "status": "published"
  }'
```

### 4. Submit PPDB (Public)

```bash
curl -X POST "http://localhost:8000/api/ppdb/daftar" \
  -H "Content-Type: application/json" \
  -d '{
    "gelombang_id": "GELOMBANG_ID",
    "nama_lengkap": "John Doe",
    "nisn": "1234567890",
    "jenis_kelamin": "laki-laki",
    "tempat_lahir": "Jakarta",
    "tanggal_lahir": "2010-01-01",
    "alamat": "Jl. Test No. 123",
    "asal_sekolah": "SD Test"
  }'
```

## 📚 Next Steps

1. **Explore API**: Visit http://localhost:8000/docs
2. **Read Documentation**: Check README.md
3. **Customize**: Edit models in `app/models.py`
4. **Add Routes**: Create new routes in `app/routes/`
5. **Deploy**: Follow DEPLOYMENT.md guide

## 🐛 Troubleshooting

### Port already in use
```bash
# Change port
uvicorn app.main:app --reload --port 8001
```

### Database locked
```bash
# Delete and recreate
rm app.db
python seed.py
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Permission denied (Linux/Mac)
```bash
chmod +x run_dev.sh
chmod +x scripts/backup_db.sh
chmod +x install_dependencies.sh
```

## 💡 Tips

- Use Scalar UI at `/docs` for interactive API testing
- Check `logs/app.log` for application logs
- Use Alembic for database migrations
- Enable rate limiting in production
- Change SECRET_KEY in production

## 📞 Need Help?

- Check README.md for detailed documentation
- Check DEPLOYMENT.md for production setup
- Open an issue on GitHub
- Contact: support@yourschool.com

Happy coding! 🎉
