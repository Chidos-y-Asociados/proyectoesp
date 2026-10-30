/**
 * ==============================================================================
 * Escribe si puedes — Gestión de Temas Cromáticos
 * Conmutación de paletas visuales y persistencia en localStorage
 * ==============================================================================
 */

import { TEMAS } from '../config.js';
import { DOM } from '../dom.js';

export function aplicarTema(id) {
  const tema = TEMAS.find(t => t.id === id) || TEMAS[0];
  document.documentElement.setAttribute('data-theme', tema.id);
  if (DOM.themeNameDisplay) {
    DOM.themeNameDisplay.textContent = tema.nombre;
  }
  try {
    localStorage.setItem('esp-tema', tema.id);
  } catch (e) {
    /* Almacenamiento local no disponible */
  }
}

export function cargarTemaGuardado() {
  let guardado = null;
  try {
    guardado = localStorage.getItem('esp-tema');
  } catch (e) {
    /* Almacenamiento local no disponible */
  }
  aplicarTema(guardado || 'olivetti');
}

export function siguienteTema() {
  const actual = document.documentElement.getAttribute('data-theme');
  const i = TEMAS.findIndex(t => t.id === actual);
  aplicarTema(TEMAS[(i + 1) % TEMAS.length].id);
}
