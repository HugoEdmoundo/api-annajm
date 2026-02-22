# 🚀 School API - Production Ready

REST API untuk sistem CMS Sekolah dan PPDB (Penerimaan Peserta Didik Baru) yang dibangun dengan FastAPI, SQLModel, dan SQLite.

## 🎯 Features

- ✅ JWT Authentication & Authorization (RBAC)
- ✅ User Management (Superadmin, Admin, Editor)
- ✅ CMS (Berita, Galeri, Guru)
- ✅ PPDB System (Gelombang & Pendaftaran)
- ✅ Rate Limiting
- ✅ Request Logging
- ✅ CORS Protection
- ✅ Scalar API Documentation
- ✅ Database Migration (Alembic)
- ✅ SQLite (Upgradeable to PostgreSQL)

## 📋 Tech Stack

- **Framework**: FastAPI
- **ORM**: SQLModel
- **Database**: SQLite (Production-ready untuk PostgreSQL)
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Migration**: Alembic
- **Documentation**: Scalar UI
- **Rate Limiting**: SlowAPI
- **Package Manager**: uv

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Using uv (recommended)
bash install_dependencies.sh

# Or using pip
pip install -r requirements.txt
```

### 2. Setup Environment

```bash
cp .env.example .env
```

Edit `.env` file:
```env
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.com
```

### 3. Seed Database

```bash
python seed.py
```

Default credentials:
- **Superadmin**: `superadmin` / `superadmin123`
- **Admin**: `admin` / `admin123`
- **Editor**: `editor` / `editor123`

### 4. Run Development Server

```bash
uvicorn app.main:app --reload
```

API akan berjalan di: `http://localhost:8000`

### 5. Access Documentation

Buka browser: `http://localhost:8000/docs`

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register` - Register user baru
- `POST /api/auth/login` - Login dan dapatkan token

### Berita
- `GET /api/berita` - List semua berita (public)
- `GET /api/berita/{id}` - Detail berita
- `POST /api/berita` - Create berita (admin only)
- `PUT /api/berita/{id}` - Update berita (admin only)
- `DELETE /api/berita/{id}` - Delete berita (superadmin only)

### Galeri
- `GET /api/galeri` - List galeri (public)
- `GET /api/galeri/{id}` - Detail galeri
- `POST /api/galeri` - Upload galeri (admin only)
- `PUT /api/galeri/{id}` - Update galeri (admin only)
- `DELETE /api/galeri/{id}` - Delete galeri (superadmin only)

### Guru
- `GET /api/guru` - List guru (public)
- `GET /api/guru/{id}` - Detail guru
- `POST /api/guru` - Create guru (admin only)
- `PUT /api/guru/{id}` - Update guru (admin only)
- `DELETE /api/guru/{id}` - Delete guru (superadmin only)

### PPDB
- `GET /api/ppdb/gelombang/aktif` - Cek gelombang aktif (public)
- `GET /api/ppdb/gelombang` - List semua gelombang
- `POST /api/ppdb/gelombang` - Create gelombang (admin only)
- `POST /api/ppdb/daftar` - Submit pendaftaran (public, rate limited)
- `GET /api/ppdb/pendaftaran` - List pendaftaran (admin only)
- `GET /api/ppdb/pendaftaran/{id}` - Detail pendaftaran (admin only)
- `PATCH /api/ppdb/pendaftaran/{id}/status` - Update status (admin only)

## 🔐 Security Features

### Role-Based Access Control (RBAC)

| Role | Permissions |
|------|-------------|
| **Superadmin** | Full access (create, read, update, delete) |
| **Admin** | Create, read, update (no delete) |
| **Editor** | Read, limited update |
| **Public** | Read published content, submit PPDB |

### Rate Limiting

- `/api/auth/login`: 5 requests/minute
- `/api/auth/register`: 5 requests/minute
- `/api/ppdb/daftar`: 10 requests/minute

### CORS Protection

Configure allowed origins in `.env`:
```env
ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.com
```

## 🗄️ Database Migration

### Create Migration

```bash
alembic revision --autogenerate -m "description"
```

### Apply Migration

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1
```

## 🔄 Upgrade to PostgreSQL

1. Install PostgreSQL
2. Create database
3. Update `.env`:
```env
DATABASE_URL=postgresql+psycopg://user:password@localhost/dbname
```
4. Run migration:
```bash
alembic upgrade head
```

## 🚀 Production Deployment

### Using Gunicorn

```bash
gunicorn app.main:app -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:8000
```

### Nginx Configuration

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    client_max_body_size 10M;
}
```

### SSL with Let's Encrypt

```bash
sudo certbot --nginx -d yourdomain.com
```

## 📊 Logging

Logs disimpan di folder `logs/`:
- `logs/app.log` - Application logs

Log format:
```
2026-02-22 18:00:00 - app - INFO - Request: GET /api/berita
2026-02-22 18:00:01 - app - INFO - Response: GET /api/berita Status: 200 Duration: 0.05s
```

## 🔧 Development

### Project Structure

```
api-annajm/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── config.py            # Settings
│   ├── database.py          # Database connection
│   ├── models.py            # SQLModel models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication
│   ├── middleware.py        # Logging middleware
│   ├── rate_limit.py        # Rate limiter
│   └── routes/
│       ├── auth.py          # Auth endpoints
│       ├── berita.py        # Berita endpoints
│       ├── galeri.py        # Galeri endpoints
│       ├── guru.py          # Guru endpoints
│       └── ppdb.py          # PPDB endpoints
├── alembic/                 # Database migrations
├── logs/                    # Application logs
├── seed.py                  # Database seeder
├── .env.example             # Environment template
├── requirements.txt         # Python dependencies
└── README.md
```

## 📝 License

MIT License

## 👥 Contributors

- Your Team

## 📞 Support

For support, email support@yourschool.com
