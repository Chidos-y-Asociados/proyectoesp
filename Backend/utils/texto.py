"""
==============================================================================
🛠️ Utilidades Puras de Procesamiento de Texto
Funciones deterministas para sanitización, normalización y extracción segura
==============================================================================
"""

import json
import re


def normalizar_para_busqueda(texto: str) -> str:
    """Función pura que normaliza espacios y minúsculas para comparar fragmentos."""
    return re.sub(r'\s+', ' ', texto.strip().lower())


def verificar_fragmento_en_texto(fragmento: str, texto_completo: str) -> bool:
    """
    Función pura que valida estrictamente si el fragmento original citado por la IA
    existe de forma real en el texto del usuario (evita alucinaciones).
    """
    if not fragmento or not texto_completo:
        return False
    frag_norm = normalizar_para_busqueda(fragmento)
    texto_norm = normalizar_para_busqueda(texto_completo)

    if frag_norm in texto_norm:
        return True

    # Comprobación eliminando signos de puntuación iniciales y finales
    frag_sin_signos = re.sub(r'^[.,;:¡!¿?()"\']+|[.,;:¡!¿?()"\']+$', '', frag_norm)
    return len(frag_sin_signos) >= 3 and frag_sin_signos in texto_norm


def limpiar_texto_sugerencia(texto_raw: str) -> str:
    """Función pura que limpia comillas y prefijos innecesarios devueltos por el LLM."""
    limpio = texto_raw.strip().strip('"\'''«»')
    limpio = re.sub(r'^(aquí tienes|tema|disparador|idea|propuesta):\s*', '', limpio, flags=re.IGNORECASE)
    return limpio.strip()


def parsear_sugerencias_estilo(respuesta_raw: str) -> tuple[dict, ...]:
    """Función pura que extrae la lista de correcciones desde el JSON del LLM."""
    try:
        match_array = re.search(r'\[\s*\{.*?\}\s*\]', respuesta_raw, re.DOTALL)
        if match_array:
            data = json.loads(match_array.group())
            if isinstance(data, list):
                return tuple(item for item in data if isinstance(item, dict))

        match_obj = re.search(r'\{\s*"original".*?\}', respuesta_raw, re.DOTALL)
        if match_obj:
            data = json.loads(match_obj.group())
            if isinstance(data, dict):
                return (data,)
    except Exception:
        pass
    return ()
