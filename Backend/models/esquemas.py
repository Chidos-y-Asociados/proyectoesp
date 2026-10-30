"""
==============================================================================
🧩 Modelos de Datos Inmutables y Catálogos del Sistema
Estructuras basadas en NamedTuple y tuplas inmutables
==============================================================================
"""

from typing import NamedTuple

class NivelConfig(NamedTuple):
    id: int
    nombre: str
    descripcion: str
    tolerancia_inactividad_seg: float  # Segundos antes de borrar el texto
    meta_palabras: int                 # Meta para superar el nivel
    tiempo_pomodoro_min: int           # Duración del bloque de concentración
    tiempo_descanso_min: int           # Duración de la pausa segura


class TemaSugerido(NamedTuple):
    nivel_id: int
    texto: str
    categoria: str


class SugerenciaEstilo(NamedTuple):
    original: str
    sugerencia: str
    motivo: str


# Configuración inmutable de los 3 niveles del juego
CONFIGURACION_NIVELES: tuple[NivelConfig, ...] = (
    NivelConfig(
        id=1,
        nombre="Calentamiento y Soltura",
        descripcion="Para romper el hielo. Tolerancia amplia para pensar tus ideas sin presión extrema.",
        tolerancia_inactividad_seg=7.5,
        meta_palabras=75,
        tiempo_pomodoro_min=5,
        tiempo_descanso_min=2
    ),
    NivelConfig(
        id=2,
        nombre="Enfoque y Fluidez",
        descripcion="Ritmo constante de escritura. La vacilación empieza a costar caro.",
        tolerancia_inactividad_seg=4.5,
        meta_palabras=150,
        tiempo_pomodoro_min=10,
        tiempo_descanso_min=3
    ),
    NivelConfig(
        id=3,
        nombre="Modo Máximo Desafío",
        descripcion="Escritura en trance creativo puro. Detenerte más de 2.5 segundos destruirá tu avance.",
        tolerancia_inactividad_seg=2.5,
        meta_palabras=250,
        tiempo_pomodoro_min=15,
        tiempo_descanso_min=5
    ),
)


# Catálogo inmutable de 18 temas predefinidos para respaldo (fallback cuando Ollama no responde)
TEMAS_PREDEFINIDOS: tuple[TemaSugerido, ...] = (
    # Nivel 1: Cotidiano, memorias y percepciones inmediatas
    TemaSugerido(1, "Describe con sumo detalle el primer sonido que escuchaste al despertar esta mañana y qué recuerdo involuntario trajo a tu mente.", "Cotidiano"),
    TemaSugerido(1, "Escribe sobre una taza de café o té olvidada sobre la mesa y lo que sucedió a su alrededor mientras se enfriaba.", "Cotidiano"),
    TemaSugerido(1, "Narra la caminata más breve que hiciste esta semana y un objeto aparentemente insignificante que llamó tu atención en el camino.", "Cotidiano"),
    TemaSugerido(1, "Describe la vista desde tu ventana en un día nublado y la atmósfera emocional que percibes en la calle vacía.", "Cotidiano"),
    TemaSugerido(1, "Escribe sobre un aroma familiar que de repente percibiste en un lugar inesperado y a qué momento de tu vida te transportó.", "Cotidiano"),
    TemaSugerido(1, "Relata una pequeña conversación curiosa que escuchaste sin querer en el transporte público o en una fila.", "Cotidiano"),

    # Nivel 2: Personaje curioso o situación con misterio/conflicto
    TemaSugerido(2, "Un relojero veterano descubre que uno de los relojes antiguos de su taller comienza a marcar los minutos hacia atrás cada medianoche.", "Situación"),
    TemaSugerido(2, "Dos desconocidos quedan atrapados en un elevador antiguo y uno de ellos sostiene una carta sellada que no se atreve a abrir.", "Personaje"),
    TemaSugerido(2, "Un fotógrafo urbano revisa sus fotos del día y nota a la misma persona misteriosa en el fondo de todas las tomas.", "Situación"),
    TemaSugerido(2, "Una joven encuentra una llave de bronce dentro de un libro usado con una nota manuscrita que dice: 'úsala antes del anochecer'.", "Personaje"),
    TemaSugerido(2, "Un cocinero recibe un pedido anónimo para preparar la comida favorita de alguien a quien no ve desde hace diez años.", "Situación"),
    TemaSugerido(2, "Un viajero pierde el último tren en una estación rural y entabla una extraña charla con el encargado del faro vecino.", "Personaje"),

    # Nivel 3: Abstracto, filosófico o poético
    TemaSugerido(3, "Si los recuerdos tuvieran peso físico y se acumularan en una habitación cerrada, ¿cómo se sentiría entrar después de veinte años?", "Abstracto"),
    TemaSugerido(3, "Explora la paradoja del silencio absoluto: ¿es la ausencia total de sonido o la presencia ensordecedora de los propios pensamientos?", "Abstracto"),
    TemaSugerido(3, "El tiempo decide detenerse solo para ti durante un parpadeo prolongado. Describe la textura y el color de ese segundo congelado.", "Abstracto"),
    TemaSugerido(3, "Reflexiona sobre los caminos no elegidos y cómo las versiones invisibles de nosotros mismos habitan en las decisiones que descartamos.", "Filosófico"),
    TemaSugerido(3, "Imagina que las palabras olvidadas por la humanidad flotan en el aire como partículas de polvo esperando ser pronunciadas una última vez.", "Poético"),
    TemaSugerido(3, "Describe la arquitectura de una ciudad construida enteramente de reflejos, ecos del pasado y sombras que cobran vida propia.", "Abstracto"),
)
