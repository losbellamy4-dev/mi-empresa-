#!/usr/bin/env python3
"""Maquetas SVG de referencia del pack de PSICÓLOGOS: plantillas #1, #2 y #4 · Día 23, 2026-12-04.

Especificación: ../../investigacion/17_ESPEC_PACK_PSICOLOGOS.md (§4 y §7.1: primero lo más distinto
de inmobiliarias). Reutiliza los ayudantes de ../maquetas/maquetas.py (foto, texto, logo, svg).

  #1 Preséntate / Meet your therapist ........ 4 diseños (A, B, C, D)
  #2 Carrusel de psicoeducación .............. 1 diseño de 7 diapositivas
  #4 Mito vs. realidad / Myth vs. fact ....... 2 diseños (A, B)
  → 7 maquetas (13 SVG por paleta e idioma) × 3 paletas × ES/EN = 78 SVG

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
from maquetas import SERIF, SANS, POST, foto, texto, logo, svg  # noqa: E402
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


PLANTILLAS = [
    ("1a", "#1 Preséntate / Meet your therapist — diseño A (foto lateral)", p1a),
    ("1b", "#1 Preséntate / Meet your therapist — diseño B (retrato circular)", p1b),
    ("1c", "#1 Preséntate / Meet your therapist — diseño C (sin foto)", p1c),
    ("1d", "#1 Preséntate / Meet your therapist — diseño D (foto arriba)", p1d),
] + [(f"2_{n}", f"#2 Carrusel de psicoeducación / Psychoeducation carousel — diapositiva {n}/7", carrusel(n))
     for n in range(1, 8)] + [
    ("4a", "#4 Mito vs. realidad / Myth vs. fact — diseño A (partido)", p4a),
    ("4b", "#4 Mito vs. realidad / Myth vs. fact — diseño B (tarjetas)", p4b),
]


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
            if clave.startswith("1") or clave.startswith("4"):
                assert escape(t["col"]) in s, f"{clave} {lang}: falta nº de colegiado"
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
        tarjetas.append(f'<section><h3>{escape(desc)} <small>1080×1350</small></h3><div class="g">{imgs}</div></section>')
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
<h1>Maquetas del pack de psicólogos: #1, #2 y #4</h1>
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
