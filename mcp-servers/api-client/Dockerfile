FROM python:3.11-slim

LABEL maintainer="Vordr Team"
LABEL description="MCP Server for external API calls"

WORKDIR /app

# Copier les dépendances
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code source
COPY src/ ./src/

# User non-root
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

# Variables d'environnement par défaut
ENV API_BASE_URL="" \
    AUTH_TYPE="bearer" \
    RATE_LIMIT="100" \
    REQUEST_TIMEOUT="30"

# Point d'entrée
ENTRYPOINT ["python", "src/server.py"]
