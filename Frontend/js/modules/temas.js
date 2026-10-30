/**
 * ==============================================================================
 * Escribe si puedes — Disparadores Creativos y Temas Sugeridos
 * Solicitud de ideas inspiradoras generadas por IA y control de visibilidad
 * ==============================================================================
 */

import { AppState } from '../state.js';
import { DOM } from '../dom.js';
import { TEMAS_FALLBACK } from '../config.js';
import { solicitarTemaAPI } from '../api.js';

export async function solicitarTemaSugerido(forzarOtro = false) {
  if (AppState.cargandoTema) return;
  AppState.cargandoTema = true;

  if (DOM.btnOtroTema) {
    DOM.btnOtroTema.disabled = true;
    DOM.btnOtroTema.classList.add('loading');
  }

  if (DOM.topicText) {
    DOM.topicText.textContent = 'Buscando una idea inspiradora…';
  }

  const nivelId = AppState.nivelSeleccionado ? AppState.nivelSeleccionado.id : 1;
  const temaAnterior = forzarOtro ? AppState.temaActual : '';

  try {
    const data = await solicitarTemaAPI(nivelId, temaAnterior);
    AppState.temaActual = data.sugerencia || '';
    if (DOM.topicText) {
      DOM.topicText.textContent = AppState.temaActual;
    }
  } catch (err) {
    console.warn('Fallback local de tema:', err);
    AppState.temaActual = TEMAS_FALLBACK[(nivelId - 1) % TEMAS_FALLBACK.length];
    if (DOM.topicText) {
      DOM.topicText.textContent = AppState.temaActual;
    }
  } finally {
    AppState.cargandoTema = false;
    if (DOM.btnOtroTema) {
      DOM.btnOtroTema.disabled = false;
      DOM.btnOtroTema.classList.remove('loading');
    }
    actualizarVisibilidadTarjetaTema();
  }
}

export function actualizarVisibilidadTarjetaTema() {
  if (!DOM.topicCard) return;
  // La tarjeta no debe bloquear ni mostrarse una vez que el usuario empieza a redactar
  if (DOM.writingArea && DOM.writingArea.value.trim().length > 0) {
    DOM.topicCard.classList.add('hidden');
  } else {
    DOM.topicCard.classList.remove('hidden');
  }
}
