#!/bin/bash

# MongoDB Restore Script for Vordr
# Usage: ./restore_mongodb.sh <backup_path>

set -e  # Exit on error

# Check argument
if [ -z "$1" ]; then
    echo "Usage: ./restore_mongodb.sh <backup_path>"
    echo "Example: ./restore_mongodb.sh ./backups/mongodb/20251018_120000"
    exit 1
fi

# Configuration
BACKUP_PATH="$1"
MONGO_CONTAINER="vordr-mongodb"
MONGO_USER="admin"
MONGO_PASSWORD="${MONGO_ROOT_PASSWORD:-vordr_admin_2024}"
DATABASE="vordr"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║           🔄 Vordr MongoDB Restore Script                      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Validate backup path
if [ ! -d "${BACKUP_PATH}" ]; then
    echo -e "${RED}❌ Backup path does not exist: ${BACKUP_PATH}${NC}"
    exit 1
fi

# Check if MongoDB container is running
if ! docker ps | grep -q "${MONGO_CONTAINER}"; then
    echo -e "${RED}❌ MongoDB container '${MONGO_CONTAINER}' is not running!${NC}"
    exit 1
fi

echo -e "${GREEN}✅ MongoDB container is running${NC}"
echo -e "${GREEN}✅ Backup path verified: ${BACKUP_PATH}${NC}"

# Warning about data loss
echo ""
echo -e "${RED}⚠️  WARNING: This will replace the current database!${NC}"
echo -e "${RED}   All current data in '${DATABASE}' will be lost.${NC}"
echo ""
read -p "Are you sure you want to continue? (yes/no): " -r
echo ""

if [[ ! $REPLY =~ ^[Yy][Ee][Ss]$ ]]; then
    echo "Restore cancelled."
    exit 0
fi

# Copy backup to container
echo -e "${YELLOW}🔄 Copying backup to container...${NC}"
docker cp "${BACKUP_PATH}" ${MONGO_CONTAINER}:/tmp/restore/

# Perform restore
echo -e "${YELLOW}🔄 Restoring MongoDB database...${NC}"
echo "   Database: ${DATABASE}"
echo "   From: ${BACKUP_PATH}"
echo ""

docker compose exec -T mongodb mongorestore \
    --username="${MONGO_USER}" \
    --password="${MONGO_PASSWORD}" \
    --authenticationDatabase=admin \
    --db="${DATABASE}" \
    --drop \
    --gzip \
    /tmp/restore/$(basename "${BACKUP_PATH}")

# Cleanup
docker compose exec -T mongodb rm -rf /tmp/restore

echo ""
echo -e "${GREEN}✅ Restore completed successfully!${NC}"
echo ""

# Verify restore
echo -e "${YELLOW}🔍 Verifying restore...${NC}"
COLLECTIONS=$(docker compose exec -T mongodb mongosh \
    --username="${MONGO_USER}" \
    --password="${MONGO_PASSWORD}" \
    --authenticationDatabase=admin \
    --quiet \
    "${DATABASE}" \
    --eval "db.getCollectionNames().join(', ')")

echo "   Collections: ${COLLECTIONS}"

MODEL_COUNT=$(docker compose exec -T mongodb mongosh \
    --username="${MONGO_USER}" \
    --password="${MONGO_PASSWORD}" \
    --authenticationDatabase=admin \
    --quiet \
    "${DATABASE}" \
    --eval "db.models.countDocuments()")

echo "   Models count: ${MODEL_COUNT}"
echo ""

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║               ✅ Restore Process Complete                      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
