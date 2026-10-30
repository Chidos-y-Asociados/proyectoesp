/**
 * ==============================================================================
 * Escribe si puedes — Motor Pomodoro (Escritura y Descanso Seguro)
 * Control de intervalos de concentración y pausas protegidas
 * ==============================================================================
 */

import { AppState } from '../state.js';
import { DOM } from '../dom.js';

let pomoIntervalId = null;

export function iniciarTemporizadorPomodoro() {
  if (pomoIntervalId) clearInterval(pomoIntervalId);

  pomoIntervalId = setInterval(() => {
    if (AppState.estadoJuego === 'ESCRIBIENDO' || AppState.fasePomodoro === 'DESCANSO') {
      AppState.pomodoroSegundosRestantes--;

      if (AppState.fasePomodoro === 'ESCRITURA') {
        actualizarDisplayPomodoro();
        if (AppState.pomodoroSegundosRestantes <= 0) {
          transicionarADescansoPomodoro();
        }
      } else if (AppState.fasePomodoro === 'DESCANSO') {
        actualizarDisplayDescanso();
        if (AppState.pomodoroSegundosRestantes <= 0) {
          transicionarAEscrituraPomodoro();
        }
      }
    }
  }, 1000);
}

export function actualizarDisplayPomodoro() {
  const min = Math.floor(AppState.pomodoroSegundosRestantes / 60);
  const seg = AppState.pomodoroSegundosRestantes % 60;
  DOM.pomoTimer.textContent = `${min.toString().padStart(2, '0')}:${seg.toString().padStart(2, '0')}`;
}

export function actualizarDisplayDescanso() {
  const min = Math.floor(AppState.pomodoroSegundosRestantes / 60);
  const seg = AppState.pomodoroSegundosRestantes % 60;
  DOM.breakTimerDisplay.textContent = `${min.toString().padStart(2, '0')}:${seg.toString().padStart(2, '0')}`;
}

export function transicionarADescansoPomodoro() {
  AppState.pomodoroCompletado = true;
  AppState.fasePomodoro = 'DESCANSO';
  AppState.pomodoroSegundosRestantes = AppState.nivelSeleccionado.descanso_min * 60;
  DOM.pomoPhaseLabel.textContent = "Pausa de Descanso Seguro";
  DOM.dangerOverlay.style.opacity = 0;
  DOM.dangerOverlay.classList.remove('critical');
  DOM.modalDescanso.style.display = 'flex';
  actualizarDisplayDescanso();
}

export function transicionarAEscrituraPomodoro() {
  AppState.fasePomodoro = 'ESCRITURA';
  AppState.pomodoroSegundosRestantes = AppState.nivelSeleccionado.pomodoro_min * 60;
  DOM.pomoPhaseLabel.textContent = "Fase de Escritura Activa";
  DOM.modalDescanso.style.display = 'none';
  AppState.ultimaPulsacionMs = performance.now();
  actualizarDisplayPomodoro();
  DOM.writingArea.focus();
}
