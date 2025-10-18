#!/bin/bash

# Artifacts Backup Script for Vordr
# Backs up generated 3D models to local storage and optionally cloud

set -e  # Exit on error

# Configuration
ARTIFACTS_DIR="${1:-./artifacts}"
BACKUP_DIR="${2:-./backups/artifacts}"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_PATH="${BACKUP_DIR}/${DATE}"
CLOUD_SYNC="${CLOUD_SYNC:-false}"  # Set to true to enable cloud sync
CLOUD_BUCKET="${CLOUD_BUCKET:-}"   # e.g., s3://vordr-backups/artifacts

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║           🎨 Vordr Artifacts Backup Script                     ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if artifacts directory exists
if [ ! -d "${ARTIFACTS_DIR}" ]; then
    echo -e "${RED}❌ Artifacts directory not found: ${ARTIFACTS_DIR}${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Artifacts directory found${NC}"

# Count artifacts
STEP_COUNT=$(find "${ARTIFACTS_DIR}" -name "*.step" -type f | wc -l)
STL_COUNT=$(find "${ARTIFACTS_DIR}" -name "*.stl" -type f | wc -l)
URDF_DIRS=$(find "${ARTIFACTS_DIR}" -name "*.urdf" -type f | wc -l)
TOTAL_SIZE=$(du -sh "${ARTIFACTS_DIR}" | cut -f1)

echo ""
echo -e "${YELLOW}📊 Artifacts Summary:${NC}"
echo "   STEP files: ${STEP_COUNT}"
echo "   STL files: ${STL_COUNT}"
echo "   URDF files: ${URDF_DIRS}"
echo "   Total size: ${TOTAL_SIZE}"
echo ""

# Create backup directory
mkdir -p "${BACKUP_PATH}"
echo -e "${GREEN}✅ Created backup directory: ${BACKUP_PATH}${NC}"

# Create tar.gz archive
echo ""
echo -e "${YELLOW}🔄 Creating compressed archive...${NC}"
tar -czf "${BACKUP_PATH}/artifacts.tar.gz" -C "$(dirname ${ARTIFACTS_DIR})" "$(basename ${ARTIFACTS_DIR})"

ARCHIVE_SIZE=$(du -sh "${BACKUP_PATH}/artifacts.tar.gz" | cut -f1)
echo -e "${GREEN}✅ Archive created: ${ARCHIVE_SIZE}${NC}"

# Create manifest
echo ""
echo -e "${YELLOW}📝 Creating backup manifest...${NC}"
cat > "${BACKUP_PATH}/manifest.json" <<EOF
{
  "backup_date": "${DATE}",
  "artifacts_dir": "${ARTIFACTS_DIR}",
  "step_count": ${STEP_COUNT},
  "stl_count": ${STL_COUNT},
  "urdf_count": ${URDF_DIRS},
  "total_size": "${TOTAL_SIZE}",
  "archive_size": "${ARCHIVE_SIZE}",
  "compression": "gzip"
}
EOF
echo -e "${GREEN}✅ Manifest created${NC}"

# List backed up models
echo ""
echo -e "${YELLOW}📋 Backed up models:${NC}"
find "${ARTIFACTS_DIR}" -maxdepth 1 -type f \( -name "*.step" -o -name "*.stl" \) -exec basename {} \; | sort | head -10
if [ ${STEP_COUNT} -gt 10 ]; then
    echo "   ... and $((STEP_COUNT - 10)) more files"
fi

# Cloud sync (optional)
if [ "${CLOUD_SYNC}" = "true" ] && [ -n "${CLOUD_BUCKET}" ]; then
    echo ""
    echo -e "${YELLOW}☁️  Syncing to cloud storage...${NC}"
    echo "   Bucket: ${CLOUD_BUCKET}"
    
    # AWS S3
    if command -v aws &> /dev/null; then
        aws s3 sync "${BACKUP_PATH}" "${CLOUD_BUCKET}/${DATE}/" \
            --storage-class STANDARD_IA \
            --quiet
        echo -e "${GREEN}✅ Cloud sync complete (AWS S3)${NC}"
    
    # Google Cloud Storage
    elif command -v gsutil &> /dev/null; then
        gsutil -m rsync -r "${BACKUP_PATH}" "${CLOUD_BUCKET}/${DATE}/"
        echo -e "${GREEN}✅ Cloud sync complete (GCS)${NC}"
    
    # Backblaze B2
    elif command -v b2 &> /dev/null; then
        b2 sync --replaceNewer "${BACKUP_PATH}" "${CLOUD_BUCKET}/${DATE}/"
        echo -e "${GREEN}✅ Cloud sync complete (Backblaze B2)${NC}"
    
    else
        echo -e "${RED}❌ No cloud storage CLI found (aws/gsutil/b2)${NC}"
        echo -e "${YELLOW}⚠️  Skipping cloud sync${NC}"
    fi
fi

# Cleanup old backups (keep last 7 days)
echo ""
echo -e "${YELLOW}🧹 Cleaning up old backups (keeping last 7 days)...${NC}"
find "${BACKUP_DIR}" -type d -mtime +7 -exec rm -rf {} + 2>/dev/null || true
REMAINING=$(find "${BACKUP_DIR}" -type d -mindepth 1 | wc -l)
echo -e "${GREEN}✅ Cleanup complete (${REMAINING} backups remaining)${NC}"

# Summary
echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║               ✅ Artifacts Backup Complete                     ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo "Backup location: ${BACKUP_PATH}"
echo "Archive size: ${ARCHIVE_SIZE}"
echo "Files backed up: $((STEP_COUNT + STL_COUNT + URDF_DIRS))"
echo ""
echo "To restore this backup:"
echo "  ./restore_artifacts.sh ${BACKUP_PATH}/artifacts.tar.gz"
echo ""
