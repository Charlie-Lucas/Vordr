# Exemple de serveur MCP personnalisé en Python
# Ce fichier montre comment créer votre propre serveur MCP

FROM python:3.11-slim

WORKDIR /app

# Installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code du serveur
COPY server.py .

# Le serveur MCP communique via stdio
CMD ["python", "server.py"]
