# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-02-22

### Added
- Initial release
- JWT Authentication & Authorization
- User Management (Superadmin, Admin, Editor roles)
- CMS Features:
  - Berita (News) management
  - Galeri (Gallery) management
  - Guru (Teacher) management
  - Category management
- PPDB System:
  - Gelombang (Registration waves) management
  - Pendaftaran (Student registration)
  - Orang Tua (Parent information)
  - Dokumen (Document uploads)
- Security Features:
  - Rate limiting (SlowAPI)
  - CORS protection
  - Password hashing (bcrypt)
  - Role-based access control
- API Documentation (Scalar UI)
- Database Migration (Alembic)
- Request logging middleware
- SQLite database (upgradeable to PostgreSQL)
- Seed script for initial data
- Deployment configurations:
  - Gunicorn config
  - Nginx config
  - Systemd service
  - Backup script

### Security
- JWT token expiration (60 minutes)
- Password hashing with bcrypt
- Rate limiting on sensitive endpoints
- CORS restricted to allowed origins
- Anti mass assignment protection

### Documentation
- Complete README.md
- Deployment guide
- API documentation via Scalar
- Environment configuration examples

## [Unreleased]

### Planned Features
- Email notifications
- File upload handling
- Advanced filtering and search
- Export data to Excel/PDF
- Dashboard analytics
- Multi-language support
- SMS notifications for PPDB
- Payment integration
