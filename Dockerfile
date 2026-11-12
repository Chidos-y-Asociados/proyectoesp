# ==============================================================================
# Dockerfile — "Escribe si puedes"
# Imagen basada en Python 3.12 (Debian Slim) para Backend Flask y Frontend Estático
# ==============================================================================

FROM python:3.12-slim

# Evita que Python escriba archivos de bytecode (.pyc) y activa salida inmediata de logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo raíz dentro del contenedor
WORKDIR /app

# Instalar dependencias de Python primero (aprovecha la caché de capas de Docker)
COPY Backend/requirements.txt /app/Backend/requirements.txt
RUN pip install --no-cache-dir -r /app/Backend/requirements.txt

# Copiar el código fuente respetando la estructura de carpetas
COPY Backend/ /app/Backend/
COPY Frontend/ /app/Frontend/

# Asegurar que el directorio Backend esté en el PYTHONPATH para las importaciones modulares
ENV PYTHONPATH=/app/Backend

# Variables de entorno por defecto
ENV PORT=5000
ENV HOST=0.0.0.0
ENV OLLAMA_API_URL=http://host.docker.internal:11434/api/generate
ENV OLLAMA_MODEL=qwen2.5:3b

# Exponer el puerto de Flask
EXPOSE 5000

# Punto de entrada principal identificado en Backend/main.py
CMD ["python", "Backend/main.py"]

