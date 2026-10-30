/**
 * ==============================================================================
 * Escribe si puedes — Gestión de Dificultad y Niveles
 * Selección de nivel, actualización de HUD y renderizado dinámico del modal
 * ==============================================================================
 */

import { AppState } from '../state.js';
import { DOM } from '../dom.js';
import { cargarNivelesAPI } from '../api.js';
import { actualizarDisplayPomodoro } from './pomodoro.js';
import { reiniciarEstadoSesion } from './gamificacion.js';
import { solicitarTemaSugerido } from './temas.js';

export function seleccionarNivel(nivelId) {
  const nivel = AppState.niveles.find(n => n.id === nivelId);
  if (!nivel) return;

  AppState.nivelSeleccionado = nivel;
  DOM.levelNameDisplay.textContent = `Nivel ${nivel.id}: ${nivel.nombre}`;
  DOM.secondsLeftDisplay.textContent = `${nivel.tolerancia_seg.toFixed(1)}s`;
  DOM.wordsCounter.textContent = `0 / ${nivel.meta_palabras}`;
  AppState.pomodoroSegundosRestantes = nivel.pomodoro_min * 60;
  actualizarDisplayPomodoro();
  reiniciarEstadoSesion();
  solicitarTemaSugerido();
}

export function renderizarSelectorNiveles() {
  DOM.levelsGridContainer.innerHTML = AppState.niveles.map(n => `
    <div class="level-card ${AppState.nivelSeleccionado && n.id === AppState.nivelSeleccionado.id ? 'selected' : ''}" data-nivel-id="${n.id}">
      <div class="level-card-info">
        <h3>Nivel ${n.id}: ${n.nombre}</h3>
        <p>${n.descripcion} — Meta: <strong>${n.meta_palabras} palabras</strong></p>
      </div>
      <div class="level-badge-tag">⏱️ ${n.tolerancia_seg}s pausa máx.</div>
    </div>
  `).join('');

  document.querySelectorAll('.level-card').forEach(card => {
    card.addEventListener('click', () => {
      const id = parseInt(card.getAttribute('data-nivel-id'), 10);
      seleccionarNivel(id);
      renderizarSelectorNiveles();
    });
  });
}

export async function inicializarNiveles() {
  AppState.niveles = await cargarNivelesAPI();
  if (AppState.niveles.length > 0) {
    seleccionarNivel(AppState.niveles[0].id);
    renderizarSelectorNiveles();
  }
}
