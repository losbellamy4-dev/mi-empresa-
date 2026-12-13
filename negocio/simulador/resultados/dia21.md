# Día 22 — estrés del 2.º sector: psicólogos en Etsy-EN

Monte Carlo: 8000 corridas, semilla 42; oferta real del Día 20 (un solo nivel, ancla 22 $ en Etsy-EN), p_muerto Etsy-EN 0.35, conversión Etsy-EN ×0.9; resto de canales en su valor base.
**Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**

| Caso | Descripción | **P(≥ 500 €)** | P(0 ventas) | Mediana | Media |
|---|---|---|---|---|---|
| `ref_0.5` | Referencia Día 20 (`un_nivel_ancla`): psicólogos Etsy-EN ×0,5 | **42.0%** | 7.1% | 362 € | 998 € |
| `psi_en_0.3` | Estrés: psicólogos Etsy-EN ×0,3 | **39.5%** | 7.6% | 328 € | 886 € |
| `psi_en_0.0` | Extremo: el pack de psicólogos no vende en Etsy-EN | **35.4%** | 7.1% | 280 € | 740 € |
| `psi_en_0.3_es_0.3` | Estrés doble: psicólogos ×0,3 en Etsy-EN y en Etsy-ES/web | **38.6%** | 7.2% | 314 € | 870 € |
| `solo_inmob` | Sin 2.º sector: solo inmobiliarias (Etsy-ES/web + Etsy-EN) | **32.2%** | 9.0% | 247 € | 664 € |

- Bajar psicólogos en Etsy-EN de ×0,5 a ×0,3 mueve P(≥ 500 €) **-2.5 pp**; quitarlo del todo en inglés, **-6.6 pp**.
- Aporte total del 2.º sector (todos los canales) frente a solo inmobiliarias: **+9.8 pp**.
