"""
==============================================================================
⚙️ Configuración Global del Backend — Escribe si puedes
Parámetros de entorno, rutas estáticas, catálogo de niveles y temas de respaldo
==============================================================================
"""

import os
from typing import NamedTuple

# Directorio del Frontend
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'Frontend'))
if not os.path.exists(FRONTEND_DIR):
    FRONTEND_DIR = os.path.join(BASE_DIR, 'Frontend')

# Configuración del servidor Flask
PORT = int(os.environ.get("PORT", 5000))
HOST = os.environ.get("HOST", "0.0.0.0")
DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() in ("true", "1")

# Configuración de Ollama Local (Qwen 2.5 3B)
OLLAMA_API_URL = os.environ.get("OLLAMA_API_URL", "http://localhost:11434/api/generate")
OLLAMA_MODELO = os.environ.get("OLLAMA_MODEL", "qwen2.5:3b")

# Timeouts para llamadas a Ollama (en segundos)
TIMEOUT_COHERENCIA_SEG = 5.0
TIMEOUT_TEMA_SEG = 8.0
TIMEOUT_ESTILO_SEG = 18.0
TIMEOUT_RESENA_SEG = 35.0

# Conjunto inmutable de vocales en español con lookup O(1)
VOCALES_VALIDAS: frozenset[str] = frozenset({'a', 'e', 'i', 'o', 'u', 'á', 'é', 'í', 'ó', 'ú', 'ü'})
