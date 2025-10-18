# Disaster Recovery Runbook

**Project**: Vordr  
**Version**: 1.0  
**Last Updated**: 2025-10-18  
**Owner**: DevOps Team

---

## 📋 Overview

This runbook provides step-by-step procedures for disaster recovery scenarios in the Vordr infrastructure.

**RTO (Recovery Time Objective)**: 1 hour  
**RPO (Recovery Point Objective)**: 1 hour

---

## 🚨 Incident Classification

### Severity Levels

| Level | Description | Response Time | Examples |
|-------|-------------|---------------|----------|
| **P1 - Critical** | Complete service outage | Immediate | Database crashed, all services down |
| **P2 - High** | Major functionality broken | < 30 minutes | MongoDB unavailable, backend crashed |
| **P3 - Medium** | Degraded performance | < 2 hours | Slow queries, partial outage |
| **P4 - Low** | Minor issues | < 24 hours | Non-critical bugs |

---

## 📞 Emergency Contacts

| Role | Contact | Backup |
|------|---------|--------|
| On-Call DevOps | [Primary] | [Secondary] |
| System Admin | [Primary] | [Secondary] |
| Database Admin | [Primary] | [Secondary] |

---

## 🔄 Recovery Procedures

### Scenario 1: MongoDB Database Failure

**Symptoms**:
- MongoDB container not responding
- Connection errors from backend
- Data corruption

**Recovery Steps**:

1. **Assess Damage**
```bash
# Check MongoDB container status
docker compose ps mongodb

# Check logs
docker compose logs mongodb --tail=100

# Check disk space
df -h
```

2. **Stop Affected Services**
```bash
cd .infrastructure
docker compose stop mongodb
docker compose stop app  # Stop backend
```

3. **Identify Latest Backup**
```bash
ls -lh backups/mongodb/ | tail -5
```

4. **Restore from Backup**
```bash
# Use the restore script
./scripts/restore_mongodb.sh ./backups/mongodb/YYYYMMDD_HHMMSS

# Verify restoration
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr --eval "db.models.countDocuments()"
```

5. **Restart Services**
```bash
docker compose up -d mongodb
# Wait for healthy status
docker compose ps mongodb

# Restart backend
docker compose up -d app
```

6. **Verify Recovery**
```bash
# Test database connection
curl http://localhost:8000/health

# Check model count
curl http://localhost:8000/api/models
```

7. **Post-Recovery**
- Document incident
- Update stakeholders
- Schedule post-mortem

**Expected Recovery Time**: 30-45 minutes

---

### Scenario 2: Complete Infrastructure Loss

**Symptoms**:
- Server/VM completely down
- All data lost
- Need to rebuild from scratch

**Recovery Steps**:

1. **Provision New Environment**
```bash
# On new server/VM
git clone https://github.com/Charlie-Lucas/Vordr.git
cd Vordr
```

2. **Restore Configurations**
```bash
# Get latest config backup from cloud or git
git checkout migration/architecture-restructure

# Create .env from template
cp .env.example .env
# Edit with production values
nano .env
```

3. **Restore MongoDB Data**
```bash
# Download latest backup from cloud
aws s3 sync s3://vordr-backups/mongodb/latest ./backups/mongodb/

# Start MongoDB
cd .infrastructure
docker compose up -d mongodb

# Wait for ready
sleep 30

# Restore data
cd ..
./scripts/restore_mongodb.sh ./backups/mongodb/LATEST_DATE
```

4. **Restore Artifacts**
```bash
# Download artifacts backup
aws s3 sync s3://vordr-backups/artifacts/latest ./backups/artifacts/

# Restore artifacts
./scripts/restore_artifacts.sh ./backups/artifacts/LATEST_DATE/artifacts.tar.gz
```

5. **Start All Services**
```bash
cd .infrastructure
docker compose up -d
```

6. **Verify System**
```bash
# Check all services
docker compose ps

# Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/models

# Check MongoDB
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr --eval "db.stats()"
```

**Expected Recovery Time**: 45-60 minutes

---

### Scenario 3: Data Corruption

**Symptoms**:
- Invalid/corrupted data in database
- Model generation failures
- Export failures

**Recovery Steps**:

1. **Identify Corruption Scope**
```bash
# Check recent models
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr --eval "
  db.models.find().sort({created_at: -1}).limit(10).forEach(printjson)
"

# Check exports
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr --eval "
  db.exports.find({success: false}).count()
"
```

2. **Backup Current State**
```bash
./scripts/backup_mongodb.sh ./backups/pre-recovery
```

3. **Restore from Clean Backup**
```bash
# Find backup before corruption
ls -lh backups/mongodb/

# Restore specific backup
./scripts/restore_mongodb.sh ./backups/mongodb/CLEAN_BACKUP_DATE
```

4. **Verify Data Integrity**
```bash
# Run validation
cd backend-3d
docker compose exec app python scripts/validate_models.py
```

**Expected Recovery Time**: 20-30 minutes

---

### Scenario 4: Accidental Data Deletion

**Symptoms**:
- Models/data accidentally deleted
- User reported missing data

**Recovery Steps**:

1. **Stop Further Changes**
```bash
# Put system in maintenance mode if needed
docker compose stop app
```

2. **Identify Deleted Data**
```bash
# Check MongoDB logs for recent deletes
docker compose logs mongodb | grep -i delete
```

3. **Restore from Backup**
```bash
# Use Point-in-Time backup
./scripts/restore_mongodb.sh ./backups/mongodb/BEFORE_DELETE_DATE
```

4. **Selective Restore** (if only specific data)
```bash
# Export specific collection from backup
docker compose exec mongodb mongorestore \
  --uri="mongodb://admin:PASSWORD@localhost:27017/vordr" \
  --nsInclude="vordr.models" \
  /backups/mongodb/DATE/vordr/models.bson.gz
```

5. **Verify Restoration**
```bash
# Check restored data
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr --eval "
  db.models.find({name: 'DELETED_MODEL_NAME'})
"
```

**Expected Recovery Time**: 15-30 minutes

---

## 🔍 Health Checks

### Pre-Recovery Checklist

- [ ] Incident documented in log
- [ ] Team notified
- [ ] Backup identified
- [ ] Current state backed up
- [ ] Recovery plan approved

### Post-Recovery Checklist

- [ ] All services running
- [ ] Health endpoints responding
- [ ] Database accessible
- [ ] Data integrity verified
- [ ] Stakeholders notified
- [ ] Incident documented
- [ ] Post-mortem scheduled

---

## 📊 Monitoring & Alerts

### Key Metrics to Monitor

1. **MongoDB Health**
   - Connection count
   - Query latency
   - Disk usage

2. **Backup Success**
   - Last backup time
   - Backup size
   - Backup failures

3. **Service Health**
   - Container uptime
   - Response times
   - Error rates

### Alert Triggers

- MongoDB down > 2 minutes
- Backup failed
- Disk > 85% full
- High error rate (> 5%)

---

## 🧪 Testing Schedule

### Monthly DR Drills

**First Monday of each month**:
1. Test MongoDB restore (10 minutes)
2. Test artifacts restore (5 minutes)
3. Verify data integrity
4. Document results

### Quarterly Full Recovery

**First Monday of each quarter**:
1. Complete infrastructure rebuild
2. Full data restoration
3. End-to-end testing
4. Update runbook based on learnings

---

## 📚 Backup Strategy

### Retention Policy

| Backup Type | Frequency | Retention |
|-------------|-----------|-----------|
| MongoDB | Hourly | 24 hours |
| MongoDB | Daily | 7 days |
| MongoDB | Weekly | 4 weeks |
| MongoDB | Monthly | 12 months |
| Artifacts | Daily | 7 days |
| Artifacts | Weekly | 4 weeks |
| Config | On change | Indefinite (Git) |

### Backup Locations

1. **Local**: `./backups/` (hot backup, 7 days)
2. **Cloud**: S3/GCS (cold backup, long-term)
3. **Git**: Configuration files (version controlled)

---

## 🔐 Security Considerations

### Access Control

- Backups encrypted at rest (AES-256)
- Restore access requires admin credentials
- Audit log for all restore operations

### Credentials

- MongoDB credentials in `.env` (not committed)
- Cloud storage credentials in GitHub Secrets
- Rotate credentials quarterly

---

## 📝 Incident Log

| Date | Severity | Incident | Resolution | Duration |
|------|----------|----------|------------|----------|
| YYYY-MM-DD | P1 | MongoDB crash | Restored from backup | 35 min |
| YYYY-MM-DD | P2 | Data corruption | Point-in-time restore | 25 min |

---

## 🔄 Post-Mortem Template

```markdown
# Incident Post-Mortem: [Title]

**Date**: YYYY-MM-DD  
**Duration**: XX minutes  
**Severity**: PX

## What Happened
[Brief description]

## Timeline
- XX:XX - Incident detected
- XX:XX - Recovery initiated
- XX:XX - Services restored

## Root Cause
[What caused the issue]

## Resolution
[How it was fixed]

## Lessons Learned
[What we learned]

## Action Items
- [ ] Item 1
- [ ] Item 2

## Prevention
[How to prevent in future]
```

---

## 📞 Escalation Path

1. **Level 1**: On-call DevOps (0-15 min)
2. **Level 2**: Team Lead (15-30 min)
3. **Level 3**: CTO/Engineering Manager (30+ min)

---

**Last Drill**: YYYY-MM-DD  
**Next Scheduled Drill**: YYYY-MM-DD  
**Runbook Review**: Quarterly
