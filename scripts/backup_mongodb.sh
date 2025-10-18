#!/bin/bash

# MongoDB Backup Script for Vordr
# Usage: ./backup_mongodb.sh [backup_directory]

set -e  # Exit on error

# Configuration
BACKUP_DIR="${1:-./backups/mongodb}"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_PATH="${BACKUP_DIR}/${DATE}"
MONGO_CONTAINER="vordr-mongodb"
MONGO_USER="admin"
MONGO_PASSWORD="${MONGO_ROOT_PASSWORD:-vordr_admin_2024}"
DATABASE="vordr"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║           🔄 Vordr MongoDB Backup Script                       ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if MongoDB container is running
if ! docker ps | grep -q "${MONGO_CONTAINER}"; then
    echo -e "${RED}❌ MongoDB container '${MONGO_CONTAINER}' is not running!${NC}"
    exit 1
fi

echo -e "${GREEN}✅ MongoDB container is running${NC}"

# Create backup directory
mkdir -p "${BACKUP_PATH}"
echo -e "${GREEN}✅ Created backup directory: ${BACKUP_PATH}${NC}"

# Perform backup
echo ""
echo -e "${YELLOW}🔄 Starting MongoDB backup...${NC}"
echo "   Database: ${DATABASE}"
echo "   Backup to: ${BACKUP_PATH}"
echo ""

docker exec ${MONGO_CONTAINER} mongodump \
    --username="${MONGO_USER}" \
    --password="${MONGO_PASSWORD}" \
    --authenticationDatabase=admin \
    --db="${DATABASE}" \
    --out=/tmp/backup_${DATE} \
    --gzip

# Copy backup from container
docker cp ${MONGO_CONTAINER}:/tmp/backup_${DATE}/${DATABASE} "${BACKUP_PATH}/"

# Cleanup container backup
docker exec ${MONGO_CONTAINER} rm -rf /tmp/backup_${DATE}

# Get backup size
BACKUP_SIZE=$(du -sh "${BACKUP_PATH}" | cut -f1)

echo ""
echo -e "${GREEN}✅ Backup completed successfully!${NC}"
echo "   Location: ${BACKUP_PATH}"
echo "   Size: ${BACKUP_SIZE}"
echo ""

# Cleanup old backups (keep last 7 days)
echo -e "${YELLOW}🧹 Cleaning up old backups (keeping last 7 days)...${NC}"
find "${BACKUP_DIR}" -type d -mtime +7 -exec rm -rf {} + 2>/dev/null || true
echo -e "${GREEN}✅ Cleanup complete${NC}"

# Optional: Sync to cloud storage (uncomment if using AWS S3, GCS, etc.)
# echo ""
# echo -e "${YELLOW}☁️  Syncing to cloud storage...${NC}"
# aws s3 sync "${BACKUP_PATH}" "s3://vordr-backups/mongodb/${DATE}/" --quiet
# echo -e "${GREEN}✅ Cloud sync complete${NC}"

echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║               ✅ Backup Process Complete                       ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo "To restore this backup:"
echo "  ./restore_mongodb.sh ${BACKUP_PATH}"
echo ""
