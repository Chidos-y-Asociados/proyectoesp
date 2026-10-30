/**
 * ==============================================================================
 * Escribe si puedes — Orquestador Principal del Frontend (Vanilla JavaScript)
 * Coordinación de eventos, ciclo de vida, debounce y enlace de módulos
 * ==============================================================================
 */

import { AppState } from './state.js';
import { DOM } from './dom.js';
import { solicitarValidacionIAAPI } from './api.js';
import { cargarTemaGuardado, siguienteTema } from './modules/temas_color.js';
import { solicitarTemaSugerido, actualizarVisibilidadTarjetaTema } from './modules/temas.js';
import { inicializarNiveles } from './modules/niveles.js';
import { iniciarLoopInactividad } from './modules/inactividad.js';
import { iniciarTemporizadorPomodoro, transicionarAEscrituraPomodoro } from './modules/pomodoro.js';
import {
  reiniciarEstadoSesion,
  descargarTexto,
  mostrarReporteCalificacion
} from './modules/gamificacion.js';

function onUsuarioEscribe() {
  const ahora = performance.now();

  if (AppState.estadoJuego === 'EN_ESPERA') {
    AppState.estadoJuego = 'ESCRIBIENDO';
    AppState.tiempoInicioSesion = Date.now();
  }

  AppState.ultimaPulsacionMs = ahora;
  actualizarVisibilidadTarjetaTema();

  // Debounce para consultar a la API de Flask
  clearTimeout(AppState.debounceTimer);
  AppState.debounceTimer = setTimeout(async () => {
    const texto = DOM.writingArea.value;
    const nivelId = AppState.nivelSeleccionado ? AppState.nivelSeleccionado.id : 1;
    const resultado = await solicitarValidacionIAAPI(texto, nivelId);

    AppState.palabrasValidas = resultado.palabras_validas;
    AppState.palabrasBasura = resultado.palabras_basura;

    if (resultado.coherencia_ia && resultado.coherencia_ia.fuente === 'ollama') {
      AppState.coherenciaIA = resultado.coherencia_ia.coherente;
    }

    // Actualizar Contador HUD
    const meta = AppState.nivelSeleccionado ? AppState.nivelSeleccionado.meta_palabras : 75;
    DOM.wordsCounter.textContent = `${AppState.palabrasValidas} / ${meta}`;

    const porcentaje = Math.min(Math.round((AppState.palabrasValidas / meta) * 100), 100);
    DOM.goalPercentage.textContent = `${porcentaje}% completado`;
    DOM.goalProgressBar.style.width = `${porcentaje}%`;

    if (AppState.palabrasValidas >= meta && AppState.estadoJuego === 'ESCRIBIENDO' && !AppState.finalizando) {
      AppState.estadoJuego = 'COMPLETADO';
      AppState.finalizando = true;
      DOM.dangerOverlay.style.opacity = 0;
      DOM.dangerOverlay.classList.remove('critical');
      DOM.btnFinalizarSesion.disabled = true;
      mostrarReporteCalificacion();
    }

    // Velocidad WPM en tiempo real
    if (AppState.tiempoInicioSesion) {
      const minutos = Math.max((Date.now() - AppState.tiempoInicioSesion) / 60000, 0.05);
      const wpm = Math.round(AppState.palabrasValidas / minutos);
      DOM.wpmCounter.textContent = wpm;
    }

    // Feedback de la Asistencia IA
    if (resultado.alerta) {
      DOM.aiStatusBadge.className = 'ai-badge ai-warn';
      DOM.aiStatusBadge.textContent = 'Asistencia IA: texto sospechoso';
      DOM.aiWarningToast.textContent = `${resultado.alerta}`;
      DOM.aiWarningToast.style.display = 'block';
    } else if (resultado.coherencia_ia && resultado.coherencia_ia.fuente === 'ollama') {
      DOM.aiStatusBadge.className = 'ai-badge ai-ok';
      DOM.aiStatusBadge.textContent = 'Asistencia IA: coherencia verificada';
      DOM.aiWarningToast.style.display = 'none';
    } else {
      DOM.aiStatusBadge.className = 'ai-badge';
      DOM.aiStatusBadge.textContent = 'Asistencia IA: esperando más texto';
      DOM.aiWarningToast.style.display = 'none';
    }

    DOM.btnDescargarTexto.disabled = AppState.palabrasValidas === 0;
  }, 2000);
}

function inicializarEventos() {
  // Evento principal de escritura
  DOM.writingArea.addEventListener('input', onUsuarioEscribe);

  // Anti-trampa: no se permite pegar ni arrastrar texto
  DOM.writingArea.addEventListener('paste', (e) => {
    e.preventDefault();
    DOM.aiWarningToast.textContent = 'Pegar texto no está permitido: la práctica es escribir, no copiar.';
    DOM.aiWarningToast.style.display = 'block';
    clearTimeout(AppState.toastPegadoTimer);
    AppState.toastPegadoTimer = setTimeout(() => {
      DOM.aiWarningToast.style.display = 'none';
    }, 2500);
  });

  DOM.writingArea.addEventListener('drop', (e) => {
    e.preventDefault();
  });

  // Botón "Otro tema" para ideas disparadoras
  if (DOM.btnOtroTema) {
    DOM.btnOtroTema.addEventListener('click', (e) => {
      e.stopPropagation();
      solicitarTemaSugerido(true);
    });
  }

  // Modal de Selector de Nivel
  DOM.btnOpenLevelModal.addEventListener('click', () => {
    DOM.modalNivel.style.display = 'flex';
  });

  DOM.btnCloseLevelModal.addEventListener('click', () => {
    DOM.modalNivel.style.display = 'none';
    DOM.writingArea.focus();
  });

  // Game Over
  DOM.btnReiniciarNivel.addEventListener('click', () => {
    DOM.modalGameOver.style.display = 'none';
    reiniciarEstadoSesion();
    solicitarTemaSugerido();
    DOM.writingArea.focus();
  });

  // Pausa Pomodoro
  DOM.btnContinuarSiguienteCiclo.addEventListener('click', () => {
    transicionarAEscrituraPomodoro();
  });

  // Finalizar y Calificar
  DOM.btnFinalizarSesion.addEventListener('click', () => {
    if (AppState.finalizando) return;
    AppState.finalizando = true;
    AppState.estadoJuego = 'COMPLETADO';
    DOM.btnFinalizarSesion.disabled = true;
    DOM.dangerOverlay.style.opacity = 0;
    DOM.dangerOverlay.classList.remove('critical');
    mostrarReporteCalificacion();
  });

  DOM.btnCerrarReporte.addEventListener('click', () => {
    DOM.modalCalificacion.style.display = 'none';
  });

  // Descarga de archivo
  DOM.btnDescargarTexto.addEventListener('click', descargarTexto);
  DOM.btnDescargarDesdeReporte.addEventListener('click', descargarTexto);

  // Cambio de tema cromático
  if (DOM.btnTema) {
    DOM.btnTema.addEventListener('click', () => {
      siguienteTema();
      DOM.writingArea.focus();
    });
  }
}

export async function init() {
  cargarTemaGuardado();
  await inicializarNiveles();
  iniciarLoopInactividad();
  iniciarTemporizadorPomodoro();
  inicializarEventos();
}

// Arrancar al cargar el documento
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  init();
}
