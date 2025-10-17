FROM node:20-alpine

LABEL maintainer="Vordr Team"
LABEL description="Base Node.js image for Vordr framework"

WORKDIR /app

# Dépendances système communes
RUN apk add --no-cache \
    git \
    bash \
    curl

# Configuration npm
RUN npm config set update-notifier false && \
    npm config set fund false

# User non-root pour sécurité
USER node

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD node --version || exit 1

ENTRYPOINT ["node"]
