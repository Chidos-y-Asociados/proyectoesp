/**
 * ==============================================================================
 * Escribe si puedes — Configuraciones y Constantes del Frontend
 * Temas visuales y catálogo de respaldo en caso de desconexión
 * ==============================================================================
 */

export const TEMAS = [
  { id: 'olivetti', nombre: 'Olivetti' },
  { id: 'tinta', nombre: 'Tinta azul' },
  { id: 'royal', nombre: 'Hierro' },
  { id: 'burdeos', nombre: 'Vino' },
  { id: 'escritorio', nombre: 'Claro' },
  { id: 'cafe', nombre: 'Café' },
];

export const NIVELES_FALLBACK = [
  {
    id: 1,
    nombre: "Calentamiento y Soltura",
    descripcion: "Tolerancia flexible.",
    tolerancia_seg: 7.5,
    meta_palabras: 75,
    pomodoro_min: 5,
    descanso_min: 2
  },
  {
    id: 2,
    nombre: "Enfoque y Fluidez",
    descripcion: "Ritmo constante.",
    tolerancia_seg: 4.5,
    meta_palabras: 150,
    pomodoro_min: 10,
    descanso_min: 3
  },
  {
    id: 3,
    nombre: "Modo Máximo Desafío",
    descripcion: "Escritura al límite.",
    tolerancia_seg: 2.5,
    meta_palabras: 250,
    pomodoro_min: 15,
    descanso_min: 5
  }
];

export const TEMAS_FALLBACK = [
  "Describe con sumo detalle el primer objeto que viste al despertar y un recuerdo asociado.",
  "Un personaje encuentra una llave antigua en el bolsillo de un abrigo que no es suyo.",
  "Si los recuerdos tuvieran peso y textura física, ¿cómo se sentiría entrar a una casa abandonada?"
];
