# Docker Security Best Practices for Vordr

This document outlines the security hardening measures implemented in the Vordr infrastructure.

## 🔒 Container Hardening

### 1. Non-Root User

All containers run as non-root users:

```dockerfile
# Create dedicated user with specific UID
RUN useradd -m -u 1000 -s /bin/bash robotics
USER robotics
```

**Benefits**:
- Limits attack surface
- Prevents privilege escalation
- Follows principle of least privilege

### 2. Multi-Stage Builds

Build dependencies isolated from runtime:

```dockerfile
FROM python:3.11-slim-bullseye AS builder
# ... build stage ...

FROM python:3.11-slim-bullseye AS output
# ... minimal runtime ...
```

**Benefits**:
- Smaller final image (reduced attack surface)
- No build tools in production
- Faster deployment

### 3. Minimal Base Images

Using `slim` variants instead of full images:

- `python:3.11-slim-bullseye` (45MB) vs `python:3.11` (380MB)
- Only essential packages installed
- Reduced CVE exposure

### 4. Read-Only Root Filesystem

```yaml
# docker-compose.yml
read_only: true
tmpfs:
  - /tmp
  - /var/run
```

**Benefits**:
- Prevents malware persistence
- Limits exploit capabilities
- Forces explicit write permissions

### 5. Capability Dropping

```yaml
cap_drop:
  - ALL
cap_add:
  - NET_BIND_SERVICE  # Only if needed
```

**Benefits**:
- Removes unnecessary Linux capabilities
- Limits container privileges
- Reduces kernel attack surface

### 6. Resource Limits

```yaml
deploy:
  resources:
    limits:
      cpus: '1.0'
      memory: 1G
    reservations:
      cpus: '0.5'
      memory: 512M
```

**Benefits**:
- Prevents resource exhaustion attacks
- Limits DoS impact
- Ensures fair resource allocation

## 🔍 Security Scanning

### 1. Trivy - Container Vulnerability Scanner

**Workflow**: `.github/workflows/container-security.yml`

Scans:
- OS packages
- Application dependencies
- Configuration files
- Misconfigurations

**Schedule**: Daily at 2 AM UTC + on push

**Severity threshold**: CRITICAL, HIGH

### 2. CodeQL - Static Application Security Testing (SAST)

**Workflow**: `.github/workflows/codeql.yml`

Detects:
- SQL injection
- XSS vulnerabilities
- Path traversal
- Insecure deserialization
- Hardcoded credentials

**Schedule**: Weekly on Monday + on push

### 3. OWASP Dependency-Check

Identifies known vulnerabilities in dependencies.

**Schedule**: Part of container-security workflow

## 📦 Dependency Management

### Dependabot Configuration

**File**: `.github/dependabot.yml`

**Updates**:
- Python packages (pip) - Weekly
- GitHub Actions - Weekly
- Docker base images - Weekly

**Features**:
- Automatic PR creation
- Security updates prioritized
- Grouped minor/patch updates

## 🔐 Secrets Management

### 1. Environment Variables

Never commit secrets to git!

```bash
# .env (gitignored)
MONGO_ROOT_PASSWORD=strong_password_here
MONGO_APP_PASSWORD=another_strong_password
```

### 2. Docker Secrets (Production)

```yaml
secrets:
  mongodb_root_password:
    file: ./secrets/mongodb_root_password.txt
    
services:
  mongodb:
    secrets:
      - mongodb_root_password
```

### 3. GitHub Secrets

Store sensitive values in repository settings:
- `MONGO_ROOT_PASSWORD`
- `MONGO_APP_PASSWORD`
- Cloud storage credentials

## 🛡️ Network Security

### 1. Internal Networks

```yaml
networks:
  backend:
    internal: true  # No external access
  frontend:
    # External access allowed
```

### 2. Port Exposure

Only expose necessary ports:

```yaml
ports:
  - "27017:27017"  # MongoDB - ONLY in development
  # In production, use internal networks only
```

### 3. Security Headers

```nginx
# Nginx configuration
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
```

## 📊 SBOM (Software Bill of Materials)

Generated automatically with Trivy:

```bash
# Artifact: sbom.json
# Format: CycloneDX
# Retention: 90 days
```

**Benefits**:
- Vulnerability tracking
- License compliance
- Supply chain security

## ✅ Security Checklist

### Pre-Deployment

- [ ] All containers run as non-root
- [ ] Read-only filesystem where possible
- [ ] Resource limits configured
- [ ] No secrets in code/config
- [ ] Security scans passed
- [ ] SBOM generated
- [ ] Dependencies up to date

### Runtime

- [ ] TLS/SSL enabled (HTTPS)
- [ ] MongoDB authentication enabled
- [ ] Secrets properly managed
- [ ] Network isolation configured
- [ ] Logging enabled
- [ ] Monitoring active

### Maintenance

- [ ] Weekly Dependabot reviews
- [ ] Monthly security audits
- [ ] Incident response plan updated
- [ ] Access controls reviewed
- [ ] Backup/restore tested

## 🚨 Security Incident Response

### 1. Detection

- GitHub Security Alerts
- Trivy scan failures
- Unusual log patterns
- Monitoring alerts

### 2. Response

1. **Assess severity** (Critical/High/Medium/Low)
2. **Isolate affected systems**
3. **Apply patches/updates**
4. **Verify remediation**
5. **Document incident**

### 3. Post-Mortem

- Root cause analysis
- Prevention measures
- Update runbooks
- Team communication

## 📚 References

- [OWASP Docker Security](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- [CIS Docker Benchmark](https://www.cisecurity.org/benchmark/docker)
- [Trivy Documentation](https://aquasecurity.github.io/trivy/)
- [GitHub Security Features](https://docs.github.com/en/code-security)

## 🔄 Regular Reviews

**Weekly**:
- Dependabot PRs
- Security scan results

**Monthly**:
- SBOM review
- Dependency audit
- Access control review

**Quarterly**:
- Penetration testing
- Security policy updates
- Incident response drills

---

**Last Updated**: 2025-10-18  
**Next Review**: 2025-11-18
