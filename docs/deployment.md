# Deployment Guide

**Vordr Production Deployment Guide**

---

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Docker Deployment](#docker-deployment)
- [Monitoring](#monitoring)
- [Backup & Recovery](#backup--recovery)
- [Security](#security)
- [Troubleshooting](#troubleshooting)

---

## Overview

Vordr uses Docker Compose for deployment with separate configurations for:
- **Development**: `docker-compose.yml` (local dev with hot reload)
- **Production**: `docker-compose.prod.yml` (optimized, secure) *Coming soon*
- **Staging**: `docker-compose.staging.yml` (pre-production) *Coming soon*

---

## Prerequisites

### Server Requirements

**Minimum**:
- 2 CPU cores
- 4 GB RAM
- 20 GB disk space
- Ubuntu 20.04+ or similar Linux distro

**Recommended**:
- 4 CPU cores
- 8 GB RAM
- 50 GB SSD
- Ubuntu 22.04 LTS

### Software Requirements

- Docker 24.0+
- Docker Compose 2.20+
- Git
- (Optional) Nginx for reverse proxy
- (Optional) Let's Encrypt for SSL

---

## Environment Setup

### 1. Server Preparation

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt install docker-compose-plugin

# Add user to docker group
sudo usermod -aG docker $USER
newgrp docker

# Verify installation
docker --version
docker compose version
```

### 2. Clone Repository

```bash
# Create app directory
sudo mkdir -p /opt/vordr
sudo chown $USER:$USER /opt/vordr

# Clone
cd /opt/vordr
git clone https://github.com/Charlie-Lucas/Vordr.git .
```

### 3. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit production values
nano .env
```

**Production `.env`**:

```env
# MongoDB
MONGO_ROOT_PASSWORD=<strong_random_password>
MONGO_APP_PASSWORD=<strong_random_password>

# Backup
CLOUD_SYNC=true
CLOUD_BUCKET=s3://vordr-production-backups

# Optional: AWS credentials for backup
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=us-east-1
```

**Generate strong passwords**:
```bash
# Generate passwords
openssl rand -base64 32

# Or
pwgen -s 32 1
```

---

## Docker Deployment

### Current Development Deployment

```bash
# Navigate to infrastructure
cd /opt/vordr/.infrastructure

# Start services
docker compose up -d

# Check status
docker compose ps

# View logs
docker compose logs -f
```

### Service Health Checks

```bash
# MongoDB
docker compose ps mongodb  # Should show "healthy"

# Mongo Express (dev UI)
curl -f http://localhost:8081 || echo "Mongo Express not responding"

# Check MongoDB connection
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.stats()"
```

### Resource Configuration

Edit `docker-compose.yml` for resource limits:

```yaml
services:
  mongodb:
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 2G
        reservations:
          cpus: '1.0'
          memory: 1G
```

---

## Production Configuration

*Coming soon - docker-compose.prod.yml will include*:

- Nginx reverse proxy with SSL
- Production-optimized MongoDB replica set
- Resource limits and health checks
- Automated restart policies
- Log aggregation
- Monitoring integration (Prometheus)

---

## Monitoring

### Basic Monitoring

```bash
# Container stats
docker stats

# Disk usage
docker system df
df -h /opt/vordr

# Service logs
docker compose logs -f mongodb
```

### Health Checks

```bash
# MongoDB health
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} --eval "db.serverStatus().ok"

# Check backups
ls -lh /opt/vordr/backups/ | tail -5
```

### Automated Monitoring

*Coming soon - Prometheus + Grafana stack*

Will monitor:
- Container CPU/memory usage
- MongoDB metrics (connections, ops, latency)
- Disk usage trends
- Backup success/failure
- API response times

---

## Backup & Recovery

### Automated Backups

Configure automated backups with cron:

```bash
# Edit crontab
crontab -e

# Add daily backup at 3 AM
0 3 * * * cd /opt/vordr && ./scripts/backup_complete.sh /opt/vordr/backups >> /var/log/vordr-backup.log 2>&1

# Add weekly cloud sync on Sunday
0 4 * * 0 cd /opt/vordr && CLOUD_SYNC=true CLOUD_BUCKET=s3://vordr-backups ./scripts/backup_complete.sh /opt/vordr/backups >> /var/log/vordr-backup.log 2>&1
```

### Manual Backup

```bash
# Complete backup
cd /opt/vordr
./scripts/backup_complete.sh ./backups

# MongoDB only
./scripts/backup_mongodb.sh ./backups/mongodb

# Artifacts only
./scripts/backup_artifacts.sh ./artifacts ./backups/artifacts
```

### Disaster Recovery

See [Disaster Recovery Runbook](disaster-recovery.md) for complete procedures.

**Quick recovery**:

```bash
# Stop services
docker compose down

# Restore MongoDB
./scripts/restore_mongodb.sh ./backups/mongodb/LATEST_DATE

# Restore artifacts
./scripts/restore_artifacts.sh ./backups/artifacts/LATEST_DATE/artifacts.tar.gz

# Restart services
docker compose up -d
```

---

## Security

### Firewall Configuration

```bash
# Install UFW
sudo apt install ufw

# Allow SSH
sudo ufw allow 22/tcp

# Allow MongoDB (if external access needed - NOT recommended)
# sudo ufw allow from trusted_ip to any port 27017

# Enable firewall
sudo ufw enable
sudo ufw status
```

### MongoDB Security

1. **Authentication** (✅ Already configured)
   - Admin user with root privileges
   - App user with limited permissions

2. **Network Access**
   - Bind to localhost only (default)
   - Use internal Docker network
   - Never expose 27017 to internet

3. **Encryption**
   - Use TLS/SSL for connections (configure in production)
   - Encrypt backups at rest (S3 encryption)

### Docker Security

```bash
# Run containers as non-root
# Already configured in Dockerfile

# Scan images for vulnerabilities
docker scout quickview

# Update base images regularly
docker compose pull
docker compose up -d
```

### Secrets Management

**Never commit secrets to git!**

- Use `.env` for local secrets
- Use Docker secrets for production
- Rotate passwords quarterly

```bash
# Create Docker secret
echo "my_password" | docker secret create mongo_password -

# Use in compose
# secrets:
#   mongo_password:
#     external: true
```

---

## Updates & Maintenance

### Updating Vordr

```bash
# Backup first!
./scripts/backup_complete.sh ./backups/pre-update

# Pull latest code
git fetch
git pull origin main

# Rebuild images
docker compose build

# Restart services
docker compose up -d

# Verify
docker compose ps
```

### Updating Dependencies

```bash
# Update Python dependencies
cd backend-3d
pip install --upgrade -r requirements.txt

# Update Docker images
docker compose pull
docker compose up -d
```

### Database Maintenance

```bash
# Compact database
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.runCommand({compact: 'models'})"

# Rebuild indexes
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.models.reIndex()"

# Check database size
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.stats()"
```

---

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker compose logs mongodb

# Check disk space
df -h

# Check Docker daemon
sudo systemctl status docker

# Restart Docker
sudo systemctl restart docker
```

### MongoDB Connection Issues

```bash
# Check if running
docker compose ps mongodb

# Check network
docker network inspect infrastructure_backend

# Test connection
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD}

# Check credentials in .env
cat .env | grep MONGO
```

### Performance Issues

```bash
# Check resource usage
docker stats

# Check MongoDB slow queries
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.system.profile.find().sort({ts:-1}).limit(10)"

# Check disk I/O
iostat -x 1
```

### Backup Failures

```bash
# Check logs
cat /var/log/vordr-backup.log

# Check disk space
df -h /opt/vordr/backups

# Test backup manually
./scripts/backup_mongodb.sh ./backups/test

# Verify backup
ls -lh backups/test/
```

---

## Rollback Procedure

If update causes issues:

```bash
# 1. Stop services
docker compose down

# 2. Revert code
git log  # Find previous working commit
git checkout PREVIOUS_COMMIT_SHA

# 3. Restore database (if needed)
./scripts/restore_mongodb.sh ./backups/pre-update/mongodb

# 4. Rebuild and restart
docker compose build
docker compose up -d

# 5. Verify
docker compose ps
docker compose logs -f
```

---

## Performance Optimization

### MongoDB Optimization

```bash
# Enable profiling
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.setProfilingLevel(1, {slowms: 100})"

# Create indexes
# Already configured in init scripts

# Configure cache size (in docker-compose.yml)
# command: --wiredTigerCacheSizeGB 2
```

### Docker Optimization

```yaml
# In docker-compose.yml

# Use tmpfs for temporary data
tmpfs:
  - /tmp

# Optimize logging
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

---

## Monitoring Checklist

### Daily Checks

- [ ] All containers running
- [ ] MongoDB healthy
- [ ] Disk space < 80%
- [ ] Latest backup completed
- [ ] No errors in logs

### Weekly Checks

- [ ] Review slow queries
- [ ] Check backup integrity
- [ ] Update dependencies
- [ ] Review resource usage
- [ ] Test disaster recovery

### Monthly Checks

- [ ] Rotate passwords
- [ ] Review access logs
- [ ] Update documentation
- [ ] Performance testing
- [ ] Security audit

---

## Production Deployment Roadmap

**Phase 3** (Current development):
- [ ] FastAPI backend API
- [ ] Nginx reverse proxy
- [ ] SSL/TLS certificates
- [ ] Production docker-compose.prod.yml
- [ ] Staging environment

**Phase 4** (Planned):
- [ ] Monitoring stack (Prometheus + Grafana)
- [ ] Log aggregation (Loki/ELK)
- [ ] Auto-scaling
- [ ] Multi-region backup
- [ ] CDN integration

---

## Resources

- [Docker Documentation](https://docs.docker.com/)
- [MongoDB Production Notes](https://docs.mongodb.com/manual/administration/production-notes/)
- [Security Best Practices](security.md)
- [Disaster Recovery](disaster-recovery.md)

---

**Questions? Check [Troubleshooting](#troubleshooting) or open an issue!**
