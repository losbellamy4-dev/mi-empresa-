#!/usr/bin/env python3
"""Maquetas SVG de referencia del pack de PSICÓLOGOS: plantillas #1–#10 · Días 23–24 (2026-12-04 y 12-06).

Especificación: ../../investigacion/17_ESPEC_PACK_PSICOLOGOS.md (§4 y §7.1: primero lo más distinto
de inmobiliarias). Reutiliza los ayudantes de ../maquetas/maquetas.py (foto, texto, logo, svg).

  #1 Preséntate / Meet your therapist ........ 4 diseños (A, B, C, D)
  #2 Carrusel de psicoeducación .............. 1 diseño de 7 diapositivas
  #4 Mito vs. realidad / Myth vs. fact ....... 2 diseños (A, B)
  #3 Frase (3) · #5 FAQ (2 post + 2 story) · #6 Días (3) · #7 Bienestar (2) · #8 Cita (2 story)
  #9 Modalidades (1) · #10 Destacadas (hoja de 12 iconos)  [Día 24]
  → 29 SVG por paleta e idioma × 3 paletas × ES/EN = 174 SVG (34 diseños por idioma contando 12 iconos)

Reglas que el script COMPRUEBA (si falla una, no genera nada):
  · ningún texto contiene palabras de promesa, testimonio o urgencia (misma lista que el calendario);
  · cada diseño de #1 lleva el hueco de "Nº de colegiado/a" (art. 51 del Código Deontológico);
  · la última diapositiva de #2 dice que no sustituye a una consulta, y lleva el pie de línea de crisis;
  · contraste de color: texto principal ≥ 4,5:1 y texto sobre el acento ≥ 3:1 (WCAG, texto grande).

Línea de crisis: redacción tomada de la página oficial del Ministerio de Sanidad
(https://www.sanidad.gob.es/linea024/home.htm): "024. Línea de atención a la conducta suicida",
gratuita, confidencial, 24 h; en emergencias vitales, 112.

Uso: python3 maquetas_psi.py → svg/*.svg + index.html. Solo librería estándar.
🔴 Un adulto (mejor un psicólogo colegiado) revisa los textos de ejemplo antes de vender.
"""
import re
import sys
from html import escape
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "maquetas"))
sys.path.insert(0, str(AQUI.parent / "calendario_psicologos"))
from maquetas import SERIF, SANS, POST, STORY, foto, texto, logo, svg  # noqa: E402
from calendario_psicologos import PROHIBIDAS  # noqa: E402

SVG_DIR = AQUI / "svg"

# Paletas propias del sector (spec §3): calma, lavanda, terracota.
PALETAS = {
    "calma": {"nombre": "Calma (salvia + arena)", "fondo": "#F5F1E8", "tinta": "#2E3B32",
              "acento": "#5E7D62", "suave": "#DDE5D8", "sobre_acento": "#FFFFFF"},
    "lavanda": {"nombre": "Lavanda (lavanda + gris cálido)", "fondo": "#F6F4F8", "tinta": "#3A3542",
                "acento": "#6F5F91", "suave": "#E4DEEE", "sobre_acento": "#FFFFFF"},
    "terracota": {"nombre": "Terracota (terracota + crema)", "fondo": "#FBF6EF", "tinta": "#3B2A24",
                  "acento": "#9E553D", "suave": "#EED9CC", "sobre_acento": "#FFFFFF"},
}

TXT = {
    "es": {
        "foto": "TU FOTO", "hola": "Hola, soy [Nombre]", "rol": "Psicóloga sanitaria",
        "col": "Nº col. [XXXX]", "reg": "Nº reg. sanitario [ ] (si aplica)",
        "acompano": ["Acompaño a adultos en", "[ansiedad, duelo, autoestima…]"],
        "sobre": [("Formación", "[Máster en Psicología General Sanitaria]"),
                  ("Modalidad", "[Presencial en (ciudad) y online]"),
                  ("Idiomas", "[español, inglés…]")],
        "cita": "Primera consulta: [información y honorarios en el enlace]",
        "hablamos": "Más información", "contacto": "[web] · [teléfono]",
        # #2 carrusel (ejemplo editable: higiene del sueño, consejos generales)
        "c_tema": "El descanso", "c_titulo": ["5 ideas sobre el sueño", "que conviene saber"],
        "c_ideas": [("Horario regular", "Acostarse y levantarse a horas parecidas, también el fin de semana."),
                    ("Luz de día", "Salir a la luz por la mañana ayuda a ordenar el reloj interno."),
                    ("Pantallas", "Bajar el brillo y dejar el móvil un rato antes de dormir."),
                    ("Cafeína", "Mejor evitarla por la tarde; su efecto dura varias horas."),
                    ("Si persiste", "Si el mal descanso dura semanas, coméntalo con un profesional.")],
        "c_desliza": "Desliza →", "c_cierre": ["¿Te ha sido útil?", "Guárdalo y compártelo"],
        "c_aviso": "Contenido informativo general. No sustituye a una consulta profesional.",
        "crisis": ["¿Pensamientos de suicidio? Llama al 024 (gratuito, 24 h).",
                   "Si hay una emergencia, llama al 112."],
        # #4 mito vs realidad
        "mito": "MITO", "realidad": "REALIDAD",
        "m_txt": "Ir al psicólogo es solo para problemas muy graves.",
        "r_txt": "Se puede consultar por muchos motivos: estrés, cambios vitales, dudas o malestar del día a día.",
        "m_pie": "¿Conocías este mito? Cuéntame en comentarios.",
        # #3 frase
        "q_txt": "Conócete a ti mismo.", "q_autor": "Inscripción del templo de Apolo en Delfos",
        "q_propia": "[Tu frase propia, en una o dos líneas]", "q_firma": "— [Nombre], psicóloga",
        # #5 FAQ (art. 54: honorarios claros)
        "f_tit": "Preguntas frecuentes", "f_sub": "sobre la consulta",
        "faq": [("¿Cómo es la primera sesión?", "Hablamos de lo que te trae y vemos si puedo ayudarte."),
                ("¿Online o presencial?", "[Ambas / solo online / solo presencial en (ciudad)]"),
                ("¿Cuánto dura?", "[50] minutos por sesión."),
                ("Honorarios", "[  ] € por sesión · [forma de pago]")],
        "f_hon": "Honorarios", "f_pregunta": "¿Tienes otra duda?", "f_escribe": "Escríbeme por mensaje privado",
        # #6 días de salud mental
        "d_fecha": "10 de octubre", "d_nombre": ["Día Mundial de la", "Salud Mental"],
        "d_txt": "Hoy es un buen día para hablar de cómo estamos.",
        "d_fecha_ed": "[Fecha]", "d_nombre_ed": ["[Nombre del día", "de concienciación]"],
        "d_txt_ed": "[Una frase sobre el tema del día]", "d_fuente": "Fecha oficial: [comprobar fuente]",
        # #7 ejercicio de bienestar
        "e_tit": "Pausa de 1 minuto", "e_sub": "Respiración tranquila",
        "e_pasos": ["Siéntate cómodo y apoya los pies.", "Inspira por la nariz contando hasta 4.",
                    "Suelta el aire despacio contando hasta 6.", "Repite unas cinco veces."],
        "e_aviso": "Ejercicio general de bienestar. No es un tratamiento.",
        # #8 disponibilidad (sin urgencia artificial)
        "h_tit": "Huecos libres", "h_sub": "esta semana",
        "h_dias": [("Lunes", "[17:00 · 18:00]"), ("Miércoles", "[10:00]"), ("Jueves", "[16:00 · 19:00]")],
        "h_reserva": "Reserva en el enlace", "h_online": "Presencial y online",
        "h_cuando": "¿Cuándo te viene bien?", "h_pide": "Pide información sin compromiso",
        # #9 modalidades
        "s_tit": "Cómo trabajo", "s_lista": [("Terapia individual", "Adultos · [edades]"),
                                             ("Terapia de pareja", "[si aplica]"),
                                             ("Online", "Videollamada segura"),
                                             ("Idiomas", "[español, inglés…]")],
        # #10 destacadas
        "dest_tit": "Portadas de destacadas",
        "destacadas": ["Sobre mí", "Consulta", "FAQ", "Recursos", "Contacto", "Online",
                       "Bienestar", "Ubicación", "Mitos", "Días", "Reflexión", "Honorarios"],
        "dest_pie": "1080×1920 · icono centrado en un círculo de 600 px",
    },
    "en": {
        "foto": "YOUR PHOTO", "hola": "Hi, I'm [Name]", "rol": "Licensed psychologist",
        "col": "License no. [XXXX]", "reg": "Practice reg. no. [ ] (if required)",
        "acompano": ["I work with adults on", "[anxiety, grief, self-esteem…]"],
        "sobre": [("Training", "[Degree / license details]"),
                  ("Format", "[In person in (city) and online]"),
                  ("Languages", "[English, Spanish…]")],
        "cita": "First appointment: [info and fees at the link]",
        "hablamos": "Learn more", "contacto": "[website] · [phone]",
        "c_tema": "Rest", "c_titulo": ["5 things worth knowing", "about sleep"],
        "c_ideas": [("Regular schedule", "Go to bed and wake up at similar times, weekends too."),
                    ("Daylight", "Morning light helps set your internal clock."),
                    ("Screens", "Dim the brightness and put the phone away before bed."),
                    ("Caffeine", "Best avoided in the afternoon; it lasts for hours."),
                    ("If it persists", "If poor sleep lasts for weeks, talk to a professional.")],
        "c_desliza": "Swipe →", "c_cierre": ["Was this helpful?", "Save it and share it"],
        "c_aviso": "General information only. Not a substitute for professional care.",
        "crisis": ["If you are in crisis, contact your local", "crisis line or emergency number."],
        "mito": "MYTH", "realidad": "FACT",
        "m_txt": "Therapy is only for very serious problems.",
        "r_txt": "People seek support for many reasons: stress, life changes, questions or everyday struggles.",
        "m_pie": "Had you heard this myth? Tell me in the comments.",
        "q_txt": "Know thyself.", "q_autor": "Inscription at the Temple of Apollo at Delphi",
        "q_propia": "[Your own words, in one or two lines]", "q_firma": "— [Name], psychologist",
        "f_tit": "Frequently asked", "f_sub": "questions",
        "faq": [("What is the first session like?", "We talk about what brings you here and whether I can help."),
                ("Online or in person?", "[Both / online only / in person in (city)]"),
                ("How long is a session?", "[50] minutes."),
                ("Fees", "[  ] per session · [payment method]")],
        "f_hon": "Fees", "f_pregunta": "Any other question?", "f_escribe": "Send me a direct message",
        "d_fecha": "October 10", "d_nombre": ["World Mental", "Health Day"],
        "d_txt": "A good day to talk about how we are really doing.",
        "d_fecha_ed": "[Date]", "d_nombre_ed": ["[Awareness", "day name]"],
        "d_txt_ed": "[One line about the theme of the day]", "d_fuente": "Official date: [check source]",
        "e_tit": "1-minute pause", "e_sub": "Calm breathing",
        "e_pasos": ["Sit comfortably, feet on the floor.", "Breathe in through your nose for 4.",
                    "Breathe out slowly for 6.", "Repeat about five times."],
        "e_aviso": "General wellbeing exercise. Not a treatment.",
        "h_tit": "Open slots", "h_sub": "this week",
        "h_dias": [("Monday", "[5 pm · 6 pm]"), ("Wednesday", "[10 am]"), ("Thursday", "[4 pm · 7 pm]")],
        "h_reserva": "Book via the link", "h_online": "In person and online",
        "h_cuando": "When suits you?", "h_pide": "Ask for information, no commitment",
        "s_tit": "How I work", "s_lista": [("Individual therapy", "Adults · [ages]"),
                                           ("Couples therapy", "[if applicable]"),
                                           ("Online", "Secure video call"),
                                           ("Languages", "[English, Spanish…]")],
        "dest_tit": "Highlight covers",
        "destacadas": ["About me", "Practice", "FAQ", "Resources", "Contact", "Online",
                       "Wellbeing", "Location", "Myths", "Days", "Reflection", "Fees"],
        "dest_pie": "1080×1920 · icon centered in a 600 px circle",
    },
}


def lineas(s, n):
    """Parte un texto en líneas de ≤ n caracteres (por palabras)."""
    out, act = [], ""
    for w in s.split():
        if act and len(act) + len(w) + 1 > n:
            out.append(act); act = ""
        act = (act + " " + w).strip()
    return out + [act] if act else out


def bloque(x, y, s, n, size, p, paso=None, **kw):
    paso = paso or int(size * 1.35)
    return "".join(texto(x, y + i * paso, l, size, p, **kw) for i, l in enumerate(lineas(s, n)))


def pie_profesional(p, t, y=1215, x=80):
    """Pie común de #1: logo + nº de colegiado (obligatorio) + registro sanitario (opcional)."""
    W = POST[0]
    return (logo(x, y, p)
            + texto(W - x, y + 26, t["col"], 28, p, weight=700, anchor="end")
            + texto(W - x, y + 62, t["reg"], 22, p, anchor="end", op=.65))


def boton(cx, y, w, s, p):
    return (f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="86" rx="43" fill="{p["acento"]}"/>'
            + texto(cx, y + 56, s, 32, p, weight=700, anchor="middle", color=p["sobre_acento"]))


def hoja(x, y, s, p, op=.35):
    """Forma orgánica sencilla (spec §3: sin fotos dramáticas, líneas suaves)."""
    return (f'<path d="M{x},{y} c{60*s},{-90*s} {170*s},{-90*s} {220*s},0 c{-50*s},{90*s} '
            f'{-160*s},{90*s} {-220*s},0z" fill="{p["acento"]}" opacity="{op}"/>')


# ---------- #1 Preséntate (4 diseños) ----------

def p1a(p, t):  # foto vertical a la izquierda, ficha a la derecha
    W, H = POST
    c = foto(0, 0, 480, 1170, p, t)
    c += texto(540, 200, t["hola"], 52, p, fam=SERIF, weight=700)
    c += texto(540, 255, t["rol"], 30, p, weight=600, color=p["acento"])
    c += f'<line x1="540" y1="295" x2="700" y2="295" stroke="{p["acento"]}" stroke-width="4"/>'
    for i, (k, v) in enumerate(t["sobre"]):
        c += texto(540, 400 + i * 165, k, 36, p, fam=SERIF, weight=700, color=p["acento"])
        c += bloque(540, 450 + i * 165, v, 22, 30, p, op=.85)
    c += boton(770, 930, 440, t["hablamos"], p)
    return svg(W, H, c + pie_profesional(p, t), p)


def p1b(p, t):  # retrato circular centrado sobre banda suave
    W, H = POST
    c = f'<rect width="{W}" height="400" fill="{p["suave"]}"/>' + hoja(760, 150, 1.0, p)
    c += ('<clipPath id="psi1b"><circle cx="540" cy="400" r="200"/></clipPath><g clip-path="url(#psi1b)">'
          + foto(340, 200, 400, 400, p, t) + '</g>')
    c += f'<circle cx="540" cy="400" r="200" fill="none" stroke="{p["acento"]}" stroke-width="8"/>'
    c += texto(W / 2, 700, t["hola"], 62, p, fam=SERIF, weight=700, anchor="middle")
    c += texto(W / 2, 760, t["rol"] + " · " + t["col"], 30, p, weight=600, anchor="middle", color=p["acento"])
    c += texto(W / 2, 860, t["acompano"][0], 34, p, anchor="middle", op=.85)
    c += texto(W / 2, 910, t["acompano"][1], 34, p, anchor="middle", weight=600)
    c += boton(W / 2, 1000, 460, t["hablamos"], p)
    return svg(W, H, c + pie_profesional(p, t), p)


def p1c(p, t):  # tipográfico, sin foto: tarjeta de credenciales (para quien no quiere mostrar su cara)
    W, H = POST
    c = hoja(80, 210, 1.2, p, .25) + hoja(760, 1080, 1.0, p, .2)
    c += texto(80, 330, t["hola"], 78, p, fam=SERIF, weight=700)
    c += texto(80, 400, t["rol"], 36, p, weight=600, color=p["acento"])
    c += f'<rect x="80" y="470" width="{W - 160}" height="470" rx="24" fill="{p["suave"]}"/>'
    c += texto(130, 560, t["col"], 44, p, fam=SERIF, weight=700)
    for i, (k, v) in enumerate(t["sobre"]):
        c += texto(130, 650 + i * 95, k.upper(), 22, p, weight=700, ls=3, color=p["acento"])
        c += texto(130, 690 + i * 95, v, 30, p, op=.9)
    c += bloque(80, 1030, t["cita"], 46, 30, p, op=.85)
    return svg(W, H, c + pie_profesional(p, t), p)


def p1d(p, t):  # foto arriba a sangre, banda de color con nombre
    W, H = POST
    c = foto(0, 0, W, 720, p, t)
    c += f'<rect x="0" y="680" width="{W}" height="200" fill="{p["acento"]}"/>'
    c += texto(80, 770, t["hola"], 60, p, fam=SERIF, weight=700, color=p["sobre_acento"])
    c += texto(80, 830, t["rol"] + " · " + t["col"], 30, p, weight=600, color=p["sobre_acento"])
    c += texto(80, 960, t["acompano"][0], 34, p, op=.85)
    c += texto(80, 1010, t["acompano"][1], 34, p, weight=600)
    c += texto(80, 1110, t["cita"], 26, p, op=.75)
    return svg(W, H, c + pie_profesional(p, t), p)


# ---------- #2 Carrusel de psicoeducación (7 diapositivas) ----------

def carrusel(n):
    def f(p, t):
        W, H = POST
        num = texto(W / 2, 1300, f"{n} / 7", 24, p, anchor="middle", op=.55)
        if n == 1:
            c = f'<rect width="{W}" height="{H}" fill="{p["acento"]}"/>' + hoja(700, 260, 1.4, dict(p, acento=p["sobre_acento"]), .18)
            c += texto(80, 330, t["c_tema"].upper(), 30, p, weight=700, ls=5, color=p["sobre_acento"], op=.85)
            for i, l in enumerate(lineas(t["c_titulo"][0], 15)):
                c += texto(80, 470 + i * 105, l, 90, p, fam=SERIF, weight=700, color=p["sobre_acento"])
            y = 470 + len(lineas(t["c_titulo"][0], 15)) * 105 + 20
            c += texto(80, y, t["c_titulo"][1], 50, p, weight=600, color=p["sobre_acento"])
            c += texto(80, 1150, t["c_desliza"], 34, p, weight=600, color=p["sobre_acento"])
            c += texto(W / 2, 1300, "1 / 7", 24, p, anchor="middle", color=p["sobre_acento"], op=.7)
            return svg(W, H, c, p)
        if n == 7:
            c = texto(W / 2, 360, t["c_cierre"][0], 76, p, fam=SERIF, weight=700, anchor="middle")
            c += texto(W / 2, 440, t["c_cierre"][1], 38, p, anchor="middle", op=.85)
            c += f'<rect x="80" y="520" width="{W - 160}" height="150" rx="20" fill="{p["suave"]}"/>'
            c += bloque(W / 2, 585, t["c_aviso"], 44, 28, p, anchor="middle", weight=600)
            c += logo(W / 2 - 75, 740, p)
            c += texto(W / 2, 860, t["col"], 28, p, weight=700, anchor="middle")
            c += texto(W / 2, 900, t["contacto"], 26, p, anchor="middle", op=.8)
            # pie de línea de crisis (opcional, editable; el cliente puede borrarlo)
            c += f'<line x1="80" y1="1080" x2="{W - 80}" y2="1080" stroke="{p["tinta"]}" stroke-width="1" opacity=".3"/>'
            c += texto(W / 2, 1140, t["crisis"][0], 26, p, anchor="middle", op=.8)
            c += texto(W / 2, 1180, t["crisis"][1], 26, p, anchor="middle", op=.8)
            return svg(W, H, c + num, p)
        tit, cuerpo = t["c_ideas"][n - 2]
        c = f'<circle cx="190" cy="300" r="110" fill="{p["suave"]}"/>'
        c += texto(190, 345, str(n - 1), 140, p, fam=SERIF, weight=700, anchor="middle", color=p["acento"])
        c += texto(80, 560, tit, 76, p, fam=SERIF, weight=700)
        c += f'<line x1="80" y1="600" x2="260" y2="600" stroke="{p["acento"]}" stroke-width="5"/>'
        c += bloque(80, 700, cuerpo, 28, 46, p, paso=66, op=.88)
        c += texto(80, 1240, t["c_tema"], 24, p, weight=700, ls=3, color=p["acento"])
        return svg(W, H, c + num, p)
    return f


# ---------- #4 Mito vs. realidad (2 diseños) ----------

def p4a(p, t):  # partido en horizontal: mito arriba (suave, tachado), realidad abajo (acento)
    W, H = POST
    c = f'<rect width="{W}" height="560" fill="{p["suave"]}"/>'
    c += texto(80, 150, t["mito"], 44, p, weight=700, ls=8, op=.7)
    c += bloque(80, 260, t["m_txt"], 26, 56, p, fam=SERIF, weight=700, paso=72, op=.75)
    c += f'<line x1="80" y1="470" x2="420" y2="470" stroke="{p["tinta"]}" stroke-width="3" opacity=".4"/>'
    c += f'<rect y="560" width="{W}" height="560" fill="{p["acento"]}"/>'
    c += texto(80, 700, t["realidad"], 44, p, weight=700, ls=8, color=p["sobre_acento"])
    c += bloque(80, 810, t["r_txt"], 30, 50, p, fam=SERIF, weight=700, paso=66, color=p["sobre_acento"])
    c += logo(80, 1195, p) + texto(W - 80, 1222, t["col"], 28, p, weight=700, anchor="end")
    c += texto(W - 80, 1262, t["m_pie"], 22, p, anchor="end", op=.7)
    return svg(W, H, c, p)


def p4b(p, t):  # dos tarjetas con iconos ✕ / ✓
    W, H = POST
    def tarjeta(y, h, et, txt, icono, fill, col):
        s = f'<rect x="80" y="{y}" width="{W - 160}" height="{h}" rx="28" fill="{fill}"/>'
        s += f'<circle cx="170" cy="{y + 95}" r="45" fill="none" stroke="{col}" stroke-width="5"/>'
        s += texto(170, y + 113, icono, 52, p, weight=700, anchor="middle", color=col)
        s += texto(245, y + 112, et, 44, p, weight=700, ls=6, color=col)
        s += bloque(130, y + 220, txt, 32, 44, p, fam=SERIF, weight=700, paso=60, color=col)
        return s
    c = tarjeta(90, 430, t["mito"], t["m_txt"], "✕", p["suave"], p["tinta"])
    c += tarjeta(570, 520, t["realidad"], t["r_txt"], "✓", p["acento"], p["sobre_acento"])
    c += logo(80, 1195, p) + texto(W - 80, 1235, t["col"], 28, p, weight=700, anchor="end")
    return svg(W, H, c, p)


# ---------- #3 Frase o reflexión (3 diseños) — solo autoría conocida o propia ----------

def p3a(p, t):  # comillas grandes, frase de autoría conocida centrada
    W, H = POST
    c = hoja(740, 1150, 1.0, p, .2)
    c += texto(W / 2, 420, "“", 300, p, fam=SERIF, weight=700, anchor="middle", color=p["acento"], op=.5)
    c += bloque(W / 2, 600, t["q_txt"], 18, 84, p, fam=SERIF, weight=700, anchor="middle", paso=104)
    c += f'<line x1="{W / 2 - 60}" y1="780" x2="{W / 2 + 60}" y2="780" stroke="{p["acento"]}" stroke-width="4"/>'
    c += bloque(W / 2, 850, t["q_autor"], 34, 30, p, anchor="middle", op=.8)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def p3b(p, t):  # fondo de acento a sangre, frase propia firmada
    W, H = POST
    c = f'<rect width="{W}" height="{H}" fill="{p["acento"]}"/>' + hoja(80, 260, 1.3, dict(p, acento=p["sobre_acento"]), .15)
    c += bloque(100, 560, t["q_propia"], 22, 64, p, fam=SERIF, weight=700, paso=84, color=p["sobre_acento"])
    c += texto(100, 900, t["q_firma"], 34, p, weight=600, color=p["sobre_acento"], op=.9)
    c += texto(100, 950, t["col"], 26, p, color=p["sobre_acento"], op=.8)
    return svg(W, H, c, p)


def p3c(p, t):  # marco fino con margen, frase arriba y autoría abajo (tipo tarjeta)
    W, H = POST
    c = f'<rect x="60" y="60" width="{W - 120}" height="{H - 120}" fill="none" stroke="{p["acento"]}" stroke-width="3"/>'
    c += f'<rect x="60" y="60" width="{W - 120}" height="300" fill="{p["suave"]}"/>'
    c += texto(W / 2, 250, "· · ·", 60, p, anchor="middle", color=p["acento"])
    c += bloque(W / 2, 560, t["q_txt"], 20, 70, p, fam=SERIF, weight=700, anchor="middle", paso=90)
    c += bloque(W / 2, 780, t["q_autor"], 36, 28, p, anchor="middle", op=.75)
    c += logo(W / 2 - 75, 1060, p) + texto(W / 2, 1180, t["col"], 26, p, weight=700, anchor="middle")
    return svg(W, H, c, p)


# ---------- #5 Preguntas frecuentes (2 post + 2 story) — art. 54: honorarios claros ----------

def p5a_post(p, t):  # lista de 4 preguntas con números
    W, H = POST
    c = texto(80, 180, t["f_tit"], 64, p, fam=SERIF, weight=700)
    c += texto(80, 240, t["f_sub"], 34, p, color=p["acento"], weight=600)
    for i, (q, a) in enumerate(t["faq"]):
        y = 360 + i * 205
        c += f'<circle cx="115" cy="{y}" r="34" fill="{p["acento"] if q not in (t["f_hon"],) else p["tinta"]}"/>'
        c += texto(115, y + 12, str(i + 1), 34, p, weight=700, anchor="middle", color=p["sobre_acento"])
        c += texto(175, y + 12, q, 34, p, weight=700)
        c += bloque(175, y + 65, a, 44, 28, p, op=.85)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def p5b_post(p, t):  # tarjeta de honorarios destacada
    W, H = POST
    q, a = t["faq"][3]
    c = f'<rect width="{W}" height="460" fill="{p["suave"]}"/>' + hoja(780, 170, 1.0, p, .25)
    c += texto(80, 220, t["f_tit"], 60, p, fam=SERIF, weight=700)
    c += texto(80, 280, t["f_sub"], 32, p, weight=600, color=p["acento"])
    for i, (qq, aa) in enumerate(t["faq"][:3]):
        c += texto(80, 560 + i * 130, qq, 32, p, weight=700)
        c += texto(80, 605 + i * 130, aa if len(aa) < 60 else aa[:57] + "…", 26, p, op=.8)
    c += f'<rect x="80" y="960" width="{W - 160}" height="170" rx="22" fill="{p["acento"]}"/>'
    c += texto(130, 1030, q.upper(), 26, p, weight=700, ls=4, color=p["sobre_acento"], op=.9)
    c += texto(130, 1090, a, 36, p, weight=700, color=p["sobre_acento"])
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def _zonas(W, H):
    return (f'<rect x="0" y="0" width="{W}" height="250" fill="#E4572E" opacity=".10"/>'
            f'<rect x="0" y="{H - 250}" width="{W}" height="250" fill="#E4572E" opacity=".10"/>')


def p5_story(i):  # una pregunta por story (A: 1.ª pregunta; B: honorarios)
    def f(p, t):
        W, H = STORY
        q, a = t["faq"][0 if i == 0 else 3]
        c = hoja(760, 420, 1.2, p, .25)
        c += texto(80, 420, t["f_tit"].upper(), 30, p, weight=700, ls=5, color=p["acento"])
        c += bloque(80, 640, q, 18, 84, p, fam=SERIF, weight=700, paso=104)
        c += f'<rect x="80" y="1000" width="{W - 160}" height="360" rx="28" fill="{p["suave"]}"/>'
        c += bloque(130, 1110, a, 30, 46, p, paso=64)
        c += texto(80, 1500, t["f_pregunta"], 36, p, weight=700)
        c += texto(80, 1550, t["f_escribe"], 30, p, op=.8)
        c += logo(80, 1590, p) + texto(W - 80, 1630, t["col"], 26, p, weight=700, anchor="end")
        return svg(W, H, c + _zonas(W, H), p)
    return f


# ---------- #6 Días de salud mental (3 diseños: 1 con fecha oficial + 2 editables) ----------

def p6a(p, t):  # 10 de octubre (fecha oficial: OMS / Federación Mundial de Salud Mental)
    W, H = POST
    c = f'<rect width="{W}" height="{H}" fill="{p["suave"]}"/>'
    c += f'<circle cx="{W / 2}" cy="420" r="230" fill="{p["acento"]}"/>'
    num, mes = t["d_fecha"].split(" ", 1) if t["d_fecha"][0].isdigit() else (t["d_fecha"].split()[1], t["d_fecha"].split()[0])
    c += texto(W / 2, 450, num, 200, p, fam=SERIF, weight=700, anchor="middle", color=p["sobre_acento"])
    c += texto(W / 2, 540, mes.replace("de ", "").upper(), 34, p, weight=700, ls=6, anchor="middle", color=p["sobre_acento"])
    c += texto(W / 2, 790, t["d_nombre"][0], 58, p, fam=SERIF, weight=700, anchor="middle")
    c += texto(W / 2, 860, t["d_nombre"][1], 58, p, fam=SERIF, weight=700, anchor="middle")
    c += bloque(W / 2, 960, t["d_txt"], 40, 32, p, anchor="middle", op=.85)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def p6b(p, t):  # editable: banda de fecha arriba
    W, H = POST
    c = f'<rect width="{W}" height="300" fill="{p["acento"]}"/>'
    c += texto(80, 190, t["d_fecha_ed"], 90, p, fam=SERIF, weight=700, color=p["sobre_acento"])
    c += texto(80, 520, t["d_nombre_ed"][0], 70, p, fam=SERIF, weight=700)
    c += texto(80, 605, t["d_nombre_ed"][1], 70, p, fam=SERIF, weight=700)
    c += f'<line x1="80" y1="660" x2="260" y2="660" stroke="{p["acento"]}" stroke-width="5"/>'
    c += bloque(80, 760, t["d_txt_ed"], 34, 38, p, op=.85)
    c += texto(80, 1130, t["d_fuente"], 22, p, op=.6)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def p6c(p, t):  # editable: tipo calendario de mesa
    W, H = POST
    c = hoja(780, 1120, 1.0, p, .2)
    c += f'<rect x="240" y="180" width="600" height="560" rx="30" fill="#FFFFFF" stroke="{p["acento"]}" stroke-width="4"/>'
    c += f'<rect x="240" y="180" width="600" height="140" rx="30" fill="{p["acento"]}"/>'
    c += f'<rect x="240" y="270" width="600" height="50" fill="{p["acento"]}"/>'
    for x in (360, 720):
        c += f'<rect x="{x - 10}" y="150" width="20" height="70" rx="10" fill="{p["tinta"]}"/>'
    c += texto(W / 2, 520, t["d_fecha_ed"], 110, p, fam=SERIF, weight=700, anchor="middle")
    c += texto(W / 2, 880, " ".join(t["d_nombre_ed"]), 44, p, fam=SERIF, weight=700, anchor="middle")
    c += bloque(W / 2, 960, t["d_txt_ed"], 40, 30, p, anchor="middle", op=.85)
    c += texto(W / 2, 1110, t["d_fuente"], 22, p, anchor="middle", op=.6)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


# ---------- #7 Ejercicio de bienestar (2 diseños) — "no es tratamiento" ----------

def _aviso(p, t, y, x=80, anchor="start"):
    W = POST[0]
    return (f'<rect x="80" y="{y - 46}" width="{W - 160}" height="70" rx="14" fill="{p["suave"]}"/>'
            + texto(W / 2, y, t["e_aviso"], 24, p, weight=600, anchor="middle"))


def p7a(p, t):  # pasos numerados en columna
    W, H = POST
    c = texto(80, 200, t["e_tit"], 70, p, fam=SERIF, weight=700)
    c += texto(80, 265, t["e_sub"], 34, p, weight=600, color=p["acento"])
    for i, paso in enumerate(t["e_pasos"]):
        y = 400 + i * 165
        c += f'<rect x="80" y="{y - 60}" width="{W - 160}" height="130" rx="20" fill="{p["suave"] if i % 2 else p["fondo"]}" stroke="{p["acento"]}" stroke-width="2"/>'
        c += texto(140, y + 20, str(i + 1), 60, p, fam=SERIF, weight=700, anchor="middle", color=p["acento"])
        c += texto(200, y + 15, paso, 32, p)
    c += _aviso(p, t, 1100)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


def p7b(p, t):  # círculo de respiración (inspira 4 / espira 6)
    W, H = POST
    c = texto(W / 2, 170, t["e_tit"], 64, p, fam=SERIF, weight=700, anchor="middle")
    c += texto(W / 2, 230, t["e_sub"], 32, p, weight=600, anchor="middle", color=p["acento"])
    for r, op in ((260, .15), (200, .3), (140, 1)):
        c += f'<circle cx="{W / 2}" cy="560" r="{r}" fill="{p["acento"]}" opacity="{op}"/>'
    c += texto(W / 2, 545, "4", 90, p, fam=SERIF, weight=700, anchor="middle", color=p["sobre_acento"])
    c += texto(W / 2, 600, "· 6 ·", 40, p, weight=700, anchor="middle", color=p["sobre_acento"])
    for i, paso in enumerate(t["e_pasos"]):
        c += texto(W / 2, 900 + i * 50, paso, 30, p, anchor="middle", op=.9)
    c += _aviso(p, t, 1160)
    c += logo(80, 1225, p) + texto(W - 80, 1262, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


# ---------- #8 Disponibilidad y cita (2 stories) — sin urgencia artificial ----------

def p8a(p, t):  # lista de días con horas
    W, H = STORY
    c = f'<rect width="{W}" height="700" fill="{p["suave"]}"/>' + hoja(740, 420, 1.2, p, .3)
    c += texto(80, 470, t["h_tit"], 100, p, fam=SERIF, weight=700)
    c += texto(80, 560, t["h_sub"], 44, p, weight=600, color=p["acento"])
    for i, (d, h) in enumerate(t["h_dias"]):
        y = 820 + i * 170
        c += f'<rect x="80" y="{y - 70}" width="{W - 160}" height="130" rx="22" fill="#FFFFFF" stroke="{p["acento"]}" stroke-width="2"/>'
        c += texto(130, y + 12, d, 44, p, fam=SERIF, weight=700)
        c += texto(W - 130, y + 12, h, 36, p, anchor="end", weight=600, color=p["acento"])
    c += boton(W / 2, 1380, 600, t["h_reserva"], p)
    c += texto(W / 2, 1530, t["h_online"], 30, p, anchor="middle", op=.8)
    c += logo(80, 1590, p) + texto(W - 80, 1630, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c + _zonas(W, H), p)


def p8b(p, t):  # pregunta abierta + caja para sticker de enlace
    W, H = STORY
    c = f'<rect width="{W}" height="{H}" fill="{p["acento"]}"/>' + hoja(80, 520, 1.5, dict(p, acento=p["sobre_acento"]), .15)
    c += texto(80, 560, t["h_cuando"], 80, p, fam=SERIF, weight=700, color=p["sobre_acento"])
    c += texto(80, 650, t["h_online"], 38, p, color=p["sobre_acento"], op=.9)
    c += f'<rect x="80" y="760" width="{W - 160}" height="420" rx="30" fill="{p["fondo"]}"/>'
    for i, (d, h) in enumerate(t["h_dias"]):
        c += texto(140, 870 + i * 110, d, 40, p, fam=SERIF, weight=700)
        c += texto(W - 140, 870 + i * 110, h, 34, p, anchor="end", color=p["acento"], weight=600)
    c += (f'<rect x="240" y="1290" width="600" height="110" rx="18" fill="none" stroke="{p["sobre_acento"]}" '
          f'stroke-width="3" stroke-dasharray="12 8"/>'
          + texto(W / 2, 1358, "[sticker de enlace]" if t["h_tit"] == "Huecos libres" else "[link sticker]", 30, p,
                  anchor="middle", color=p["sobre_acento"]))
    c += texto(W / 2, 1520, t["h_pide"], 32, p, anchor="middle", color=p["sobre_acento"], op=.9)
    c += texto(W / 2, 1600, t["col"], 26, p, anchor="middle", weight=700, color=p["sobre_acento"])
    return svg(W, H, c + _zonas(W, H), p)


# ---------- #9 Modalidades (1 diseño) — solo servicios con titulación ----------

def p9(p, t):
    W, H = POST
    c = texto(80, 190, t["s_tit"], 72, p, fam=SERIF, weight=700)
    c += f'<line x1="80" y1="235" x2="260" y2="235" stroke="{p["acento"]}" stroke-width="5"/>'
    for k, (nom, det) in enumerate(t["s_lista"]):
        col, fila = k % 2, k // 2
        x, y = 80 + col * 470, 320 + fila * 400
        c += f'<rect x="{x}" y="{y}" width="450" height="360" rx="26" fill="{p["acento"] if k in (0, 3) else p["suave"]}"/>'
        cc = p["sobre_acento"] if k in (0, 3) else p["tinta"]
        c += (f'<g transform="translate({x + 40} {y + 40})" fill="none" stroke="{cc}" stroke-width="6" '
              f'stroke-linecap="round" stroke-linejoin="round">{ICONOS_PSI[(0, 1, 5, 4)[k]]}</g>')
        c += bloque(x + 40, y + 220, nom, 18, 38, p, fam=SERIF, weight=700, paso=46, color=cc)
        c += texto(x + 40, y + 320, det, 26, p, color=cc, op=.85)
    c += logo(80, 1215, p) + texto(W - 80, 1252, t["col"], 26, p, weight=700, anchor="end")
    return svg(W, H, c, p)


# ---------- #10 Portadas de destacadas (hoja de 12 iconos) ----------

ICONOS_PSI = [  # trazos simples 100×100; en Canva: buscar el icono por su nombre en "Elementos"
    '<circle cx="50" cy="34" r="16"/><path d="M18 86 a32 32 0 0 1 64 0"/>',                     # persona (sobre mí)
    '<path d="M20 78 V40 a30 30 0 0 1 60 0 V78 M20 78 h60 M35 60 h30"/>',                       # sillón/consulta
    '<circle cx="50" cy="50" r="32"/><path d="M40 40 a10 10 0 1 1 14 9 c-4 2 -4 5 -4 9 M50 68 v2"/>',  # pregunta
    '<path d="M22 22 h40 l16 16 v42 h-56z M62 22 v16 h16 M34 54 h32 M34 68 h22"/>',             # documento/recursos
    '<rect x="16" y="28" width="68" height="46" rx="6"/><path d="M16 32 l34 24 34 -24"/>',      # sobre/contacto
    '<rect x="14" y="24" width="72" height="46" rx="5"/><path d="M38 82 h24 M50 70 v12"/>',     # pantalla/online
    '<path d="M50 84 C20 64 14 44 26 30 a14 14 0 0 1 24 4 a14 14 0 0 1 24 -4 C86 44 80 64 50 84z"/>',  # corazón/bienestar
    '<path d="M50 85 C50 85 22 56 22 38 a28 28 0 0 1 56 0 c0 18 -28 47 -28 47z"/><circle cx="50" cy="38" r="9"/>',  # ubicación
    '<path d="M25 52 L43 70 L77 32"/><path d="M20 20 L80 80" opacity=".0"/>',                  # check (mitos)
    '<rect x="18" y="24" width="64" height="58" rx="6"/><path d="M18 42 h64 M34 16 v16 M66 16 v16"/>',  # calendario/días
    '<path d="M30 30 q-12 0 -12 14 v14 h18 v-18 h-8 q0 -6 6 -6z M64 30 q-12 0 -12 14 v14 h18 v-18 h-8 q0 -6 6 -6z"/>',  # comillas
    '<circle cx="50" cy="50" r="32"/><path d="M58 38 q-4 -6 -12 -4 q-8 2 -6 10 q2 6 10 6 q8 2 6 10 q-2 8 -12 4 M50 28 v6 M50 66 v6"/>',  # moneda/honorarios
]


def p10(p, t):
    W, H = POST
    c = texto(W / 2, 110, t["dest_tit"], 54, p, fam=SERIF, weight=700, anchor="middle")
    for k, (ico, nom) in enumerate(zip(ICONOS_PSI, t["destacadas"])):
        col, fila = k % 4, k // 4
        cx, cy = 150 + col * 260, 300 + fila * 340
        c += f'<circle cx="{cx}" cy="{cy}" r="105" fill="{p["acento"] if k % 2 == 0 else p["suave"]}"/>'
        trazo = p["sobre_acento"] if k % 2 == 0 else p["tinta"]
        c += (f'<g transform="translate({cx - 50} {cy - 50})" fill="none" stroke="{trazo}" stroke-width="6" '
              f'stroke-linecap="round" stroke-linejoin="round">{ico}</g>')
        c += texto(cx, cy + 160, nom, 30, p, weight=600, anchor="middle")
    c += texto(W / 2, 1300, t["dest_pie"], 24, p, anchor="middle", op=.6)
    return svg(W, H, c, p)


PLANTILLAS = [
    ("1a", "#1 Preséntate / Meet your therapist — diseño A (foto lateral)", p1a),
    ("1b", "#1 Preséntate / Meet your therapist — diseño B (retrato circular)", p1b),
    ("1c", "#1 Preséntate / Meet your therapist — diseño C (sin foto)", p1c),
    ("1d", "#1 Preséntate / Meet your therapist — diseño D (foto arriba)", p1d),
] + [(f"2_{n}", f"#2 Carrusel de psicoeducación / Psychoeducation carousel — diapositiva {n}/7", carrusel(n))
     for n in range(1, 8)] + [
    ("4a", "#4 Mito vs. realidad / Myth vs. fact — diseño A (partido)", p4a),
    ("4b", "#4 Mito vs. realidad / Myth vs. fact — diseño B (tarjetas)", p4b),
    ("3a", "#3 Frase o reflexión / Reflection quote — diseño A (comillas, autoría conocida)", p3a),
    ("3b", "#3 Frase o reflexión / Reflection quote — diseño B (frase propia firmada)", p3b),
    ("3c", "#3 Frase o reflexión / Reflection quote — diseño C (tarjeta con marco)", p3c),
    ("5a", "#5 Preguntas frecuentes / Practice FAQ — post A (4 preguntas)", p5a_post),
    ("5b", "#5 Preguntas frecuentes / Practice FAQ — post B (honorarios destacados)", p5b_post),
    ("5c", "#5 Preguntas frecuentes / Practice FAQ — story A (primera sesión)", p5_story(0)),
    ("5d", "#5 Preguntas frecuentes / Practice FAQ — story B (honorarios)", p5_story(1)),
    ("6a", "#6 Días de salud mental / Awareness days — diseño A (10 de octubre)", p6a),
    ("6b", "#6 Días de salud mental / Awareness days — diseño B (fecha editable, banda)", p6b),
    ("6c", "#6 Días de salud mental / Awareness days — diseño C (fecha editable, calendario)", p6c),
    ("7a", "#7 Ejercicio de bienestar / Wellbeing exercise — diseño A (pasos)", p7a),
    ("7b", "#7 Ejercicio de bienestar / Wellbeing exercise — diseño B (círculo de respiración)", p7b),
    ("8a", "#8 Disponibilidad y cita / Availability & booking — story A (lista de huecos)", p8a),
    ("8b", "#8 Disponibilidad y cita / Availability & booking — story B (sticker de enlace)", p8b),
    ("9", "#9 Modalidades / Services overview — diseño único", p9),
    ("10", "#10 Portadas de destacadas / Highlight covers — hoja de 12 iconos", p10),
]
STORIES = {"5c", "5d", "8a", "8b"}

# Urgencia artificial (spec §4, #8): además de PROHIBIDAS, ninguna de estas expresiones.
URGENCIA = {"es": ["date prisa", "solo hoy", "últimos huecos", "no te quedes sin", "plazas limitadas", "última oportunidad"],
            "en": ["hurry", "only today", "last chance", "limited spots", "don't miss out", "act now"]}


# ---------- Validación ----------

def _lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4  # noqa: E731
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def contraste(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


def _textos(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, (list, tuple)):
        for o in obj:
            yield from _textos(o)


def validar():
    for lang, t in TXT.items():
        todo = " ".join(_textos(list(t.values())))
        for w in PROHIBIDAS[lang]:
            assert not re.search(rf"\b{w}\b", todo, re.I), f"{lang}: palabra prohibida «{w}»"
        for w in URGENCIA[lang]:
            assert w not in todo.lower(), f"{lang}: urgencia artificial «{w}»"
    errores = []
    for nombre, p in PALETAS.items():
        for k in ("fondo", "suave"):
            if contraste(p["tinta"], p[k]) < 4.5:
                errores.append(f"{nombre}: tinta/{k} {contraste(p['tinta'], p[k]):.2f}")
        if contraste(p["sobre_acento"], p["acento"]) < 3:
            errores.append(f"{nombre}: blanco/acento {contraste(p['sobre_acento'], p['acento']):.2f}")
        if contraste(p["acento"], p["fondo"]) < 3:
            errores.append(f"{nombre}: acento/fondo {contraste(p['acento'], p['fondo']):.2f}")
    assert not errores, errores
    for lang, t in TXT.items():
        for clave, _, f in PLANTILLAS:
            s = f(PALETAS["calma"], t)
            if clave != "10" and not clave.startswith("2_"):  # todas salvo carrusel interior y destacadas
                assert escape(t["col"]) in s, f"{clave} {lang}: falta nº de colegiado"
            if clave in ("5a", "5b", "5d"):
                assert escape(t["f_hon"]).lower() in s.lower(), f"{clave} {lang}: faltan honorarios (art. 54)"
            if clave.startswith("7"):
                assert escape(t["e_aviso"]) in s, f"{clave} {lang}: falta «no es tratamiento»"
            if clave == "2_7":
                assert escape(t["c_aviso"].split(".")[0]) in s and escape(t["crisis"][0]) in s, f"2_7 {lang}"
    return {n: round(contraste(p["sobre_acento"], p["acento"]), 2) for n, p in PALETAS.items()}


def main():
    ratios = validar()
    SVG_DIR.mkdir(exist_ok=True)
    n = 0
    for clave, _, f in PLANTILLAS:
        for pal, p in PALETAS.items():
            for lang, t in TXT.items():
                (SVG_DIR / f"psi{clave}_{pal}_{lang}.svg").write_text(f(p, t), encoding="utf-8")
                n += 1
    escribir_index()
    print(f"Validación OK (contraste blanco/acento: {ratios}). {n} SVG generados en {SVG_DIR}")


def escribir_index():
    filas = "".join(
        f'<tr><td>{escape(p["nombre"])}</td>' + "".join(
            f'<td><span class="sw" style="background:{p[k]}"></span><code>{p[k]}</code></td>'
            for k in ("fondo", "tinta", "acento", "suave")) + "</tr>" for p in PALETAS.values())
    tarjetas = []
    for clave, desc, _ in PLANTILLAS:
        imgs = "".join(
            f'<figure data-lang="{lang}"><img src="svg/psi{clave}_{pal}_{lang}.svg" loading="lazy" '
            f'alt="{escape(desc)} {pal} {lang}"><figcaption>{pal} · {lang.upper()}</figcaption></figure>'
            for pal in PALETAS for lang in TXT)
        tarjetas.append(f'<section><h3>{escape(desc)} <small>{"1080×1920" if clave in STORIES else "1080×1350"}</small></h3><div class="g">{imgs}</div></section>')
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Maquetas psicólogos</title>
<style>:root{{--bg:#fff;--fg:#222;--mut:#666;--bd:#ddd}}
@media (prefers-color-scheme:dark){{:root{{--bg:#181818;--fg:#eee;--mut:#aaa;--bd:#333}}}}
body{{background:var(--bg);color:var(--fg);font-family:system-ui,sans-serif;margin:0}}
main{{max-width:1200px;margin:auto;padding:16px}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}}
figure{{margin:0}}img{{width:100%;border:1px solid var(--bd);border-radius:6px}}figcaption{{font-size:12px;color:var(--mut)}}
.sw{{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:middle;margin-right:4px;border:1px solid var(--bd)}}
table{{border-collapse:collapse}}td,th{{padding:4px 8px;border-bottom:1px solid var(--bd);text-align:left}}
.aviso{{border-left:4px solid #9E553D;padding:8px 12px;background:rgba(158,85,61,.08)}}</style></head><body><main>
<h1>Maquetas del pack de psicólogos: plantillas #1–#10</h1>
<p class="aviso"><b>Reglas del sector</b> (Código Deontológico del Psicólogo): sin testimonios de pacientes,
sin promesas de resultado, nº de colegiado visible y honorarios claros. Los textos son ejemplos editables.
🔴 Revisión por un adulto o un psicólogo colegiado antes de vender.</p>
<p>Tipografías: <b>{SERIF}</b> (titulares) y <b>{SANS}</b> (texto), gratuitas en Canva.</p>
<table><tr><th>Paleta</th><th>Fondo</th><th>Tinta</th><th>Acento</th><th>Suave</th></tr>{filas}</table>
<p>Idioma: <button data-f="all">Todos</button> <button data-f="es">ES</button> <button data-f="en">EN</button></p>
{''.join(tarjetas)}
</main><script>document.querySelectorAll('button[data-f]').forEach(b=>b.onclick=()=>
document.querySelectorAll('figure').forEach(f=>f.style.display=(b.dataset.f==='all'||f.dataset.lang===b.dataset.f)?'':'none'));</script>
</body></html>"""
    (AQUI / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
