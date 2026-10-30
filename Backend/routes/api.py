"""
==============================================================================
🌐 Rutas y Endpoints de la API REST (Flask Blueprint)
Desacopla los controladores HTTP de la lógica de negocio y servicios de IA
==============================================================================
"""

from flask import Blueprint, request, jsonify, send_from_directory
from config import FRONTEND_DIR
from models.esquemas import CONFIGURACION_NIVELES
from services.antifraude import validar_buffer_texto
from services.ollama_ia import (
    generar_sugerencia_tema_ia,
    generar_resena_con_qwen,
    analizar_estilo_con_qwen,
)
from services.gamificacion import calcular_evaluacion_final

api_bp = Blueprint('api', __name__)


@api_bp.after_app_request
def agregar_cabeceras_cors(response):
    """Permite peticiones seguras locales sin necesidad de librerías externas."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
    return response


@api_bp.route('/')
def index():
    """Sirve la interfaz web principal desde la carpeta Frontend."""
    return send_from_directory(FRONTEND_DIR, 'index.html')


@api_bp.route('/api/niveles', methods=['GET'])
def obtener_niveles():
    """Retorna la lista de niveles y parámetros de configuración inmutables."""
    return jsonify({
        "niveles": [
            {
                "id": n.id,
                "nombre": n.nombre,
                "descripcion": n.descripcion,
                "tolerancia_seg": n.tolerancia_inactividad_seg,
                "meta_palabras": n.meta_palabras,
                "pomodoro_min": n.tiempo_pomodoro_min,
                "descanso_min": n.tiempo_descanso_min
            }
            for n in CONFIGURACION_NIVELES
        ]
    })


@api_bp.route('/api/validar', methods=['POST'])
def validar_texto():
    """Analiza el texto del usuario en dos niveles (fonético + coherencia Ollama)."""
    datos = request.get_json() or {}
    texto = datos.get("texto", "")
    resultado = validar_buffer_texto(texto)
    return jsonify(resultado)


@api_bp.route('/api/tema', methods=['POST'])
def sugerir_tema():
    """Genera o recupera una idea disparadora para comenzar a escribir según el nivel."""
    datos = request.get_json() or {}
    nivel_id = int(datos.get("nivel_id", 1))
    tema_anterior = str(datos.get("tema_anterior", ""))
    resultado = generar_sugerencia_tema_ia(nivel_id, tema_anterior)
    return jsonify(resultado)


@api_bp.route('/api/calificar', methods=['POST'])
def calificar_sesion():
    """Calcula el reporte final de desempeño y genera reseña literaria con Qwen 2.5 3B."""
    datos = request.get_json() or {}
    palabras_validas = int(datos.get("palabras_validas", 0))
    palabras_basura = int(datos.get("palabras_basura", 0))
    pausas_al_limite = int(datos.get("pausas_al_limite", 0))
    tiempo_segundos = float(datos.get("tiempo_segundos", 0.0))
    nivel_id = int(datos.get("nivel_id", 1))
    texto = datos.get("texto", "")

    reporte = calcular_evaluacion_final(
        palabras_validas=palabras_validas,
        palabras_basura=palabras_basura,
        pausas_al_limite=pausas_al_limite,
        tiempo_segundos=tiempo_segundos,
        nivel_id=nivel_id
    )

    reporte["resena_ia"] = generar_resena_con_qwen(
        texto=texto,
        wpm=reporte["wpm"],
        palabras_validas=palabras_validas
    )

    return jsonify(reporte)


@api_bp.route('/api/estilo', methods=['POST'])
def revisar_estilo():
    """
    Endpoint desacoplado para corrección de estilo asistida por Qwen 2.5 3B.
    Se ejecuta de forma asíncrona tras abrir el modal de calificación.
    """
    datos = request.get_json() or {}
    texto = str(datos.get("texto", ""))
    resultado = analizar_estilo_con_qwen(texto)
    return jsonify(resultado)
