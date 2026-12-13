"""Día 22 (2026-11-30): estrés del 2.º sector — psicólogos en Etsy-EN con factor de demanda 0,3.

Motivo (Día 21, investigacion/17_ESPEC_PACK_PSICOLOGOS.md): en Etsy-EN los packs de
psicólogos/terapeutas de la competencia traen 100–200 diseños a 18–26 $; el nuestro trae 34
a 22 $. El catálogo `BB+2EN` (dia10.py) da a psicólogos un factor de demanda 0,5 en Etsy-EN;
aquí se prueba 0,3 (y 0,0 = el pack de psicólogos no vende nada en inglés), manteniendo
igual todo lo demás de la oferta real del Día 20 (`un_nivel_ancla`).
Factor de psicólogos en Etsy-ES/web: 0,5 en todos los casos (allí casi no hay competencia).

Uso:  python3 dia21.py [n] [semilla]  → resultados/dia21.md y .json
Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.
"""
import json
import sys
from pathlib import Path

import simulador as S
import dia10 as D10
import dia20 as D20


def piezas(etiqueta, f_psi_en, f_psi_es=0.5):
    lista = [(1.0, "etsy_es", False), (f_psi_es, "etsy_es", False), (1.0, "etsy_en", True)]
    if f_psi_en > 0:
        lista.append((f_psi_en, "etsy_en", True))
    pz = D10.registrar(f"d21_{etiqueta}", lista)
    for kc, mkt in pz:
        cfg = S.IDEAS[kc]
        cfg["params"].pop("f_premium", None)
        if mkt == "etsy_en":
            t, a, b = cfg["params"]["p_etsy"]
            cfg["params"]["p_etsy"] = (t, a * D20.CONV, b * D20.CONV)
            cfg["precio"] = cfg["premium"] = cfg["precio_ref"] = D20.P_ANCLA
    return pz


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 42
    out = Path(__file__).parent / "resultados"
    pm = dict(D10.P_MUERTO["base"], etsy_en=D20.PM_EN)
    casos = [
        ("ref_0.5", "Referencia Día 20 (`un_nivel_ancla`): psicólogos Etsy-EN ×0,5", piezas("r", 0.5)),
        ("psi_en_0.3", "Estrés: psicólogos Etsy-EN ×0,3", piezas("e3", 0.3)),
        ("psi_en_0.0", "Extremo: el pack de psicólogos no vende en Etsy-EN", piezas("e0", 0.0)),
        ("psi_en_0.3_es_0.3", "Estrés doble: psicólogos ×0,3 en Etsy-EN y en Etsy-ES/web", piezas("e33", 0.3, 0.3)),
        ("solo_inmob", "Sin 2.º sector: solo inmobiliarias (Etsy-ES/web + Etsy-EN)",
         [pz for i, pz in enumerate(piezas("si", 0.0)) if i != 1]),
    ]
    res = {}
    md = ["# Día 22 — estrés del 2.º sector: psicólogos en Etsy-EN", "",
          f"Monte Carlo: {n} corridas, semilla {semilla}; oferta real del Día 20 (un solo nivel, ancla 22 $ en Etsy-EN), "
          f"p_muerto Etsy-EN {D20.PM_EN}, conversión Etsy-EN ×{D20.CONV}; resto de canales en su valor base.",
          "**Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**", "",
          "| Caso | Descripción | **P(≥ 500 €)** | P(0 ventas) | Mediana | Media |", "|---|---|---|---|---|---|"]
    for k, desc, pz in casos:
        r = D10.mc(pz, n, semilla, pm)
        res[k] = {"desc": desc, **r}
        md.append(f"| `{k}` | {desc} | **{r['prob_500']:.1%}** | {r['prob_0_ventas']:.1%} | "
                  f"{r['mediana']:.0f} € | {r['media']:.0f} € |")
    ref = res["ref_0.5"]["prob_500"]
    md += ["", f"- Bajar psicólogos en Etsy-EN de ×0,5 a ×0,3 mueve P(≥ 500 €) "
           f"**{(res['psi_en_0.3']['prob_500'] - ref) * 100:+.1f} pp**; quitarlo del todo en inglés, "
           f"**{(res['psi_en_0.0']['prob_500'] - ref) * 100:+.1f} pp**.",
           f"- Aporte total del 2.º sector (todos los canales) frente a solo inmobiliarias: "
           f"**{(ref - res['solo_inmob']['prob_500']) * 100:+.1f} pp**."]
    (out / "dia21.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "dia21.json").write_text(json.dumps({"n": n, "semilla": semilla, **res}, indent=1, ensure_ascii=False),
                                    encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
