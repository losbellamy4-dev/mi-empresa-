"""Calendario de 30 días del pack de PSICÓLOGOS (plantilla #11) · Día 22, 2026-11-30.

Especificación: ../../investigacion/17_ESPEC_PACK_PSICOLOGOS.md (§4, mezcla propuesta:
psicoeducación 10, confianza 8, cercanía 6, llamada a la acción 3, fechas 3).
Reutiliza la maquetación de ../calendario/calendario.py (mismo HTML imprimible A4 horizontal).

Reglas que el script COMPRUEBA (deontología, arts. 32, 45, 51 y 54 del Código Deontológico):
  · ninguna idea pide testimonios ni casos de pacientes;
  · ningún verbo de resultado ni promesa ("cura", "garantiza", "elimina", "en X sesiones"…);
  · nada de urgencia artificial ("últimas plazas");
  · ni la misma plantilla ni el mismo objetivo dos días seguidos.
Son ideas de publicación, no contenido clínico. 🔴 Un adulto/psicólogo colegiado revisa antes de vender.

Uso: python3 calendario_psicologos.py → calendario_psi_es.html, calendario_psi_en.html, calendario_psi.csv
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "calendario"))
import calendario as C  # noqa: E402

PLANTILLAS = {
    1: ("Preséntate", "Meet Your Therapist"),
    2: ("Carrusel de psicoeducación", "Psychoeducation Carousel"),
    3: ("Frase o reflexión", "Reflection Quote"),
    4: ("Mito vs. realidad", "Myth vs. Fact"),
    5: ("Preguntas frecuentes", "Practice FAQ"),
    6: ("Días de salud mental", "Awareness Days"),
    7: ("Ejercicio de bienestar", "Wellbeing Exercise"),
    8: ("Disponibilidad y cita", "Availability & Booking"),
    9: ("Modalidades", "Services Overview"),
    10: ("Portadas de destacadas", "Highlight Covers"),
}

OBJ = {
    "valor": ("Psicoeducación", "Psychoeducation"),
    "confianza": ("Confianza", "Trust"),
    "cercania": ("Cercanía", "Personal"),
    "accion": ("Llamada a la acción", "Call to action"),
    "fechas": ("Fechas", "Dates"),
}
MEZCLA_OBJETIVO = {"valor": 10, "confianza": 8, "cercania": 6, "accion": 3, "fechas": 3}

# (día, plantilla, formato, objetivo, idea ES, idea EN)
DIAS = [
    (1, 10, "story", "confianza", "Ordena tu perfil: crea las destacadas Sobre mí, Consulta, FAQ y Contacto.",
     "Set up your profile: create the About, Sessions, FAQ and Contact highlights."),
    (2, 1, "post", "cercania", "Preséntate: tu nombre, tu titulación, tu nº de colegiado/a y con quién trabajas.",
     "Introduce yourself: your name, your license or credentials and who you work with."),
    (3, 2, "carrusel", "valor", "Carrusel: qué es la ansiedad y en qué se diferencia del estrés (información general).",
     "Carousel: what anxiety is and how it differs from stress (general information)."),
    (4, 5, "post", "confianza", "FAQ: cómo es una primera sesión contigo, paso a paso.",
     "FAQ: what a first session with you looks like, step by step."),
    (5, 4, "post", "valor", "Mito vs. realidad: «ir a terapia es solo para problemas graves».",
     "Myth vs. fact: 'therapy is only for serious problems'."),
    (6, 3, "post", "cercania", "Una frase que te acompaña en tu trabajo y por qué la elegiste.",
     "A quote that guides your work and why you chose it."),
    (7, 7, "post", "valor", "Ejercicio de 1 minuto: respiración pausada, con el aviso de que no es tratamiento.",
     "One-minute exercise: slow breathing, with the note that it is not treatment."),
    (8, 8, "story", "accion", "Stories: tus horarios de esta semana y el enlace para pedir cita.",
     "Stories: your hours this week and the booking link."),
    (9, 2, "carrusel", "valor", "Carrusel: 5 señales para pedir ayuda profesional, cerrando con «esto no sustituye a una consulta».",
     "Carousel: 5 signs it may help to talk to a professional, ending with 'this does not replace a consultation'."),
    (10, 6, "post", "fechas", "Busca la próxima fecha oficial de salud mental del mes y prepárala con la plantilla.",
     "Find the next official mental health awareness date this month and prepare it with the template."),
    (11, 9, "post", "confianza", "Modalidades: qué ofreces (individual, pareja, online) y en qué idiomas.",
     "Services: what you offer (individual, couples, online) and in which languages."),
    (12, 4, "post", "valor", "Mito vs. realidad: «el psicólogo te dice lo que tienes que hacer».",
     "Myth vs. fact: 'a therapist tells you what to do'."),
    (13, 1, "post", "cercania", "Tu formación: dónde estudiaste y en qué te sigues formando.",
     "Your training: where you studied and what you are learning now."),
    (14, 7, "post", "valor", "Ejercicio general: anotar tres cosas que has notado hoy (no es tratamiento).",
     "General exercise: write down three things you noticed today (not treatment)."),
    (15, 5, "post", "confianza", "FAQ: tus honorarios y la duración de la sesión, claros y antes de la cita.",
     "FAQ: your fees and session length, stated clearly before booking."),
    (16, 2, "carrusel", "valor", "Carrusel: higiene del sueño, 5 hábitos generales con fuentes fiables.",
     "Carousel: sleep hygiene, 5 general habits with reliable sources."),
    (17, 8, "story", "accion", "Stories: huecos libres de la semana que viene, sin prisas ni cuenta atrás.",
     "Stories: open slots next week, without countdowns or pressure."),
    (18, 3, "post", "cercania", "Una reflexión propia sobre el autocuidado del profesional.",
     "A personal reflection on self-care for professionals."),
    (19, 4, "post", "valor", "Mito vs. realidad: «la terapia online no funciona igual» (explica qué dice la evidencia, sin prometer).",
     "Myth vs. fact: 'online therapy is not real therapy' (share what research says, without promises)."),
    (20, 6, "post", "fechas", "Segunda fecha del mes (o una propia: aniversario de tu consulta).",
     "Second date of the month (or your own: your practice's anniversary)."),
    (21, 1, "post", "confianza", "Cómo trabajas: tu enfoque explicado con palabras sencillas.",
     "How you work: your approach explained in plain words."),
    (22, 7, "post", "valor", "Ejercicio general: una pausa para estirarse entre tareas (no es tratamiento).",
     "General exercise: a stretch break between tasks (not treatment)."),
    (23, 3, "post", "cercania", "Un libro que recomiendas a colegas o al público general, y por qué.",
     "A book you recommend to colleagues or the public, and why."),
    (24, 5, "story", "confianza", "FAQ en stories: ¿online o presencial? ¿qué pasa si tengo que cancelar?",
     "FAQ stories: online or in person? what if I need to cancel?"),
    (25, 2, "carrusel", "valor", "Carrusel: cómo acompañar a alguien que lo está pasando mal (pautas generales).",
     "Carousel: how to support someone who is struggling (general guidance)."),
    (26, 8, "story", "accion", "Stories: recuerda cómo pedir cita y dónde está tu enlace.",
     "Stories: a reminder of how to book and where your link is."),
    (27, 10, "story", "confianza", "Repasa tus destacadas: añade la FAQ y los recursos nuevos del mes.",
     "Refresh your highlights: add this month's FAQ and new resources."),
    (28, 6, "post", "fechas", "Prepara ya la fecha oficial del mes que viene.",
     "Get next month's official awareness date ready now."),
    (29, 1, "post", "cercania", "Tu espacio de trabajo: una foto de la consulta o de tu rincón online (sin pacientes).",
     "Your workspace: a photo of your office or online setup (no clients in it)."),
    (30, 5, "post", "confianza", "FAQ resumen: las preguntas que más te han hecho este mes, con respuestas generales.",
     "FAQ recap: the questions you were asked most this month, with general answers."),
]

TEXTOS = {
    "es": {"titulo": "Calendario de 30 días — qué publicar cada día con tu pack de psicología",
           "sub": "Cada día indica la plantilla del pack que toca. Los textos son ideas: adáptalos a tu enfoque y revisa que cumplen tu código deontológico.",
           "dia": "Día", "plantilla": "Plantilla", "formato": "Formato", "obj": "Objetivo", "idea": "Idea",
           "pie": "Ideas de publicación, no contenido clínico ni asesoramiento. Sin testimonios de pacientes ni promesas de "
                  "resultados (Código Deontológico del Psicólogo, arts. 32, 45 y 51). Si estás en crisis, llama al 024 o al 112.",
           "resumen": "Mezcla del mes"},
    "en": {"titulo": "30-Day Posting Calendar — what to post each day with your therapist pack",
           "sub": "Each day tells you which template from the pack to use. Captions are ideas: adapt them to your approach and check them against your professional code of ethics.",
           "dia": "Day", "plantilla": "Template", "formato": "Format", "obj": "Goal", "idea": "Idea",
           "pie": "Posting ideas, not clinical content or professional advice. No client testimonials or promised outcomes. "
                  "Follow your licensing board's advertising rules. If you are in crisis, contact your local emergency number.",
           "resumen": "This month's mix"},
}

PALETA = {"valor": "#5f7d6a", "confianza": "#4f5d7a", "cercania": "#a8674f", "accion": "#555", "fechas": "#7a6a9a"}

# Palabras prohibidas en las ideas (promesas, testimonios, urgencia). Se buscan como palabra entera.
PROHIBIDAS = {
    "es": ["cura", "curar", "garantiza", "garantizado", "elimina", "eliminar", "testimonio", "testimonios",
           "opinión de un paciente", "últimas plazas", "resultados", "sesiones para", "en \\d+ sesiones", "milagro"],
    "en": ["cure", "cures", "guarantee", "guaranteed", "eliminate", "testimonial", "testimonials", "review",
           "last spots", "results", "in \\d+ sessions", "miracle", "fix your"],
}


def validar():
    assert [d[0] for d in DIAS] == list(range(1, 31)), "faltan días"
    assert {d[1] for d in DIAS} == set(PLANTILLAS), "hay plantillas sin usar"
    for a, b in zip(DIAS, DIAS[1:]):
        assert a[1] != b[1], f"plantilla repetida en días {a[0]}–{b[0]}"
        assert a[3] != b[3], f"objetivo repetido en días {a[0]}–{b[0]}"
    mezcla = {k: sum(1 for d in DIAS if d[3] == k) for k in OBJ}
    assert mezcla == MEZCLA_OBJETIVO, mezcla
    for d in DIAS:
        for lang, txt in (("es", d[4]), ("en", d[5])):
            for w in PROHIBIDAS[lang]:
                assert not re.search(rf"\b{w}\b", txt, re.I), f"día {d[0]} ({lang}): palabra prohibida «{w}»"
    return mezcla


def main():
    mezcla = validar()
    for nombre, valor in (("PLANTILLAS", PLANTILLAS), ("OBJ", OBJ), ("DIAS", DIAS),
                          ("TEXTOS", TEXTOS), ("PALETA", PALETA)):
        setattr(C, nombre, valor)  # html_cal lee estas variables globales del módulo
    out = Path(__file__).parent
    for lang in ("es", "en"):
        (out / f"calendario_psi_{lang}.html").write_text(C.html_cal(lang, mezcla), encoding="utf-8")
    with open(out / "calendario_psi.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["dia", "plantilla", "plantilla_es", "plantilla_en", "formato", "objetivo", "idea_es", "idea_en"])
        for dia, p, fmt, obj, ies, ien in DIAS:
            w.writerow([dia, p, PLANTILLAS[p][0], PLANTILLAS[p][1], fmt, obj, ies, ien])
    uso = {p: sum(1 for d in DIAS if d[1] == p) for p in PLANTILLAS}
    print("OK calendario psicólogos. Mezcla:", mezcla, "| usos por plantilla:", uso)


if __name__ == "__main__":
    main()
