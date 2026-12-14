"""Día 29 (2026-12-13): calibración de P(0 ventas) — ¿es el modelo demasiado optimista?

Problema pendiente desde el Día 10 (investigacion/13_CANAL_MUERTO.md): con las
probabilidades de "canal muerto" del v5, UN producto suelto (inmobiliarias, web +
Etsy-ES) da P(0 ventas en 12 meses) ≈ 24 %. Datos externos:
  · Gumroad: 44 % de productos sin ninguna venta [S, Día 1; dato antiguo, 2020].
  · Etsy: ≈ 65 % de tiendas nunca vende [S débil, sin metodología, incluye abandonadas].
  · "89 % de productos de Gumroad a 0 €" (dev.to, 2026): NO es una medición; el dataset
    del que sale (InsightRaider, 146.271 productos) dice que al 91 % le FALTA el dato de
    ventas y que eso "no es evidencia de 0 ingresos" [S: insightraider.com/state-of-gumroad-2026].
    Se descarta como objetivo de calibración.
Objetivos de calibración para un producto suelto: 35 % (con canales trabajados),
44 % (Gumroad), 55 % (pesimista).

Método: se multiplica la "razón de probabilidades" (odds) de muerte de CADA canal por
un factor k (k = 1 es el v5). Así el orden entre canales se conserva y p sigue en (0, 1).
Se busca k por bisección para que el producto suelto dé cada objetivo, y con ese k se
recalculan:
  1) la referencia actual (dia21 `ref_0.5`: catálogo BB+2EN, un solo nivel, ancla 22 $);
  2) la regla de la prueba Etsy-EN (dia10 §2): con Etsy-EN observado vivo, ¿qué techo
     de visitas V hace falta para P(≥ 500 €) ≥ 50 %?

Uso:  python3 dia29.py [n] [semilla]  → resultados/dia29.md y .json
Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.
"""
import json
import math
import sys
from pathlib import Path

import dia8 as D8
import dia10 as D10
import dia20 as D20
import dia21 as D21

OBJETIVOS = [0.35, 0.44, 0.55]
VS = [100, 150, 200, 300, 400, 500, 700, 1000]


def escalar(pm, k):
    """Multiplica las odds de muerte de cada canal por k."""
    out = {}
    for c, p in pm.items():
        if p <= 0:
            out[c] = 0.0
            continue
        o = p / (1 - p) * k
        out[c] = o / (1 + o)
    return out


def pm_ref():
    return dict(D10.P_MUERTO["base"], etsy_en=D20.PM_EN)


def buscar_k(pz_solo, objetivo, n, semilla, lo=0.5, hi=20.0, iters=18):
    for _ in range(iters):
        mid = math.sqrt(lo * hi)
        p0 = D10.mc(pz_solo, n, semilla, escalar(pm_ref(), mid))["prob_0_ventas"]
        if p0 < objetivo:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 42
    out = Path(__file__).parent / "resultados"

    pz_solo = D10.registrar("d29_solo", D10.COMBOS["B_solo"][1])
    pz_ref = D21.piezas("d29r", 0.5)
    piezas_en = D8.COMBOS["BB+EN"][1]
    pz_v = {V: D10.registrar(f"d29_V{V}", piezas_en, ("log", V * 0.9, V * 1.1)) for V in VS}

    ks = [("v5 (actual)", 1.0)] + [(f"P0 suelto = {o:.0%}", buscar_k(pz_solo, o, n, semilla)) for o in OBJETIVOS]

    filas = []
    for etiqueta, k in ks:
        pm = escalar(pm_ref(), k)
        solo = D10.mc(pz_solo, n, semilla, pm)
        ref = D10.mc(pz_ref, n, semilla, pm)
        regla = []
        for V in VS:
            r = D10.mc(pz_v[V], n, semilla, pm, vivo_forzado=("etsy_en",))
            regla.append({"V": V, "prob_500": r["prob_500"], "mediana": r["mediana"]})
        v50 = next((f["V"] for f in regla if f["prob_500"] >= 0.5), None)
        filas.append({"etiqueta": etiqueta, "k": k, "p_muerto": pm, "solo": solo, "ref": ref,
                      "regla": regla, "V_p50": v50})

    md = ["# Día 29 — calibración de P(0 ventas)", "",
          f"Monte Carlo: {n} corridas, semilla {semilla}. Método y fuentes: cabecera de `dia29.py`.",
          "**Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**", "",
          "## 1. Probabilidad de canal muerto según la calibración", "",
          "| Calibración | k (odds) | SEO | Redes | Etsy-ES | Etsy-EN | Hotmart |", "|---|---|---|---|---|---|---|"]
    for f in filas:
        p = f["p_muerto"]
        md.append(f"| {f['etiqueta']} | ×{f['k']:.2f} | {p['seo']:.2f} | {p['red']:.2f} | {p['etsy_es']:.2f} | "
                  f"{p['etsy_en']:.2f} | {p['hotmart']:.2f} |")
    md += ["", "## 2. Efecto en el producto suelto y en la referencia (catálogo BB+2EN, oferta real)", "",
           "| Calibración | Suelto: P(0 ventas) | Suelto: P(≥ 500 €) | **Ref: P(≥ 500 €)** | Ref: P(0 ventas) | Ref: mediana | Ref: media |",
           "|---|---|---|---|---|---|---|"]
    for f in filas:
        s, r = f["solo"], f["ref"]
        md.append(f"| {f['etiqueta']} | {s['prob_0_ventas']:.1%} | {s['prob_500']:.1%} | **{r['prob_500']:.1%}** | "
                  f"{r['prob_0_ventas']:.1%} | {r['mediana']:.0f} € | {r['media']:.0f} € |")
    md += ["", "## 3. Regla de la prueba Etsy-EN (Etsy-EN observado vivo; resto de canales puede morir)", "",
           "| Techo V | Visitas en el mes 2 | " + " | ".join(f["etiqueta"] for f in filas) + " |",
           "|---|---|" + "---|" * len(filas)]
    for i, V in enumerate(VS):
        md.append(f"| {V} | ≈ {V * D10.F_MES2:.0f} | " +
                  " | ".join(f"{f['regla'][i]['prob_500']:.1%}" for f in filas) + " |")
    md.append("| **V para ≥ 50 %** | | " + " | ".join(
        (f"**{f['V_p50']}** (≈ {f['V_p50'] * D10.F_MES2:.0f} en mes 2)" if f["V_p50"] else "**> 1000**")
        for f in filas) + " |")

    base = filas[0]["ref"]["prob_500"]
    g = next(f for f in filas if "44" in f["etiqueta"])
    md += ["", "## Lectura",
           f"- Calibrar al 44 % de Gumroad multiplica las odds de muerte por ×{g['k']:.2f} y baja la referencia "
           f"de **{base:.1%} a {g['ref']['prob_500']:.1%}** ({(g['ref']['prob_500'] - base) * 100:+.1f} pp).",
           f"- Con Etsy-EN ya observado vivo, la regla cambia poco: V para ≥ 50 % pasa de "
           f"{filas[0]['V_p50']} a {g['V_p50']} visitas/mes en madurez. "
           "La prueba de Etsy-EN sigue siendo el dato que decide."]
    (out / "dia29.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "dia29.json").write_text(json.dumps({"n": n, "semilla": semilla, "filas": filas}, indent=1,
                                               ensure_ascii=False), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
