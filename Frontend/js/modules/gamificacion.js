/**
 * ==============================================================================
 * Escribe si puedes — Gamificación, Evaluación y Exportación
 * Calificación final, cálculo de estrellas, reporte literario y descarga .txt
 * ==============================================================================
 */

import { AppState } from '../state.js';
import { DOM } from '../dom.js';
import { solicitarCalificacionFinalAPI } from '../api.js';
import { solicitarCorreccionEstilo } from './estilo.js';
import { actualizarVisibilidadTarjetaTema } from './temas.js';

export function reiniciarEstadoSesion() {
  AppState.estadoJuego = 'EN_ESPERA';
  AppState.tiempoInicioSesion = null;
  AppState.ultimaPulsacionMs = performance.now();
  AppState.palabrasValidas = 0;
  AppState.palabrasBasura = 0;
  AppState.pausasAlLimite = 0;
  AppState.finalizando = false;
  AppState.coherenteIA = true;
  AppState.pomodoroCompletado = false;

  DOM.writingArea.value = '';
  DOM.wpmCounter.textContent = '0';
  DOM.goalProgressBar.style.width = '0%';
  DOM.goalPercentage.textContent = '0% completado';
  DOM.dangerOverlay.style.opacity = 0;
  DOM.dangerOverlay.classList.remove('critical');
  DOM.inactivityBar.className = 'meter-bar';
  DOM.inactivityBar.style.width = '100%';
  DOM.btnDescargarTexto.disabled = true;
  DOM.btnFinalizarSesion.disabled = false;
  DOM.aiWarningToast.style.display = 'none';

  actualizarVisibilidadTarjetaTema();
}

export function descargarTexto() {
  const texto = DOM.writingArea.value;
  if (!texto.trim()) return;

  const nivelId = AppState.nivelSeleccionado ? AppState.nivelSeleccionado.id : 1;
  const blob = new Blob([texto], { type: 'text/plain;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `escribe_si_puedes_nivel_${nivelId}_${Date.now()}.txt`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

export async function mostrarReporteCalificacion() {
  const textoEscrito = DOM.writingArea.value;

  // 1. Iniciar inmediatamente la consulta de corrección de estilo en paralelo
  solicitarCorreccionEstilo(textoEscrito);

  // 2. Obtener la calificación matemática y reseña literaria
  const tiempoSegundos = AppState.tiempoInicioSesion
    ? (Date.now() - AppState.tiempoInicioSesion) / 1000
    : 1;

  const evaluacion = await solicitarCalificacionFinalAPI({
    palabras_validas: AppState.palabrasValidas,
    palabras_basura: AppState.palabrasBasura,
    pausas_al_limite: AppState.pausasAlLimite,
    tiempo_segundos: tiempoSegundos,
    nivel_id: AppState.nivelSeleccionado.id,
    texto: textoEscrito,
    coherente_ia: AppState.coherenteIA,
    pomodoro_completado: AppState.pomodoroCompletado
  });

  DOM.summaryRank.textContent = evaluacion.rango;
  DOM.starsDisplay.textContent = '★'.repeat(evaluacion.estrellas) + '☆'.repeat(5 - evaluacion.estrellas);
  DOM.finalScoreVal.textContent = `${evaluacion.puntaje_total} / 100`;
  DOM.finalWpm.textContent = `${evaluacion.wpm} WPM`;
  DOM.finalValidWords.textContent = `${evaluacion.palabras_validas} palabras`;
  DOM.finalGarbageWords.textContent = `${evaluacion.palabras_descartadas} palabras`;
  DOM.finalCloseCalls.textContent = `${evaluacion.pausas_criticas} al límite`;

  const min = Math.floor(evaluacion.tiempo_total_seg / 60);
  const seg = Math.round(evaluacion.tiempo_total_seg % 60);
  DOM.finalTimeSpent.textContent = `${min}m ${seg}s`;

  DOM.aiReviewText.textContent = evaluacion.resena_ia?.comentario || 'El mentor de IA no está disponible en este momento.';

  DOM.modalCalificacion.style.display = 'flex';
}
