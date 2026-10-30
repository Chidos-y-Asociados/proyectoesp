/**
 * ==============================================================================
 * Escribe si puedes — Bucle de Monitoreo de Inactividad y Borrado Punitivo
 * Medición de alta precisión con requestAnimationFrame y feedback sensorial
 * ==============================================================================
 */

import { AppState } from '../state.js';
import { DOM } from '../dom.js';

export function iniciarLoopInactividad() {
  if (AppState.animFrameId) cancelAnimationFrame(AppState.animFrameId);

  const step = () => {
    if (AppState.estadoJuego === 'ESCRIBIENDO' && AppState.fasePomodoro === 'ESCRITURA') {
      const ahora = performance.now();
      const tiempoTranscurridoInactivo = (ahora - AppState.ultimaPulsacionMs) / 1000;
      const tolerancia = AppState.nivelSeleccionado.tolerancia_seg;
      const restante = Math.max(tolerancia - tiempoTranscurridoInactivo, 0);

      const porcentajeRestante = (restante / tolerancia) * 100;
      const porcentajePeligro = 100 - porcentajeRestante;

      // Actualizar Barra y Display
      DOM.inactivityBar.style.width = `${porcentajeRestante}%`;
      DOM.secondsLeftDisplay.textContent = `${restante.toFixed(1)}s`;

      // Clases reactivas de la barra de cinta
      if (porcentajeRestante < 25) {
        DOM.inactivityBar.className = 'meter-bar danger';
        DOM.dangerOverlay.style.opacity = (porcentajePeligro / 100) * 0.95;
        DOM.dangerOverlay.classList.add('critical');
        if (!AppState.alertaPeligroActiva) {
          AppState.pausasAlLimite++;
          AppState.alertaPeligroActiva = true;
        }
      } else if (porcentajeRestante < 55) {
        DOM.inactivityBar.className = 'meter-bar warning';
        DOM.dangerOverlay.style.opacity = (porcentajePeligro / 100) * 0.5;
        DOM.dangerOverlay.classList.remove('critical');
        AppState.alertaPeligroActiva = false;
      } else {
        DOM.inactivityBar.className = 'meter-bar';
        DOM.dangerOverlay.style.opacity = 0;
        DOM.dangerOverlay.classList.remove('critical');
        AppState.alertaPeligroActiva = false;
      }

      // Condición de borrado punitivo (Game Over)
      if (restante <= 0.05 && DOM.writingArea.value.trim().length > 0) {
        ejecutarBorradoPunitivo();
        return;
      }
    }

    AppState.animFrameId = requestAnimationFrame(step);
  };

  AppState.animFrameId = requestAnimationFrame(step);
}

export function ejecutarBorradoPunitivo() {
  AppState.estadoJuego = 'BORRADO';
  DOM.dangerOverlay.style.opacity = 0.9;
  DOM.editorWrapper.classList.add('shake');

  setTimeout(() => {
    DOM.writingArea.value = '';
    DOM.editorWrapper.classList.remove('shake');
    DOM.dangerOverlay.style.opacity = 0;
    DOM.dangerOverlay.classList.remove('critical');
    DOM.modalGameOver.style.display = 'flex';
  }, 400);
}
