# Dockerfile
FROM python:3.11-slim as builder

WORKDIR /app

# Variables de entorno
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Crear usuario no-root
RUN useradd -m -u 1000 fastapi && chown -R fastapi:fastapi /app

# Copiar requirements
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --user --no-cache-dir -r requirements.txt

# Etapa final
FROM python:3.11-slim

WORKDIR /app

# Copiar dependencias del builder
COPY --from=builder /root/.local /root/.local
COPY --from=builder /etc/passwd /etc/passwd

# Asegurar que las bibliotecas estén en PATH
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONPATH=/app

# Copiar aplicación
COPY --chown=fastapi:fastapi . .

# Cambiar a usuario no-root
USER fastapi

# Script de inicio
COPY --chown=fastapi:fastapi scripts/entrypoint.sh .
RUN chmod +x entrypoint.sh

# Exponer puerto
EXPOSE 8000

# Comando de inicio
ENTRYPOINT ["./entrypoint.sh"]