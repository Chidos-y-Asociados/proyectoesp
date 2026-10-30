"""
==============================================================================
🧠 Escribe si puedes — Backend API (Python Flask)
Núcleo de Programación Funcional: Detección de Gibberish, Pomodoro, 
Sugerencias Temáticas y Corrección de Estilo Asistida por IA Local (Qwen 2.5 3B)
Estudiantes: Diego Guadalupe Torres Bravo y Christopher Emmanuel Jimenez Cuevas
==============================================================================
"""

from flask import Flask
from config import FRONTEND_DIR, PORT, HOST, DEBUG
from routes.api import api_bp

# Re-exportaciones de compatibilidad para asegurar que ningún import externo se rompa
from models.esquemas import (
    NivelConfig,
    TemaSugerido,
    SugerenciaEstilo,
    CONFIGURACION_NIVELES,
    TEMAS_PREDEFINIDOS,
)
from utils.texto import (
    normalizar_para_busqueda,
    verificar_fragmento_en_texto,
    limpiar_texto_sugerencia,
    parsear_sugerencias_estilo,
)
from services.antifraude import (
    es_repeticion_mecanica,
    tiene_estructura_fonetica_valida,
    clasificar_palabra,
    validar_buffer_texto,
)
from services.ollama_ia import (
    analizar_coherencia_con_ollama,
    construir_prompt_tema,
    obtener_temas_por_nivel,
    seleccionar_tema_fallback,
    generar_sugerencia_tema_ia,
    filtrar_sugerencias_estilo_validas,
    construir_prompt_estilo,
    analizar_estilo_con_qwen,
    generar_resena_con_qwen,
)
from services.gamificacion import calcular_evaluacion_final


def create_app() -> Flask:
    """Fábrica de la aplicación Flask configurando estáticos y rutas modulares."""
    application = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
    application.register_blueprint(api_bp)
    return application


app = create_app()

if __name__ == '__main__':
    print(f"[INFO] Servidor 'Escribe si puedes' ejecutándose en http://localhost:{PORT}")
    app.run(debug=DEBUG, port=PORT, host=HOST)
