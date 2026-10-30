"""Módulo de Utilidades."""
from .texto import (
    normalizar_para_busqueda,
    verificar_fragmento_en_texto,
    limpiar_texto_sugerencia,
    parsear_sugerencias_estilo,
)

__all__ = [
    "normalizar_para_busqueda",
    "verificar_fragmento_en_texto",
    "limpiar_texto_sugerencia",
    "parsear_sugerencias_estilo",
]
