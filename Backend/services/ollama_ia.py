"""
==============================================================================
🤖 Servicio de Integración con IA Local (Ollama — Qwen 2.5 3B)
Construcción de prompts, llamadas HTTP deterministas, validación anti-alucinaciones
y mecanismos de fallback con catálogos inmutables
==============================================================================
"""

import json
import random
import re
import urllib.request
from typing import Tuple

from config import (
    OLLAMA_API_URL,
    OLLAMA_MODELO,
    TIMEOUT_COHERENCIA_SEG,
    TIMEOUT_TEMA_SEG,
    TIMEOUT_ESTILO_SEG,
    TIMEOUT_RESENA_SEG,
)
from models.esquemas import (
    TemaSugerido,
    SugerenciaEstilo,
    TEMAS_PREDEFINIDOS,
)
from utils.texto import (
    limpiar_texto_sugerencia,
    parsear_sugerencias_estilo,
    verificar_fragmento_en_texto,
)


# ==============================================================================
# 1. ANÁLISIS DE COHERENCIA SEMÁNTICA (Antifraude con IA)
# ==============================================================================

def analizar_coherencia_con_ollama(texto: str, timeout_seg: float = TIMEOUT_COHERENCIA_SEG) -> dict:
    """
    Segundo nivel de análisis: consulta al modelo local qwen2.5:3b para evaluar
    si el texto completo es semánticamente coherente o es relleno/tecleo sin sentido.
    """
    if not texto or len(texto.strip().split()) < 5:
        return {"coherente": True, "confianza": "baja", "motivo": None, "fuente": "sin_contexto"}

    fragmento = ' '.join(texto.strip().split()[-300:])

    prompt = (
        "Eres un detector de texto coherente en español. Tu única tarea es evaluar "
        "si el siguiente fragmento fue escrito por un humano con sentido, o si es "
        "tecleo aleatorio/relleno sin significado.\n\n"
        f"Fragmento:\n\"\"\"{fragmento}\"\"\"\n\n"
        "Responde ÚNICAMENTE con un JSON válido sin markdown, con este formato exacto:\n"
        '{"coherente": true/false, "confianza": "alta"/"media"/"baja", "motivo": "...o null"}\n'
        "No agregues nada más."
    )

    try:
        req_data = json.dumps({
            "model": OLLAMA_MODELO,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,   # Baja temperatura: respuesta determinista
                "num_predict": 80
            }
        }).encode('utf-8')

        req = urllib.request.Request(
            OLLAMA_API_URL,
            data=req_data,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=timeout_seg) as response:
            if response.status == 200:
                res_raw = json.loads(response.read().decode('utf-8'))
                respuesta_texto = res_raw.get('response', '').strip()

                json_match = re.search(r'\{.*?\}', respuesta_texto, re.DOTALL)
                if json_match:
                    resultado_modelo = json.loads(json_match.group())
                    return {
                        "coherente": bool(resultado_modelo.get("coherente", True)),
                        "confianza": resultado_modelo.get("confianza", "media"),
                        "motivo": resultado_modelo.get("motivo"),
                        "fuente": "ollama"
                    }

    except Exception as e:
        print(f"[Aviso] Coherencia Ollama: timeout o error ({type(e).__name__}: {e}). Usando fallback.")

    return {"coherente": True, "confianza": "baja", "motivo": None, "fuente": "fallback"}


# ==============================================================================
# 2. GENERACIÓN Y SUGERENCIA DE TEMAS DE ESCRITURA
# ==============================================================================

def obtener_temas_por_nivel(nivel_id: int) -> tuple[TemaSugerido, ...]:
    """Función pura que filtra los temas predefinidos según el nivel solicitado."""
    temas = tuple(t for t in TEMAS_PREDEFINIDOS if t.nivel_id == nivel_id)
    return temas if temas else TEMAS_PREDEFINIDOS


def seleccionar_tema_fallback(nivel_id: int, tema_actual: str = "") -> str:
    """Selecciona un tema predefinido garantizando que no se repita con el actual."""
    temas_disponibles = obtener_temas_por_nivel(nivel_id)
    candidatos = tuple(t.texto for t in temas_disponibles if t.texto != tema_actual)
    if not candidatos:
        candidatos = tuple(t.texto for t in temas_disponibles)
    return random.choice(candidatos) if candidatos else "Escribe libremente lo primero que llegue a tu mente sin juzgar el resultado."


def construir_prompt_tema(nivel_id: int) -> str:
    """Función pura que construye el prompt para disparadores temáticos según el nivel."""
    match nivel_id:
        case 1:
            enfoque = "un disparador de escritura creativo sobre algo COTIDIANO, sensorial o una memoria simple (máximo 2 oraciones breves y sugerentes)"
        case 2:
            enfoque = "una premisa narrativa intrigante sobre un PERSONAJE curioso o una SITUACIÓN con misterio/conflicto inmediato (máximo 2 oraciones breves)"
        case 3:
            enfoque = "un tema ABSTRACTO, filosófico o poético que desafíe la imaginación y el pensamiento lateral (máximo 2 oraciones breves y profundas)"
        case _:
            enfoque = "una idea creativa e inspiradora para comenzar a escribir sin bloqueo (máximo 2 oraciones)"

    return (
        f"Eres un mentor de escritura creativa. Genera {enfoque} en español para que un escritor empiece a redactar de inmediato.\n\n"
        "Reglas estrictas:\n"
        "- Escribe ÚNICAMENTE la idea/disparador en 1 o 2 oraciones directas.\n"
        "- NO uses saludos, ni comillas introductorias, ni frases como 'Aquí tienes una idea:' o 'Disparador:'.\n"
        "- Redacta directamente en tono inspirador."
    )


def generar_sugerencia_tema_ia(nivel_id: int, tema_actual: str = "", timeout_seg: float = TIMEOUT_TEMA_SEG) -> dict:
    """
    Genera una idea para arrancar a escribir usando Qwen 2.5 3B.
    Si Ollama tarda más de timeout_seg o falla, extrae un tema del catálogo inmutable.
    """
    prompt = construir_prompt_tema(nivel_id)
    try:
        req_data = json.dumps({
            "model": OLLAMA_MODELO,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.85,  # Alta temperatura para variedad creativa
                "num_predict": 70
            }
        }).encode('utf-8')

        req = urllib.request.Request(
            OLLAMA_API_URL,
            data=req_data,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=timeout_seg) as response:
            if response.status == 200:
                res_raw = json.loads(response.read().decode('utf-8'))
                texto_gen = limpiar_texto_sugerencia(res_raw.get('response', ''))
                if texto_gen and len(texto_gen) >= 15:
                    return {
                        "sugerencia": texto_gen,
                        "fuente": "ollama",
                        "nivel_id": nivel_id
                    }
    except Exception as e:
        print(f"[Aviso] Sugerencia tema Ollama fallback ({type(e).__name__}: {e})")

    return {
        "sugerencia": seleccionar_tema_fallback(nivel_id, tema_actual),
        "fuente": "fallback",
        "nivel_id": nivel_id
    }


# ==============================================================================
# 3. CORRECCIÓN DE ESTILO Y DETECCIÓN DE MEJORAS
# ==============================================================================

def filtrar_sugerencias_estilo_validas(
    sugerencias_crudas: tuple[dict, ...],
    texto_usuario: str,
    max_items: int = 3
) -> tuple[SugerenciaEstilo, ...]:
    """
    Función pura que descarta sugerencias con citas alucinadas y devuelve
    como máximo max_items sugerencias autenticadas en el texto.
    """
    validas: list[SugerenciaEstilo] = []
    for item in sugerencias_crudas:
        orig = str(item.get("original", "")).strip()
        sug = str(item.get("sugerencia", "")).strip()
        mot = str(item.get("motivo", "")).strip()

        if orig and sug and mot and verificar_fragmento_en_texto(orig, texto_usuario):
            validas.append(SugerenciaEstilo(original=orig, sugerencia=sug, motivo=mot))
            if len(validas) >= max_items:
                break
    return tuple(validas)


def construir_prompt_estilo(texto: str) -> str:
    """Función pura que arma el prompt de corrección de estilo para Qwen."""
    fragmento = ' '.join(texto.strip().split()[-400:])
    return (
        "Eres un corrector de estilo en español. Analiza el siguiente texto y detecta hasta 3 oportunidades de mejora "
        "(repeticiones de palabras, frases redundantes, errores gramaticales u ortográficos o falta de fluidez).\n\n"
        f"Texto del estudiante:\n\"\"\"{fragmento}\"\"\"\n\n"
        "Reglas obligatorias:\n"
        "1. El campo 'original' DEBE ser una cita EXACTA y textual de palabras que aparezcan en el texto (sin inventar).\n"
        "2. El campo 'sugerencia' debe mostrar cómo reescribir ese fragmento de forma más elegante o correcta.\n"
        "3. El campo 'motivo' debe explicar brevemente la razón de la sugerencia (1 oración concisa).\n"
        "4. Responde ÚNICAMENTE con un JSON array válido con este formato:\n"
        '[{"original": "fragmento exacto", "sugerencia": "versión mejorada", "motivo": "explicación breve"}]\n'
        "Si el texto no tiene errores evidentes o es muy breve, responde con un array vacío: []"
    )


def analizar_estilo_con_qwen(texto: str, timeout_seg: float = TIMEOUT_ESTILO_SEG) -> dict:
    """
    Consulta a Ollama de forma asíncrona/aislada para corrección de estilo.
    No afecta la calificación matemática.
    """
    palabras = texto.strip().split()
    if len(palabras) < 10:
        return {
            "disponible": True,
            "sugerencias": [],
            "mensaje": "Escribe un texto más extenso (al menos 10 palabras) para recibir sugerencias de estilo."
        }

    prompt = construir_prompt_estilo(texto)
    try:
        req_data = json.dumps({
            "model": OLLAMA_MODELO,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,   # Baja temperatura para evitar alucinaciones
                "num_predict": 220
            }
        }).encode('utf-8')

        req = urllib.request.Request(
            OLLAMA_API_URL,
            data=req_data,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=timeout_seg) as response:
            if response.status == 200:
                res_raw = json.loads(response.read().decode('utf-8'))
                respuesta_texto = res_raw.get('response', '').strip()
                sugerencias_crudas = parsear_sugerencias_estilo(respuesta_texto)
                sugerencias_validadas = filtrar_sugerencias_estilo_validas(sugerencias_crudas, texto)

                return {
                    "disponible": True,
                    "sugerencias": [
                        {"original": s.original, "sugerencia": s.sugerencia, "motivo": s.motivo}
                        for s in sugerencias_validadas
                    ],
                    "mensaje": "Análisis de estilo completado." if sugerencias_validadas else "¡Excelente redacción! No se detectaron problemas evidentes de repetición o sintaxis."
                }
    except Exception as e:
        print(f"[Aviso] Corrección de estilo Ollama ({type(e).__name__}: {e})")

    return {
        "disponible": False,
        "sugerencias": [],
        "mensaje": "La corrección de estilo asistida por IA local no está disponible en este momento."
    }


# ==============================================================================
# 4. RESEÑA LITERARIA FINAL
# ==============================================================================

def generar_resena_con_qwen(texto: str, wpm: float, palabras_validas: int, timeout_seg: float = TIMEOUT_RESENA_SEG) -> dict:
    """Consulta al modelo local qwen2.5:3b para obtener crítica literaria de la redacción."""
    if palabras_validas < 10 or not texto.strip():
        return {
            "disponible": True,
            "modelo": OLLAMA_MODELO,
            "comentario": "¡Buen inicio! Redacta al menos 10 palabras para que Qwen 2.5 pueda analizar tu estilo literario y flujo de ideas."
        }

    prompt = (
        f"Eres un mentor de redacción creativa en español. Un estudiante completó una sesión de escritura rápida "
        f"produciendo {palabras_validas} palabras a una velocidad de {wpm} palabras por minuto (WPM).\n\n"
        f"Texto producido:\n\"\"\"{texto.strip()[:1500]}\"\"\"\n\n"
        f"En máximo 3 oraciones concisas y motivadoras: 1) Destaca el tema o atmósfera del texto, "
        f"2) Menciona una virtud de la redacción, 3) Da una sugerencia para mejorar la fluidez creativa. "
        f"Responde directamente en tono cercano y constructivo."
    )

    try:
        req_data = json.dumps({
            "model": OLLAMA_MODELO,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 150
            }
        }).encode('utf-8')

        req = urllib.request.Request(
            OLLAMA_API_URL,
            data=req_data,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=timeout_seg) as response:
            if response.status == 200:
                res_data = json.loads(response.read().decode('utf-8'))
                comentario = res_data.get('response', '').strip()
                return {
                    "disponible": True,
                    "modelo": OLLAMA_MODELO,
                    "comentario": comentario or "Texto evaluado con éxito por el modelo local."
                }
    except Exception as e:
        print(f"[Aviso] Ollama: No fue posible conectar con {OLLAMA_MODELO} ({e})")

    return {
        "disponible": False,
        "modelo": OLLAMA_MODELO,
        "comentario": "Ollama local no respondió a tiempo. Tu calificación matemática y métricas de desempeño se calcularon al 100%."
    }
