/**
 * ==============================================================================
 * Escribe si puedes — Estado Global de la Aplicación
 * Máquina de estados, temporizadores y métricas acumuladas
 * ==============================================================================
 */

export const AppState = {
  niveles: [],
  nivelSeleccionado: null,
  fasePomodoro: 'ESCRITURA', // 'ESCRITURA' | 'DESCANSO'
  estadoJuego: 'EN_ESPERA',   // 'EN_ESPERA' | 'ESCRIBIENDO' | 'DESCANSO' | 'BORRADO' | 'COMPLETADO'

  // Tiempos y Medición
  tiempoInicioSesion: null,
  ultimaPulsacionMs: null,
  tiempoTranscurridoSeg: 0,
  pomodoroSegundosRestantes: 300,

  // Métricas acumuladas
  palabrasValidas: 0,
  palabrasBasura: 0,
  pausasAlLimite: 0,
  alertaPeligroActiva: false,
  finalizando: false,
  coherenteIA: true,
  pomodoroCompletado: false,

  // Temas sugeridos y corrección de estilo
  temaActual: '',
  cargandoTema: false,

  // Loop requestAnimationFrame y temporizadores
  animFrameId: null,
  debounceTimer: null,
  toastPegadoTimer: null,
};
