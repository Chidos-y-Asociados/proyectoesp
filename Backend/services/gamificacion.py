"""
==============================================================================
🏆 Motor de Gamificación y Evaluación de Desempeño
Cálculo funcional de puntuación, velocidad WPM, estrellas y rangos
==============================================================================
"""

from models.esquemas import CONFIGURACION_NIVELES


def calcular_evaluacion_final(
    palabras_validas: int,
    palabras_basura: int,
    pausas_al_limite: int,
    tiempo_segundos: float,
    nivel_id: int
) -> dict:
    """Función pura que computa la calificación final estructurada y feedback motivador."""
    minutos = max(tiempo_segundos / 60.0, 0.1)
    wpm = round(palabras_validas / minutos, 1)

    nivel = next((n for n in CONFIGURACION_NIVELES if n.id == nivel_id), CONFIGURACION_NIVELES[0])

    meta_alcanzada = min(palabras_validas / max(nivel.meta_palabras, 1), 1.0)
    puntaje_meta = meta_alcanzada * 50.0

    ratio_calidad = (palabras_validas / max(palabras_validas + palabras_basura, 1))
    puntaje_calidad = ratio_calidad * 30.0

    penalizacion_pausas = min(pausas_al_limite * 2.0, 20.0)
    puntaje_fluidez = max(20.0 - penalizacion_pausas, 0.0)

    puntaje_total = round(min(puntaje_meta + puntaje_calidad + puntaje_fluidez, 100.0), 1)

    match puntaje_total:
        case p if p >= 95.0:
            estrellas = 5
            rango = "Maestro de la Fluidez — Mente Imparable"
        case p if p >= 85.0:
            estrellas = 4
            rango = "Escritor Enfocado — Alta Concentración"
        case p if p >= 70.0:
            estrellas = 3
            rango = "Redactor Prometedor — Buen Ritmo"
        case p if p >= 50.0:
            estrellas = 2
            rango = "En Entrenamiento — Vence la Duda"
        case _:
            estrellas = 1
            rango = "Calentamiento Necesario — No Te Detengas"

    return {
        "puntaje_total": puntaje_total,
        "estrellas": estrellas,
        "rango": rango,
        "wpm": wpm,
        "palabras_validas": palabras_validas,
        "palabras_descartadas": palabras_basura,
        "pausas_criticas": pausas_al_limite,
        "tiempo_total_seg": round(tiempo_segundos, 1),
        "cumplio_meta": palabras_validas >= nivel.meta_palabras,
    }
