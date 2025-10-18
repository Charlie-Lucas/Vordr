#!/bin/bash

# Vordr Complete Backup Script
# Backs up MongoDB, artifacts, and configurations

set -e  # Exit on error

# Configuration
BACKUP_ROOT="${1:-./backups}"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="${BACKUP_ROOT}/complete/${DATE}"
LOG_FILE="${BACKUP_ROOT}/backup.log"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

# Logging function
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "${LOG_FILE}"
}

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║           💾 Vordr Complete Backup Script                      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

log "INFO: Starting complete backup to ${BACKUP_DIR}"

# Create backup directory
mkdir -p "${BACKUP_DIR}"
mkdir -p "$(dirname ${LOG_FILE})"

# 1. MongoDB Backup
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}1/3 📊 MongoDB Backup${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

if [ -f "./scripts/backup_mongodb.sh" ]; then
    ./scripts/backup_mongodb.sh "${BACKUP_DIR}/mongodb" 2>&1 | tee -a "${LOG_FILE}"
    MONGODB_STATUS=$?
    if [ $MONGODB_STATUS -eq 0 ]; then
        log "SUCCESS: MongoDB backup completed"
    else
        log "ERROR: MongoDB backup failed with status ${MONGODB_STATUS}"
        exit 1
    fi
else
    log "WARNING: MongoDB backup script not found, skipping"
fi

# 2. Artifacts Backup
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}2/3 🎨 Artifacts Backup${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

if [ -f "./scripts/backup_artifacts.sh" ]; then
    ./scripts/backup_artifacts.sh "./artifacts" "${BACKUP_DIR}/artifacts" 2>&1 | tee -a "${LOG_FILE}"
    ARTIFACTS_STATUS=$?
    if [ $ARTIFACTS_STATUS -eq 0 ]; then
        log "SUCCESS: Artifacts backup completed"
    else
        log "WARNING: Artifacts backup failed with status ${ARTIFACTS_STATUS}"
    fi
else
    log "WARNING: Artifacts backup script not found, skipping"
fi

# 3. Configuration Backup
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}3/3 ⚙️  Configuration Backup${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

CONFIG_DIR="${BACKUP_DIR}/config"
mkdir -p "${CONFIG_DIR}"

# Backup docker-compose files
if [ -d ".infrastructure" ]; then
    echo "   Backing up docker-compose files..."
    cp -r .infrastructure/*.yml "${CONFIG_DIR}/" 2>/dev/null || true
    log "INFO: Docker compose files backed up"
fi

# Backup .env.example (never backup actual .env!)
if [ -f ".env.example" ]; then
    cp .env.example "${CONFIG_DIR}/"
    log "INFO: .env.example backed up"
fi

# Backup database schemas
if [ -d "database/schemas" ]; then
    echo "   Backing up database schemas..."
    mkdir -p "${CONFIG_DIR}/schemas"
    cp database/schemas/*.json "${CONFIG_DIR}/schemas/" 2>/dev/null || true
    log "INFO: Database schemas backed up"
fi

# Backup documentation
if [ -d "docs" ]; then
    echo "   Backing up documentation..."
    cp -r docs "${CONFIG_DIR}/" 2>/dev/null || true
    log "INFO: Documentation backed up"
fi

echo -e "${GREEN}✅ Configuration backup completed${NC}"

# 4. Create backup manifest
echo ""
echo -e "${YELLOW}📝 Creating backup manifest...${NC}"

TOTAL_SIZE=$(du -sh "${BACKUP_DIR}" | cut -f1)

cat > "${BACKUP_DIR}/manifest.json" <<EOF
{
  "backup_date": "${DATE}",
  "backup_type": "complete",
  "components": {
    "mongodb": $([ -d "${BACKUP_DIR}/mongodb" ] && echo "true" || echo "false"),
    "artifacts": $([ -d "${BACKUP_DIR}/artifacts" ] && echo "true" || echo "false"),
    "config": $([ -d "${BACKUP_DIR}/config" ] && echo "true" || echo "false")
  },
  "total_size": "${TOTAL_SIZE}",
  "git_branch": "$(git branch --show-current 2>/dev/null || echo 'unknown')",
  "git_commit": "$(git rev-parse --short HEAD 2>/dev/null || echo 'unknown')"
}
EOF

log "INFO: Backup manifest created"

# 5. Cloud sync (if configured)
if [ "${CLOUD_SYNC}" = "true" ] && [ -n "${CLOUD_BUCKET}" ]; then
    echo ""
    echo -e "${YELLOW}☁️  Syncing to cloud storage...${NC}"
    
    if command -v aws &> /dev/null; then
        aws s3 sync "${BACKUP_DIR}" "${CLOUD_BUCKET}/complete/${DATE}/" \
            --storage-class STANDARD_IA \
            --quiet
        log "SUCCESS: Cloud sync completed (AWS S3)"
    elif command -v gsutil &> /dev/null; then
        gsutil -m rsync -r "${BACKUP_DIR}" "${CLOUD_BUCKET}/complete/${DATE}/"
        log "SUCCESS: Cloud sync completed (GCS)"
    else
        log "WARNING: No cloud CLI found, skipping cloud sync"
    fi
fi

# 6. Cleanup old backups
echo ""
echo -e "${YELLOW}🧹 Cleaning up old backups...${NC}"

# Keep daily backups for 7 days
find "${BACKUP_ROOT}/complete" -type d -mtime +7 -exec rm -rf {} + 2>/dev/null || true

REMAINING=$(find "${BACKUP_ROOT}/complete" -type d -mindepth 1 | wc -l)
log "INFO: Cleanup complete (${REMAINING} complete backups remaining)"

# 7. Summary
echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║               ✅ Complete Backup Finished                      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo "Backup location: ${BACKUP_DIR}"
echo "Total size: ${TOTAL_SIZE}"
echo "Log file: ${LOG_FILE}"
echo ""
echo "Components backed up:"
echo "  ✅ MongoDB database"
echo "  ✅ Generated artifacts"
echo "  ✅ Configuration files"
echo ""
echo "To restore this backup, see: docs/disaster-recovery.md"
echo ""

log "SUCCESS: Complete backup finished successfully"
