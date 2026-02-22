🚀 SCHOOL API – COMPLETE ARCHITECTURE SPEC

Stack: FastAPI + SQLModel + SQLite (Upgradeable to PostgreSQL) + Alembic + JWT + Scalar UI

1️⃣ TUJUAN SISTEM

Membangun REST API production-ready untuk:

CMS (User, Berita, Galeri, Guru)

PPDB (Pendaftaran siswa)

Authentication & Authorization (JWT + RBAC)

Aman diakses dari domain eksternal

Siap deploy di VPS (Nginx + Gunicorn)

Dokumentasi API menggunakan Scalar UI

Bisa mulai dengan SQLite dan scalable ke PostgreSQL

2️⃣ DATABASE STRATEGY
🔹 Kenapa SQLite dulu?

Simple

Tidak perlu server database

Cocok traffic kecil–menengah

Cepat setup

Ideal untuk sekolah / company profile + CMS

Connection:

sqlite:///./app.db
🔹 Maksud "Upgradeable ke PostgreSQL"

Karena menggunakan SQLModel (ORM), model database tidak tergantung engine.

Jika nanti ingin upgrade:

postgresql+psycopg://user:password@localhost/dbname

Tidak perlu ubah schema model.
Cukup ganti DATABASE_URL + jalankan:

alembic upgrade head
🔹 Peran Alembic

Alembic digunakan untuk:

Versioning schema

Tracking perubahan tabel

Apply migration

Command standar:

alembic revision --autogenerate -m "init"
alembic upgrade head
3️⃣ DATABASE SCHEMA (SQLModel Design)

Semua primary key menggunakan UUID.

🔐 USER
Enum
UserRole:
- superadmin
- admin
- editor
Table
User
-----
id (UUID, PK)
username (unique, indexed)
email (unique, indexed)
hashed_password
role (Enum)
is_active (bool, default=True)
created_at
updated_at

Rules:

Username unique

Email unique

Password wajib hash (bcrypt)

📰 CATEGORY
Category
---------
id (UUID, PK)
name (unique)
type (Enum: berita, galeri)
created_at
📰 BERITA
Enum
BeritaStatus:
- draft
- published
Table
Berita
-------
id (UUID, PK)
title
slug (unique, indexed)
content (Text)
thumbnail_url
status (Enum)
category_id (FK -> Category.id)
author_id (FK -> User.id)
published_at (nullable)
created_at
updated_at
🖼 GALERI
Galeri
-------
id (UUID, PK)
title
image_url
category_id (FK)
uploaded_by (FK -> User.id)
created_at

File disimpan sebagai URL/path.
Tidak menyimpan base64 di database.

👨‍🏫 GURU
Guru
------
id (UUID, PK)
nama
nip (unique, indexed)
jabatan
foto_url
created_at
🎓 PPDB SYSTEM
📅 GELOMBANG
Gelombang
-----------
id (UUID, PK)
nama
tahun_ajaran (indexed)
tanggal_mulai (Date)
tanggal_selesai (Date)
status (Enum: aktif, tutup)
created_at
🧒 PENDAFTARAN
Pendaftaran
-------------
id (UUID, PK)
gelombang_id (FK)
nama_lengkap
nisn (indexed)
jenis_kelamin (Enum)
tempat_lahir
tanggal_lahir (Date)
alamat
asal_sekolah
status (Enum default=pending)
created_at
👨‍👩‍👧 ORANG TUA
OrangTua
-----------
id (UUID, PK)
pendaftaran_id (FK)
tipe (Enum: ayah, ibu, wali)
nama
pekerjaan
no_hp
📎 DOKUMEN
DokumenPPDB
--------------
id (UUID, PK)
pendaftaran_id (FK)
jenis
file_url
uploaded_at
4️⃣ API SECURITY REQUIREMENTS
✅ CORS

Gunakan CORSMiddleware

allow_origins hanya domain frontend

Jangan gunakan wildcard di production

✅ JWT Authentication

OAuth2 Password Flow

Access Token expiry: 30–60 menit

Password hashing: bcrypt

Secret key di .env

JWT payload minimal:

{
  "sub": user_id,
  "role": user_role,
  "exp": expiry
}
✅ Role-Based Access Control (RBAC)
Endpoint	Role
Create berita	admin, superadmin
Delete berita	superadmin
Approve PPDB	admin
View PPDB list	admin
Submit PPDB	public
✅ Anti Mass Assignment

Pisahkan schema:

UserCreate

UserRead

UserUpdate

PendaftaranCreate

PendaftaranRead

Jangan expose hashed_password.
Jangan izinkan user kirim field status saat daftar PPDB.

✅ Rate Limiting

Gunakan slowapi.

Contoh:

/login → 5 request / menit

/ppdb → 10 request / menit

✅ Validation

Gunakan Pydantic model untuk:

Request

Response

Filtering

5️⃣ ENVIRONMENT CONFIGURATION

Gunakan .env

DATABASE_URL=sqlite:///./app.db
SECRET_KEY=supersecretkey
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALLOWED_ORIGINS=https://frontend-domain.com

Gunakan pydantic-settings.

6️⃣ SCALAR DOCUMENTATION

Swagger default dinonaktifkan.

Gunakan Scalar UI:

Endpoint /openapi.json tetap aktif

/docs diganti dengan embed Scalar

Scalar membaca OpenAPI spec

Tujuan:

UI lebih modern

Developer frontend lebih nyaman

7️⃣ DEPLOYMENT REQUIREMENTS
Gunicorn

Jangan pakai uvicorn langsung di production.

gunicorn app.main:app -k uvicorn.workers.UvicornWorker -w 4
Nginx Reverse Proxy

Handle HTTPS

Proxy ke port 8000

Add security headers

Enable gzip

Limit request body size

SSL

Gunakan Let's Encrypt (Certbot).

Firewall

Buka hanya:

80

443

22

Tutup port 8000 dari publik.

8️⃣ LOGGING & MONITORING

Gunakan logging middleware

Log setiap request

Simpan error level WARNING ke atas

Rotasi log harian

9️⃣ BACKUP STRATEGY (SQLite)

Karena SQLite berbentuk file:

Backup harian via cron

Simpan di folder terpisah

Optional: upload ke cloud storage

🔟 MIGRATION STRATEGY KE POSTGRESQL

Jika traffic meningkat:

Install PostgreSQL

Buat database

Ganti DATABASE_URL

Jalankan:

alembic upgrade head

Schema otomatis dibuat.

Optional: migrate data lama.

✅ FINAL CHECKLIST PRODUCTION

 JWT aktif

 Password hashed

 Unique constraint aktif

 CORS restricted

 Response model aman

 Rate limit aktif

 Scalar UI aktif

 Gunicorn digunakan

 Nginx reverse proxy aktif

 SSL aktif

 Backup aktif

🎯 FINAL RESULT

Dengan arsitektur ini:

API aman

Schema normalized

Tidak rentan mass assignment

Portable (SQLite → PostgreSQL)

Siap deploy

Dokumentasi modern (Scalar)

Maintainable jangka panjang