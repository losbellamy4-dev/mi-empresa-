#!/usr/bin/env python3
"""Texto del anuncio de Etsy del PACK DE PSICÓLOGOS (ES y EN) — Día 26.

Valida antes de escribir:
  - límites de Etsy [S: ayuda de Etsy]: título ≤ 140 caracteres, 13 etiquetas únicas de ≤ 20 caracteres;
  - ninguna palabra de promesa/testimonio/urgencia (misma lista que mockups/mockups_psi.py);
  - el anuncio dice "34 diseños", coherente con la guía y los mockups.
Uso: python3 anuncio_psicologos.py  → escribe ANUNCIO_PSICOLOGOS.md
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "mockups"))
from mockups_psi import PROHIBIDAS  # noqa: E402

PRECIO = {"en": "22 $ (Etsy, ancla)", "es": "17 € (web propia, Payhip) · 22 $ en Etsy"}

A = {
    "titulo_en": "Therapist Instagram Templates Canva, 34 Posts Stories Carousel, Psychologist Counselor Social Media, 30 Day Calendar, Spanish",
    "titulo_es": "Plantillas Instagram para Psicólogos Canva, 34 Posts Stories y Carrusel, Calendario 30 Días, Español e Inglés, Consulta Psicología",
    "tags_en": ["therapist instagram", "psychologist canva", "counselor templates", "mental health posts",
                "therapy social media", "private practice", "therapist branding", "canva templates",
                "instagram stories", "spanish templates", "bilingual therapist", "content calendar",
                "wellness posts"],
    "tags_es": ["plantillas psicologo", "instagram psicologia", "canva psicologos", "redes consulta",
                "psicologa instagram", "plantillas canva", "salud mental posts", "terapeuta redes",
                "calendario redes", "stories psicologia", "carrusel instagram", "marca personal",
                "plantillas español"],
}

DESC_EN = """**A calm, professional Instagram for your practice — without spending your evenings designing.**

34 matching Canva designs for psychologists, therapists and counselors, every one in **English and Spanish**, plus a **30-day posting calendar** that tells you which template to use each day.

**What's inside (34 designs × 3 palettes):**
• Meet your therapist ×4 (one works without a photo)
• Psychoeducation carousel (7 slides, with a "this does not replace a consultation" closing slide)
• Quote ×3 · Myth vs. fact ×2 · Practice FAQ ×4 (post + story, with a clear fees field)
• Awareness days ×3 · Wellbeing exercise ×2 · Availability stories ×2 · Services ×1
• 12 highlight cover icons made for therapy practices
• 3 calm palettes: Sage, Lavender, Terracotta (or your brand colors)

**Written with professional ethics in mind:** the sample texts avoid promises of results, testimonials and pressure tactics, and every design has a space for your license number. You are still responsible for following the ethics code and advertising rules that apply to you.

**What you get:** a PDF guide with your Canva template links + quick-start steps, and the 30-day calendar (PDF, EN + ES). Click a link, the template opens in your own Canva account (a FREE account works), then edit text, colors and photos.

**Sizes:** post 1080×1350 px (4:5), story 1080×1920 px (9:16).

**Please note:** digital download, nothing will be shipped. Photos in the previews are placeholders and are NOT included. Sample texts are general examples, not clinical advice."""

DESC_ES = """**Un Instagram sereno y profesional para tu consulta, sin pasar las tardes diseñando.**

34 diseños de Canva a juego para psicólogos y terapeutas, cada uno en **español e inglés**, y un **calendario de 30 días** que te dice qué plantilla usar cada día.

**Qué incluye (34 diseños × 3 paletas):**
• Preséntate ×4 (uno funciona sin foto)
• Carrusel de psicoeducación (7 diapositivas, con cierre «No sustituye a una consulta profesional»)
• Frase ×3 · Mito vs. realidad ×2 · Preguntas frecuentes ×4 (post + story, con hueco de honorarios)
• Días de salud mental ×3 · Ejercicio de bienestar ×2 · Stories de disponibilidad ×2 · Modalidades ×1
• 12 iconos de destacadas pensados para una consulta
• 3 paletas serenas: Calma, Lavanda y Terracota (o los colores de tu marca)

**Pensado para el Código Deontológico:** los textos de ejemplo evitan promesas de resultados, testimonios y urgencias, y todos los diseños tienen hueco para tu nº de colegiado/a. La responsabilidad de cumplir el Código y la normativa de publicidad sanitaria de tu comunidad sigue siendo tuya.

**Qué recibes:** una guía en PDF con los enlaces a tus plantillas de Canva y los pasos para editarlas, y el calendario de 30 días (PDF, ES + EN). Abres el enlace, la plantilla se copia en tu cuenta de Canva (vale la GRATUITA) y cambias textos, colores y fotos.

**Formatos:** post 1080×1350 px (4:5), story 1080×1920 px (9:16).

**Importante:** producto digital, no se envía nada físico. Las fotos de las imágenes de muestra NO están incluidas. Los textos son ejemplos generales, no consejo clínico."""


def validar():
    err = []
    for l in ("en", "es"):
        t = A[f"titulo_{l}"]
        if len(t) > 140:
            err.append(f"título {l}: {len(t)} > 140")
        tags = A[f"tags_{l}"]
        if len(tags) != 13 or len(set(tags)) != 13:
            err.append(f"etiquetas {l}: deben ser 13 únicas (hay {len(set(tags))})")
        err += [f"etiqueta {l} > 20: «{x}» ({len(x)})" for x in tags if len(x) > 20]
        texto = " ".join([t, *tags, DESC_EN if l == "en" else DESC_ES]).lower()
        for p in PROHIBIDAS:
            # «results» aparece en la frase «avoid promises of results» como negación: se permite solo ahí.
            limpio = texto.replace("promises of results", "").replace("promesas de resultados", "")
            if re.search(r"\b" + re.escape(p) + r"\b", limpio):
                err.append(f"[{l}] palabra prohibida: «{p}»")
        if "34" not in t:
            err.append(f"título {l}: debe decir 34 diseños")
    return err


def main():
    e = validar()
    if e:
        print("NO SE ESCRIBE. Errores:\n  " + "\n  ".join(e))
        return 1
    out = ["# Anuncio de Etsy — Pack de psicólogos (ES + EN)", "",
           "> Generado por `anuncio_psicologos.py` (valida: título ≤ 140, 13 etiquetas únicas ≤ 20, "
           "sin palabras de promesa/testimonio/urgencia). No editar a mano: editar el script y regenerar.", "",
           "Imágenes: `mockups/png/psi_1…7_{en|es}.png` (en este orden). Precio: "
           f"EN {PRECIO['en']} · ES {PRECIO['es']}.", "",
           "🔴 Antes de publicar: un adulto (titular de la tienda) revisa el texto; y la revisión ética de un "
           "psicólogo colegiado prevista en `🔴_ACCION_REQUERIDA.md` §5.", ""]
    for l, nombre in (("en", "English (Etsy-EN)"), ("es", "Español (Etsy-ES / web)")):
        out += [f"## {nombre}", "",
                f"**Título ({len(A['titulo_' + l])}/140):** {A['titulo_' + l]}", "",
                "**13 etiquetas:** " + " · ".join(f"`{t}`" for t in A["tags_" + l]), "",
                "**Descripción:**", "", DESC_EN if l == "en" else DESC_ES, ""]
    (AQUI / "ANUNCIO_PSICOLOGOS.md").write_text("\n".join(out), encoding="utf-8")
    print("ANUNCIO_PSICOLOGOS.md escrito;", {k: len(v) for k, v in A.items() if k.startswith("titulo")})


if __name__ == "__main__":
    sys.exit(main())
