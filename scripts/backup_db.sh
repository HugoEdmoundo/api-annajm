#!/bin/bash

# SQLite Database Backup Script
# Run this daily via cron: 0 2 * * * /path/to/backup_db.sh

# Configuration
DB_FILE="app.db"
BACKUP_DIR="backups"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/app_backup_$DATE.db"
RETENTION_DAYS=30

# Create backup directory if not exists
mkdir -p $BACKUP_DIR

# Backup database
echo "🔄 Starting database backup..."
cp $DB_FILE $BACKUP_FILE

if [ $? -eq 0 ]; then
    echo "✅ Backup successful: $BACKUP_FILE"
    
    # Compress backup
    gzip $BACKUP_FILE
    echo "📦 Compressed: $BACKUP_FILE.gz"
    
    # Delete old backups (older than RETENTION_DAYS)
    find $BACKUP_DIR -name "app_backup_*.db.gz" -mtime +$RETENTION_DAYS -delete
    echo "🗑️  Old backups cleaned (retention: $RETENTION_DAYS days)"
    
    # Optional: Upload to cloud storage
    # aws s3 cp $BACKUP_FILE.gz s3://your-bucket/backups/
    # rclone copy $BACKUP_FILE.gz remote:backups/
    
else
    echo "❌ Backup failed!"
    exit 1
fi

echo "✅ Backup process completed!"
