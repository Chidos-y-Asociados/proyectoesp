/**
 * ==============================================================================
 * Escribe si puedes — Caché de Elementos del DOM
 * Referencias centralizadas a los nodos HTML de la interfaz
 * ==============================================================================
 */

export const DOM = {
  // Área de escritura y lienzo
  writingArea: document.getElementById('writingArea'),
  editorWrapper: document.getElementById('editorWrapper'),
  dangerOverlay: document.getElementById('dangerOverlay'),
  inactivityBar: document.getElementById('inactivityBar'),
  secondsLeftDisplay: document.getElementById('secondsLeftDisplay'),
  aiStatusBadge: document.getElementById('aiStatusBadge'),
  aiWarningToast: document.getElementById('aiWarningToast'),

  // Tarjeta de Tema Sugerido
  topicCard: document.getElementById('topicCard'),
  topicText: document.getElementById('topicText'),
  btnOtroTema: document.getElementById('btnOtroTema'),

  // HUD superior y estadísticas
  pomoPhaseLabel: document.getElementById('pomoPhaseLabel'),
  pomoTimer: document.getElementById('pomoTimer'),
  levelNameDisplay: document.getElementById('levelNameDisplay'),
  btnOpenLevelModal: document.getElementById('btnOpenLevelModal'),
  wpmCounter: document.getElementById('wpmCounter'),
  wordsCounter: document.getElementById('wordsCounter'),
  goalPercentage: document.getElementById('goalPercentage'),
  goalProgressBar: document.getElementById('goalProgressBar'),
  btnFinalizarSesion: document.getElementById('btnFinalizarSesion'),
  btnDescargarTexto: document.getElementById('btnDescargarTexto'),
  btnTema: document.getElementById('btnTema'),
  themeNameDisplay: document.getElementById('themeNameDisplay'),

  // Modal Selector de Nivel
  modalNivel: document.getElementById('modalNivel'),
  levelsGridContainer: document.getElementById('levelsGridContainer'),
  btnCloseLevelModal: document.getElementById('btnCloseLevelModal'),

  // Modal Game Over (Borrado Punitivo)
  modalGameOver: document.getElementById('modalGameOver'),
  btnReiniciarNivel: document.getElementById('btnReiniciarNivel'),

  // Modal Descanso Pomodoro
  modalDescanso: document.getElementById('modalDescanso'),
  breakTimerDisplay: document.getElementById('breakTimerDisplay'),
  btnContinuarSiguienteCiclo: document.getElementById('btnContinuarSiguienteCiclo'),

  // Modal Boleta de Calificación Final
  modalCalificacion: document.getElementById('modalCalificacion'),
  summaryRank: document.getElementById('summaryRank'),
  starsDisplay: document.getElementById('starsDisplay'),
  finalScoreVal: document.getElementById('finalScoreVal'),
  finalWpm: document.getElementById('finalWpm'),
  finalValidWords: document.getElementById('finalValidWords'),
  finalGarbageWords: document.getElementById('finalGarbageWords'),
  finalCloseCalls: document.getElementById('finalCloseCalls'),
  finalTimeSpent: document.getElementById('finalTimeSpent'),
  aiReviewText: document.getElementById('aiReviewText'),

  // Sección de Corrección de Estilo
  styleReviewCard: document.getElementById('styleReviewCard'),
  styleReviewStatus: document.getElementById('styleReviewStatus'),
  styleSuggestionsList: document.getElementById('styleSuggestionsList'),
  styleFallbackMsg: document.getElementById('styleFallbackMsg'),

  // Acciones finales
  btnCerrarReporte: document.getElementById('btnCerrarReporte'),
  btnDescargarDesdeReporte: document.getElementById('btnDescargarDesdeReporte'),
};
