#!/bin/bash

# Artifacts Restore Script for Vordr
# Restores 3D model artifacts from backup

set -e  # Exit on error

# Check argument
if [ -z "$1" ]; then
    echo "Usage: ./restore_artifacts.sh <backup_archive>"
    echo "Example: ./restore_artifacts.sh ./backups/artifacts/20251018_120000/artifacts.tar.gz"
    exit 1
fi

# Configuration
BACKUP_ARCHIVE="$1"
RESTORE_DIR="${2:-./artifacts}"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║           🎨 Vordr Artifacts Restore Script                    ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Validate archive
if [ ! -f "${BACKUP_ARCHIVE}" ]; then
    echo -e "${RED}❌ Backup archive not found: ${BACKUP_ARCHIVE}${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Backup archive found${NC}"

# Show archive info
ARCHIVE_SIZE=$(du -sh "${BACKUP_ARCHIVE}" | cut -f1)
echo "   Archive: ${BACKUP_ARCHIVE}"
echo "   Size: ${ARCHIVE_SIZE}"
echo ""

# Check manifest
MANIFEST_FILE="$(dirname ${BACKUP_ARCHIVE})/manifest.json"
if [ -f "${MANIFEST_FILE}" ]; then
    echo -e "${YELLOW}📋 Backup Manifest:${NC}"
    cat "${MANIFEST_FILE}" | python3 -m json.tool 2>/dev/null || cat "${MANIFEST_FILE}"
    echo ""
fi

# Warning
echo -e "${RED}⚠️  WARNING: This will replace existing artifacts!${NC}"
echo -e "${RED}   All current files in '${RESTORE_DIR}' will be backed up first.${NC}"
echo ""
read -p "Are you sure you want to continue? (yes/no): " -r
echo ""

if [[ ! $REPLY =~ ^[Yy][Ee][Ss]$ ]]; then
    echo "Restore cancelled."
    exit 0
fi

# Backup current artifacts
if [ -d "${RESTORE_DIR}" ] && [ "$(ls -A ${RESTORE_DIR})" ]; then
    BACKUP_CURRENT="${RESTORE_DIR}.backup.$(date +%Y%m%d_%H%M%S)"
    echo -e "${YELLOW}🔄 Backing up current artifacts to ${BACKUP_CURRENT}...${NC}"
    cp -r "${RESTORE_DIR}" "${BACKUP_CURRENT}"
    echo -e "${GREEN}✅ Current artifacts backed up${NC}"
    echo ""
fi

# Extract archive
echo -e "${YELLOW}🔄 Extracting artifacts...${NC}"
mkdir -p "$(dirname ${RESTORE_DIR})"

# Extract to parent directory (tar includes 'artifacts' folder)
tar -xzf "${BACKUP_ARCHIVE}" -C "$(dirname ${RESTORE_DIR})"

echo -e "${GREEN}✅ Artifacts extracted${NC}"
echo ""

# Verify restore
if [ -d "${RESTORE_DIR}" ]; then
    STEP_COUNT=$(find "${RESTORE_DIR}" -name "*.step" -type f | wc -l)
    STL_COUNT=$(find "${RESTORE_DIR}" -name "*.stl" -type f | wc -l)
    URDF_COUNT=$(find "${RESTORE_DIR}" -name "*.urdf" -type f | wc -l)
    TOTAL_SIZE=$(du -sh "${RESTORE_DIR}" | cut -f1)
    
    echo -e "${YELLOW}📊 Restored Artifacts:${NC}"
    echo "   STEP files: ${STEP_COUNT}"
    echo "   STL files: ${STL_COUNT}"
    echo "   URDF files: ${URDF_COUNT}"
    echo "   Total size: ${TOTAL_SIZE}"
    echo ""
fi

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║               ✅ Artifacts Restore Complete                    ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
