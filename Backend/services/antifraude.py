"""
==============================================================================
🛡️ Motor Antifraude y Detección de Gibberish (Funciones Puras)
Filtros rápidos mecánicos, estructura fonética y validación de coherencia en dos niveles
==============================================================================
"""

import re
from config import VOCALES_VALIDAS
from services.ollama_ia import analizar_coherencia_con_ollama


def es_repeticion_mecanica(palabra: str) -> bool:
    """Detecta si un caracter se repite 3 o más veces consecutivas (ej: 'holllla', 'aaaa')."""
    return bool(re.search(r'(.)\1{2,}', palabra.lower()))


def tiene_estructura_fonetica_valida(palabra: str) -> bool:
    """Verifica que palabras con más de 2 letras contengan al menos una vocal o estructura válida."""
    palabra_limpia = re.sub(r'[^a-záéíóúüñ]', '', palabra.lower())
    if len(palabra_limpia) <= 1:
        return True  # Monosílabos o letras sueltas de transición
    vocales_en_palabra = tuple(c for c in palabra_limpia if c in VOCALES_VALIDAS)

    # Si tiene más de 3 letras y cero vocales (ej: 'asdfg', 'jkllñ'), es tecleo aleatorio
    if len(palabra_limpia) >= 3 and len(vocales_en_palabra) == 0:
        return False

    # Proporción de vocales razonable (entre 15% y 85%)
    ratio_vocales = len(vocales_en_palabra) / len(palabra_limpia)
    return 0.15 <= ratio_vocales <= 0.90


def clasificar_palabra(palabra: str) -> tuple[bool, str]:
    """
    Función pura que evalúa si una palabra individual pasa los filtros rápidos.
    Detecta repetición mecánica y ausencia de estructura fonética.
    Este es el primer nivel de defensa (velocidad < 1ms por palabra).
    """
    palabra_limpia = palabra.strip('.,;:¡!¿?()[]{}"\'').lower()

    if not palabra_limpia:
        return True, "vacia"

    if es_repeticion_mecanica(palabra_limpia):
        return False, "Repetición anormal de caracteres consecutivos"

    if not tiene_estructura_fonetica_valida(palabra_limpia):
        return False, "Patrón de tecleo sin estructura lingüística (gibberish)"

    return True, "valida"


def validar_buffer_texto(texto: str) -> dict:
    """
    Pipeline de validación en dos niveles:
    Nivel 1: Filtros fonéticos y mecánicos rápidos en Python puro.
    Nivel 2: Coherencia semántica asistida por modelo local (Ollama Qwen 2.5 3B).
    """
    if not texto.strip():
        return {
            "valido": True,
            "palabras_totales": 0,
            "palabras_validas": 0,
            "palabras_basura": 0,
            "porcentaje_calidad": 100.0,
            "alerta": None,
            "coherencia_ia": None,
        }

    # Nivel 1: Filtros rápidos por palabra
    palabras_crudas = tuple(texto.split())
    evaluaciones = tuple(clasificar_palabra(p) for p in palabras_crudas)

    validas = tuple(p for p, (ok, _) in zip(palabras_crudas, evaluaciones) if ok)
    basuras = tuple((p, motivo) for p, (ok, motivo) in zip(palabras_crudas, evaluaciones) if not ok)

    total = len(palabras_crudas)
    total_validas = len(validas)
    total_basuras = len(basuras)

    calidad = round((total_validas / total) * 100.0, 1) if total > 0 else 100.0

    alerta = None
    if total_basuras > 0:
        ultima_basura, motivo = basuras[-1]
        alerta = f"Se detectó texto no válido: '{ultima_basura}' ({motivo})."

    # Nivel 2: Coherencia con Ollama
    coherencia_ia = None
    if total_validas >= 10:
        coherencia_ia = analizar_coherencia_con_ollama(texto)
        if not coherencia_ia["coherente"] and coherencia_ia["confianza"] in ("alta", "media"):
            motivo_ia = coherencia_ia.get("motivo") or "El modelo local detectó texto sin coherencia semántica."
            alerta = f"[Análisis IA] {motivo_ia}"
            calidad = min(calidad, 40.0)

    return {
        "valido": calidad >= 70.0,
        "palabras_totales": total,
        "palabras_validas": total_validas,
        "palabras_basura": total_basuras,
        "porcentaje_calidad": calidad,
        "alerta": alerta,
        "coherencia_ia": coherencia_ia,
    }
