#!/usr/bin/env python3
"""Mockups del anuncio de Etsy del PACK DE PSICÓLOGOS (34 diseños + calendario 30 días, ES+EN) — Día 26.

Misma composición que `mockups_pack.py` (inmobiliarias), con la paleta «calma» del sector.
Genera html/psi_*.html (2700×2025 px, 4:3; lo importante en el cuadrado central x 337–2363)
y `node render.js` los pasa a png/.

Las 7 imágenes (Etsy admite hasta 10):
  1 portada            2 todo lo que incluye (10 tipos)     3 calendario de 30 días
  4 español E inglés   5 stories + destacadas               6 3 paletas
  7 qué recibes (lista + "textos pensados para la deontología")

Igual que el resto: son composiciones de referencia (los huecos de foto van en degradado).
Antes de reutilizar textos, el script aplica la MISMA lista de palabras prohibidas que
las maquetas (promesas, testimonios, urgencia) y se niega a generar si alguna aparece.
Uso:  python3 mockups_psi.py && node render.js
"""
import csv
import re
import sys
from html import escape
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SVG = AQUI.parent / "maquetas_psicologos" / "svg"
CAL = AQUI.parent / "calendario_psicologos" / "calendario_psi.csv"
OUT = AQUI / "html"
W, H = 2700, 2025
FONDO, TINTA, ACENTO = "#EEF0E8", "#2E3B32", "#5E7D62"   # paleta «calma»

# Palabras que no pueden aparecer en un anuncio de servicios sanitarios (Código Deontológico,
# arts. 51 y 54; publicidad sanitaria). Coherente con maquetas_psi.py / calendario_psicologos.py.
PROHIBIDAS = ["cura", "curar", "garantiza", "garantizado", "guarantee", "cure", "resultados garantizados",
              "results", "resultados", "testimonio", "testimonial", "solo hoy", "últimas plazas",
              "plazas limitadas", "date prisa", "hurry", "limited spots", "only today", "100% eficaz",
              "proven", "probado clínicamente", "clinically proven"]

TXT = {
    "en": {
        "t1": "Therapist Instagram Kit", "t1b": "34 Canva designs + 30-day posting calendar",
        "sub": "For psychologists & counselors · English & Spanish · 3 calm palettes",
        "badge": "EDIT IN CANVA · FREE ACCOUNT", "bil": "EN + ES",
        "all": "Everything in the bundle", "all_sub": "34 matching designs for a warm, professional profile",
        "tipos": ["Meet your therapist ×4", "Psychoeducation carousel (7)", "Quote ×3", "Myth vs. fact ×2",
                  "Practice FAQ ×4", "Awareness days ×3", "Wellbeing exercise ×2", "Availability stories ×2",
                  "Services ×1", "Highlight icons ×12"],
        "cal": "Never wonder what to post", "cal_sub": "A 30-day calendar that tells you which template to use each day",
        "cal_dia": "Day", "cal_mas": "+ 23 more days",
        "two": "Every design in English AND Spanish", "two_sub": "Serve bilingual clients with the same look",
        "st": "Stories & highlight icons", "st_sub": "FAQ and availability stories, plus 12 icons made for therapy practices",
        "pal": "3 calm color palettes", "pal_sub": "Sage · Lavender · Terracotta — or your own brand colors",
        "inc": "What you get",
        "inc_items": ["34 designs × 3 palettes (post, story, carousel)", "Every design in English and Spanish",
                      "30-day posting calendar (PDF, EN + ES)", "PDF with your Canva template links + quick guide",
                      "Sample texts written to respect professional ethics codes", "Free Canva account is enough"],
        "inc_note": "Digital download · nothing will be shipped · photos not included · not clinical advice",
        "es_lbl": "Spanish", "en_lbl": "English",
    },
    "es": {
        "t1": "Kit de Instagram para Psicólogos", "t1b": "34 diseños de Canva + calendario de 30 días",
        "sub": "Para psicólogos y terapeutas · español e inglés · 3 paletas serenas",
        "badge": "EDITA EN CANVA · CUENTA GRATIS", "bil": "ES + EN",
        "all": "Todo lo que trae el pack", "all_sub": "34 diseños a juego para un perfil cercano y profesional",
        "tipos": ["Preséntate ×4", "Carrusel de psicoeducación (7)", "Frase ×3", "Mito vs. realidad ×2",
                  "Preguntas frecuentes ×4", "Días de salud mental ×3", "Ejercicio de bienestar ×2",
                  "Stories de disponibilidad ×2", "Modalidades ×1", "Iconos de destacadas ×12"],
        "cal": "Se acabó pensar qué publicar", "cal_sub": "Un calendario de 30 días que te dice qué plantilla usar cada día",
        "cal_dia": "Día", "cal_mas": "+ 23 días más",
        "two": "Cada diseño en español E inglés", "two_sub": "Atiende a pacientes bilingües con la misma imagen",
        "st": "Stories e iconos de destacadas", "st_sub": "Stories de preguntas y disponibilidad, y 12 iconos pensados para una consulta",
        "pal": "3 paletas serenas incluidas", "pal_sub": "Calma · Lavanda · Terracota — o los colores de tu marca",
        "inc": "Qué recibes",
        "inc_items": ["34 diseños × 3 paletas (post, story y carrusel)", "Cada diseño en español e inglés",
                      "Calendario de publicación de 30 días (PDF, ES + EN)", "PDF con tus enlaces de Canva + guía rápida",
                      "Textos de ejemplo pensados para respetar el Código Deontológico", "Basta con una cuenta gratuita de Canva"],
        "inc_note": "Descarga digital · no se envía nada físico · fotos no incluidas · no es consejo clínico",
        "es_lbl": "Español", "en_lbl": "Inglés",
    },
}

# Nº de diseños por tipo (deben sumar 34; el carrusel cuenta como 1 diseño de 7 diapositivas,
# igual que en la guía del comprador) — se comprueba contra los SVG reales.
CUENTA = [4, 1, 3, 2, 4, 3, 2, 2, 1, 12]
SVG_POR_TIPO = [4, 7, 3, 2, 4, 3, 2, 2, 1, 12]
PREFIJOS = ["psi1", "psi2_", "psi3", "psi4", "psi5", "psi6", "psi7", "psi8", "psi9", "psi10"]


def validar():
    errores = []
    for l, t in TXT.items():
        texto = " ".join(v if isinstance(v, str) else " ".join(v) for v in t.values()).lower()
        for p in PROHIBIDAS:
            if re.search(r"\b" + re.escape(p) + r"\b", texto):
                errores.append(f"[{l}] palabra prohibida: «{p}»")
        if len(t["tipos"]) != 10:
            errores.append(f"[{l}] deben ser 10 tipos")
    if sum(CUENTA) != 34:
        errores.append(f"la cuenta de diseños suma {sum(CUENTA)}, no 34")
    # SVG reales en paleta calma/es (psi10 es una hoja con 12 iconos)
    nombres = sorted(p.stem for p in SVG.glob("*_calma_es.svg"))
    for pref, n in zip(PREFIJOS, SVG_POR_TIPO):
        if pref == "psi1":
            reales = [x for x in nombres if re.match(r"psi1[a-z]_", x)]
        elif pref == "psi10":
            reales = [None] * 12 if "psi10_calma_es" in nombres else []
        else:
            reales = [x for x in nombres if x.startswith(pref) and not x.startswith("psi10")]
        if len(reales) != n:
            errores.append(f"{pref}: se esperaban {n} SVG y hay {len(reales)} SVG")
    return errores


def svg(nombre):
    s = (SVG / nombre).read_text(encoding="utf-8")
    s = re.sub(r'<defs><pattern.*?</pattern></defs>', '', s)
    s = re.sub(r'fill="url\(#h[^)]*\)"', 'fill="url(#foto)"', s)
    s = re.sub(r'<text[^>]*opacity="\.55">[^<]*</text>', '', s)  # etiqueta "TU FOTO"
    grad = ('<defs><linearGradient id="foto" x1="0" y1="0" x2="0.4" y2="1">'
            '<stop offset="0" stop-color="#D5DCD2"/><stop offset=".55" stop-color="#ECE6DB"/>'
            '<stop offset="1" stop-color="#C2B4A2"/></linearGradient></defs>')
    s = re.sub(r'width="1080" height="(1350|1920|1080)"', 'width="100%" preserveAspectRatio="xMidYMid meet"', s, count=1)
    return s.replace('>', '>' + grad, 1)


def pagina(cuerpo):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{width:{W}px;height:{H}px;background:{FONDO};color:{TINTA};font-family:Montserrat,sans-serif;overflow:hidden;position:relative}}
h1,h2{{font-family:'Playfair Display',serif;margin:0;line-height:1.05}}
.post{{box-shadow:0 30px 70px rgba(0,0,0,.16);background:#fff;line-height:0}}
.badge{{display:inline-block;background:{ACENTO};color:#fff;font-weight:700;letter-spacing:6px;font-size:40px;padding:22px 44px;border-radius:60px}}
.centro{{position:absolute;left:337px;width:2026px}}
</style></head><body>{cuerpo}</body></html>"""


def post(nombre, w, extra=""):
    return f'<div class="post" style="width:{w}px;{extra}">{svg(nombre)}</div>'


def chip(txt, size=40):
    return (f'<span style="display:inline-block;background:{TINTA};color:#fff;font-weight:700;'
            f'font-size:{size}px;padding:14px 30px;border-radius:40px">{escape(txt)}</span>')


def p1_portada(t, l):
    fan = [("psi3a_lavanda", -16, 420, 900), ("psi2_1_calma", -8, 760, 820), ("psi1a_calma", 0, 1100, 780),
           ("psi4b_terracota", 8, 1440, 820), ("psi9_lavanda", 16, 1780, 900)]
    c = "".join(f'<div class="post" style="position:absolute;left:{x}px;top:{y}px;width:500px;'
                f'transform:rotate({r}deg)">{svg(f"{n}_{l}.svg")}</div>' for n, r, x, y in fan)
    c += (f'<div class="centro" style="top:80px;text-align:center"><h1 style="font-size:128px">{escape(t["t1"])}</h1>'
          f'<div style="font-size:62px;font-weight:600;margin-top:18px">{escape(t["t1b"])}</div>'
          f'<div style="font-size:42px;opacity:.75;margin-top:14px">{escape(t["sub"])}</div></div>'
          f'<div style="position:absolute;left:2120px;top:640px;transform:rotate(10deg)">{chip(t["bil"], 64)}</div>'
          f'<div class="centro" style="top:1870px;text-align:center"><span class="badge">{escape(t["badge"])}</span></div>')
    return pagina(c)


def p2_todo(t, l):
    ficheros = ["psi1b_calma", "psi2_1_lavanda", "psi3b_terracota", "psi4a_calma", "psi5a_lavanda",
                "psi6a_terracota", "psi7b_calma", "psi8a_lavanda", "psi9_terracota", "psi10_calma"]
    celdas = "".join(
        f'<div style="text-align:center">{post(f"{f}_{l}.svg", 340, "margin:0 auto")}'
        f'<div style="font-size:30px;font-weight:700;margin-top:18px;line-height:1.2">{escape(n)}</div></div>'
        for f, n in zip(ficheros, t["tipos"]))
    c = (f'<div class="centro" style="top:70px;text-align:center"><h2 style="font-size:104px">{escape(t["all"])}</h2>'
         f'<div style="font-size:44px;opacity:.75;margin-top:12px">{escape(t["all_sub"])}</div></div>'
         f'<div style="position:absolute;left:250px;top:440px;width:2200px;display:grid;'
         f'grid-template-columns:repeat(5,1fr);gap:40px 40px;align-items:start">{celdas}</div>')
    return pagina(c)


def p3_calendario(t, l):
    filas = list(csv.DictReader(CAL.open(encoding="utf-8")))[:7]
    col, idea = ("plantilla_en", "idea_en") if l == "en" else ("plantilla_es", "idea_es")
    lineas = "".join(
        f'<div style="display:flex;gap:30px;align-items:center;background:#fff;border-radius:24px;padding:22px 34px;'
        f'margin-bottom:18px;box-shadow:0 8px 24px rgba(0,0,0,.07)">'
        f'<div style="min-width:150px;font-weight:700;color:{ACENTO};font-size:38px">{t["cal_dia"]} {r["dia"]}</div>'
        f'<div><div style="font-weight:700;font-size:38px">{escape(r[col])}</div>'
        f'<div style="font-size:27px;opacity:.7;margin-top:6px">{escape(r[idea])}</div></div></div>' for r in filas)
    c = (f'<div style="position:absolute;left:337px;top:300px;width:1340px">{lineas}'
         f'<div style="font-size:36px;font-weight:600;opacity:.6;padding-left:34px">{escape(t["cal_mas"])}</div></div>'
         f'<div style="position:absolute;left:1780px;top:700px;width:590px">'
         f'<h2 style="font-size:92px">{escape(t["cal"])}</h2>'
         f'<p style="font-size:44px;line-height:1.4;opacity:.8">{escape(t["cal_sub"])}</p>'
         f'{chip("PDF · " + t["bil"])}</div>')
    return pagina(c)


def p4_bilingue(t, l):
    a, b = ("en", "es") if l == "en" else ("es", "en")
    lbl = {"es": t["es_lbl"], "en": t["en_lbl"]}
    c = (f'<div class="centro" style="top:90px;text-align:center"><h2 style="font-size:108px">{escape(t["two"])}</h2>'
         f'<div style="font-size:46px;opacity:.75;margin-top:14px">{escape(t["two_sub"])}</div></div>'
         f'<div class="centro" style="top:470px;display:flex;gap:90px;justify-content:center">'
         + "".join(f'<div style="text-align:center">{post(f"psi4a_calma_{x}.svg", 900)}'
                   f'<div style="margin-top:40px">{chip(lbl[x], 48)}</div></div>' for x in (a, b))
         + '</div>')
    return pagina(c)


def p5_stories(t, l):
    st = ["psi5c_calma", "psi5d_lavanda", "psi8a_terracota", "psi8b_calma"]
    c = (f'<div class="centro" style="top:80px;text-align:center"><h2 style="font-size:104px">{escape(t["st"])}</h2>'
         f'<div style="font-size:44px;opacity:.75;margin-top:12px">{escape(t["st_sub"])}</div></div>'
         f'<div style="position:absolute;left:240px;top:400px;display:flex;gap:36px">'
         + "".join(post(f"{s}_{l}.svg", 400, "border-radius:28px;overflow:hidden") for s in st)
         + f'</div><div style="position:absolute;left:1980px;top:560px">{post(f"psi10_lavanda_{l}.svg", 520)}</div>')
    return pagina(c)


def p6_paletas(t, l):
    c = (f'<div class="centro" style="top:300px;text-align:center"><h2 style="font-size:116px">{escape(t["pal"])}</h2>'
         f'<div style="font-size:46px;opacity:.75;margin-top:16px">{escape(t["pal_sub"])}</div></div>'
         f'<div class="centro" style="top:700px;display:flex;gap:60px;justify-content:center">'
         + "".join(post(f"psi3b_{p}_{l}.svg", 620) for p in ("calma", "lavanda", "terracota")) + '</div>')
    return pagina(c)


def p7_incluye(t, l):
    items = "".join(f'<li style="margin:0 0 30px;padding-left:80px;position:relative">'
                    f'<span style="position:absolute;left:0;color:{ACENTO};font-weight:700">✓</span>{escape(i)}</li>'
                    for i in t["inc_items"])
    c = (f'<div style="position:absolute;left:337px;top:470px;width:560px;transform:rotate(-4deg)" class="post">'
         f'{svg(f"psi1c_calma_{l}.svg")}</div>'
         f'<div style="position:absolute;left:1040px;top:380px;width:1330px">'
         f'<h2 style="font-size:120px;margin-bottom:56px">{escape(t["inc"])}</h2>'
         f'<ul style="list-style:none;padding:0;margin:0;font-size:46px;font-weight:600">{items}</ul>'
         f'<p style="font-size:34px;opacity:.65;margin-top:40px">{escape(t["inc_note"])}</p></div>')
    return pagina(c)


MOCKUPS = [("1_portada", p1_portada), ("2_todo", p2_todo), ("3_calendario", p3_calendario),
           ("4_bilingue", p4_bilingue), ("5_stories", p5_stories), ("6_paletas", p6_paletas),
           ("7_incluye", p7_incluye)]


def main():
    err = validar()
    if err:
        print("NO SE GENERA. Errores:\n  " + "\n  ".join(err))
        return 1
    OUT.mkdir(exist_ok=True)
    for l, t in TXT.items():
        for nombre, f in MOCKUPS:
            (OUT / f"psi_{nombre}_{l}.html").write_text(f(t, l), encoding="utf-8")
    print(f"{len(MOCKUPS) * len(TXT)} mockups HTML del pack de psicólogos en {OUT}")


if __name__ == "__main__":
    sys.exit(main())
