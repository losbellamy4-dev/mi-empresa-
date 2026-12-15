"""Día 30 (2026-12-14): aplica la calibración de P(0 ventas) del Día 29 a las TRES finalistas.

Motivo: la tabla de elección de `🔴_ACCION_REQUERIDA.md` comparaba A, B y C con cifras
de distintas versiones del modelo (A y C solo tenían v1/v2, sin "canales muertos" ni
calibración). Para que la elección sea justa, aquí se simulan los productos sueltos de
A, B y C con el MISMO motor (dia10.mc: canales muertos, cota correlacionada) y las
MISMAS calibraciones del Día 29 (k leído de resultados/dia29.json).

Cada producto se vende en web propia (SEO + redes) + Etsy-ES (como en v1). El catálogo
de referencia de B (BB+2EN) se copia de dia29 para comparar.

Uso:  python3 dia30.py [n] [semilla]  → resultados/dia30.md y .json
Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.
"""
import json
import sys
from pathlib import Path

import ajustes  # noqa: F401  (registra A_niv, B_niv en S.IDEAS)
import dia10 as D10
import dia29 as D29

PRODUCTOS = [
    ("A", "A opositores (v1, 15 €)"),
    ("A_niv", "A opositores 15 € + premium 24 €"),
    ("B", "B inmobiliarias (v1, 17 €)"),
    ("B_niv", "B inmobiliarias 17 € + agencia 29 €"),
    ("C", "C estudiantes (v1)"),
]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 42
    out = Path(__file__).parent / "resultados"
    d29 = json.loads((out / "dia29.json").read_text(encoding="utf-8"))
    ks = [(f["etiqueta"], f["k"], f["ref"]["prob_500"]) for f in d29["filas"]]

    res = {}
    for clave, nombre in PRODUCTOS:
        pz = [(clave, "etsy_es")]
        res[clave] = {"nombre": nombre, "por_k": [
            D10.mc(pz, n, semilla, D29.escalar(D29.pm_ref(), k)) for _, k, _ in ks]}

    md = ["# Día 30 — las tres finalistas con la misma calibración", "",
          f"Monte Carlo: {n} corridas, semilla {semilla}. Motor `dia10.mc` (canales muertos) + factores k del Día 29.",
          "Cada producto, **suelto**, en web propia + Etsy-ES. **Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**", "",
          "## P(≥ 500 €) en 12 meses", "",
          "| Producto | " + " | ".join(e for e, _, _ in ks) + " |", "|---|" + "---|" * len(ks)]
    for clave, r in res.items():
        md.append(f"| {r['nombre']} | " + " | ".join(f"{x['prob_500']:.1%}" for x in r["por_k"]) + " |")
    md.append("| **Ref. B catálogo BB+2EN (dia29)** | " + " | ".join(f"**{p:.1%}**" for _, _, p in ks) + " |")
    md += ["", "## P(0 ventas) y mediana (calibración 44 %, la de referencia)", "",
           "| Producto | P(0 ventas) | Mediana | Media |", "|---|---|---|---|"]
    i44 = next(i for i, (e, _, _) in enumerate(ks) if "44" in e)
    for clave, r in res.items():
        x = r["por_k"][i44]
        md.append(f"| {r['nombre']} | {x['prob_0_ventas']:.1%} | {x['mediana']:.0f} € | {x['media']:.0f} € |")
    orden = sorted(res, key=lambda c: -res[c]["por_k"][i44]["prob_500"])
    md += ["", "## Lectura",
           f"- Orden con la calibración de referencia (44 %): {' > '.join(orden)}.",
           "- Ningún producto suelto llega al 50 %. La única vía que se acerca es el catálogo de B con Etsy-EN, "
           "y solo cuando la prueba Etsy-EN confirme el tráfico (regla del Día 29)."]
    (out / "dia30.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "dia30.json").write_text(json.dumps({"n": n, "semilla": semilla, "ks": ks, "res": res},
                                               indent=1, ensure_ascii=False), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
