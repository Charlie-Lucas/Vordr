FROM python:3.11-slim

LABEL maintainer="Vordr Team"
LABEL description="Base Python image for Vordr framework"

WORKDIR /app

# Dépendances système communes
RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Configuration pip
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# User non-root pour sécurité
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python --version || exit 1

ENTRYPOINT ["python"]
