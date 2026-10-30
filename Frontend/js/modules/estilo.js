/**
 * ==============================================================================
 * Escribe si puedes — Corrección de Estilo Asistida por IA
 * Sanitización de cadenas HTML y renderizado de tarjetas de sugerencias
 * ==============================================================================
 */

import { DOM } from '../dom.js';
import { solicitarCorreccionEstiloAPI } from '../api.js';

export function escaparHTML(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

export async function solicitarCorreccionEstilo(texto) {
  if (!DOM.styleReviewCard) return;

  DOM.styleReviewStatus.style.display = 'flex';
  DOM.styleSuggestionsList.style.display = 'none';
  DOM.styleFallbackMsg.style.display = 'none';
  DOM.styleSuggestionsList.innerHTML = '';

  try {
    const data = await solicitarCorreccionEstiloAPI(texto);

    DOM.styleReviewStatus.style.display = 'none';

    if (data.disponible && Array.isArray(data.sugerencias) && data.sugerencias.length > 0) {
      DOM.styleSuggestionsList.innerHTML = data.sugerencias.map(sug => `
        <div class="style-item">
          <div class="style-item-header">
            <span class="style-badge-tag original">Original</span>
            <blockquote class="style-quote">“${escaparHTML(sug.original)}”</blockquote>
          </div>
          <div class="style-item-body">
            <span class="style-badge-tag suggestion">Sugerencia</span>
            <p class="style-replacement">${escaparHTML(sug.sugerencia)}</p>
          </div>
          <p class="style-reason"><strong>¿Por qué?</strong> ${escaparHTML(sug.motivo)}</p>
        </div>
      `).join('');
      DOM.styleSuggestionsList.style.display = 'flex';
    } else {
      DOM.styleFallbackMsg.textContent = data.mensaje || 'No se detectaron problemas evidentes en la redacción.';
      DOM.styleFallbackMsg.style.display = 'block';
    }
  } catch (err) {
    console.warn('Aviso corrección de estilo:', err);
    DOM.styleReviewStatus.style.display = 'none';
    DOM.styleFallbackMsg.textContent = 'La corrección de estilo asistida por IA local no está disponible en este momento.';
    DOM.styleFallbackMsg.style.display = 'block';
  }
}
