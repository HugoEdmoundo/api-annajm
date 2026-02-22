# 🚀 Deployment Guide

Panduan lengkap untuk deploy School API ke production server (VPS).

## 📋 Prerequisites

- VPS dengan Ubuntu 20.04+ atau Debian 11+
- Domain yang sudah pointing ke IP VPS
- Root atau sudo access
- Minimal 1GB RAM, 1 CPU Core, 10GB Storage

## 🔧 Server Setup

### 1. Update System

```bash
sudo apt update && sudo apt upgrade -y
```

### 2. Install Dependencies

```bash
# Python 3.11+
sudo apt install python3.11 python3.11-venv python3-pip -y

# Nginx
sudo apt install nginx -y

# Certbot (SSL)
sudo apt install certbot python3-certbot-nginx -y

# Git
sudo apt install git -y
```

### 3. Create Application User

```bash
sudo useradd -m -s /bin/bash appuser
sudo usermod -aG sudo appuser
```

## 📦 Application Deployment

### 1. Clone Repository

```bash
cd /var/www
sudo git clone https://github.com/yourrepo/api-annajm.git
sudo chown -R appuser:appuser api-annajm
cd api-annajm
```

### 2. Setup Python Environment

```bash
# Create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
nano .env
```

Update `.env`:
```env
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=generate-strong-random-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

Generate secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 4. Initialize Database

```bash
# Run migrations
alembic upgrade head

# Seed initial data
python seed.py
```

### 5. Test Application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Visit: `http://your-ip:8000/docs`

## 🔐 Setup Systemd Service

### 1. Create Service File

```bash
sudo nano /etc/systemd/system/school-api.service
```

Copy content from `deploy/systemd_service.txt`

### 2. Start Service

```bash
sudo systemctl daemon-reload
sudo systemctl start school-api
sudo systemctl enable school-api
sudo systemctl status school-api
```

### 3. Check Logs

```bash
sudo journalctl -u school-api -f
```

## 🌐 Setup Nginx

### 1. Create Nginx Config

```bash
sudo nano /etc/nginx/sites-available/school-api
```

Copy content from `deploy/nginx_config.txt` and update `yourdomain.com`

### 2. Enable Site

```bash
sudo ln -s /etc/nginx/sites-available/school-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## 🔒 Setup SSL (Let's Encrypt)

```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

Follow prompts and select option 2 (redirect HTTP to HTTPS).

Test auto-renewal:
```bash
sudo certbot renew --dry-run
```

## 🔥 Setup Firewall

```bash
# Enable UFW
sudo ufw enable

# Allow SSH
sudo ufw allow 22/tcp

# Allow HTTP/HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Check status
sudo ufw status
```

## 📊 Setup Backup

### 1. Create Backup Script

```bash
chmod +x scripts/backup_db.sh
```

### 2. Setup Cron Job

```bash
crontab -e
```

Add line:
```
0 2 * * * /var/www/api-annajm/scripts/backup_db.sh >> /var/www/api-annajm/logs/backup.log 2>&1
```

This runs backup daily at 2 AM.

## 🔄 Update Application

```bash
cd /var/www/api-annajm
git pull origin main
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
sudo systemctl restart school-api
```

## 📈 Monitoring

### Check Application Status

```bash
sudo systemctl status school-api
```

### View Logs

```bash
# Application logs
tail -f logs/app.log

# Gunicorn logs
tail -f logs/gunicorn_error.log

# Nginx logs
sudo tail -f /var/log/nginx/school-api-access.log
sudo tail -f /var/log/nginx/school-api-error.log

# System logs
sudo journalctl -u school-api -f
```

### Monitor Resources

```bash
# CPU and Memory
htop

# Disk usage
df -h

# Check open ports
sudo netstat -tulpn | grep LISTEN
```

## 🐛 Troubleshooting

### Application won't start

```bash
# Check logs
sudo journalctl -u school-api -n 50

# Check permissions
ls -la /var/www/api-annajm

# Test manually
cd /var/www/api-annajm
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Database errors

```bash
# Check database file
ls -la app.db

# Reset database (CAUTION: deletes all data)
rm app.db
alembic upgrade head
python seed.py
```

### Nginx errors

```bash
# Test config
sudo nginx -t

# Check logs
sudo tail -f /var/log/nginx/error.log

# Restart nginx
sudo systemctl restart nginx
```

### SSL certificate issues

```bash
# Renew certificate
sudo certbot renew

# Check certificate
sudo certbot certificates
```

## 🔐 Security Checklist

- [ ] Strong SECRET_KEY generated
- [ ] Firewall configured (only ports 22, 80, 443)
- [ ] SSL certificate installed
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Database backups automated
- [ ] Application running as non-root user
- [ ] Logs rotation configured
- [ ] Security headers enabled in Nginx
- [ ] Default admin passwords changed

## 📞 Support

For issues, contact: support@yourschool.com
