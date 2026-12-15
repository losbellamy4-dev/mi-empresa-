# Día 29 — calibración de P(0 ventas)

Monte Carlo: 8000 corridas, semilla 42. Método y fuentes: cabecera de `dia29.py`.
**Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**

## 1. Probabilidad de canal muerto según la calibración

| Calibración | k (odds) | SEO | Redes | Etsy-ES | Etsy-EN | Hotmart |
|---|---|---|---|---|---|---|
| v5 (actual) | ×1.00 | 0.60 | 0.40 | 0.50 | 0.35 | 0.60 |
| P0 suelto = 35% | ×1.52 | 0.70 | 0.50 | 0.60 | 0.45 | 0.70 |
| P0 suelto = 44% | ×2.03 | 0.75 | 0.58 | 0.67 | 0.52 | 0.75 |
| P0 suelto = 55% | ×3.09 | 0.82 | 0.67 | 0.76 | 0.62 | 0.82 |

## 2. Efecto en el producto suelto y en la referencia (catálogo BB+2EN, oferta real)

| Calibración | Suelto: P(0 ventas) | Suelto: P(≥ 500 €) | **Ref: P(≥ 500 €)** | Ref: P(0 ventas) | Ref: mediana | Ref: media |
|---|---|---|---|---|---|---|
| v5 (actual) | 24.3% | 10.5% | **42.0%** | 7.1% | 362 € | 998 € |
| P0 suelto = 35% | 35.0% | 8.4% | **34.1%** | 13.7% | 226 € | 767 € |
| P0 suelto = 44% | 43.9% | 7.0% | **30.2%** | 20.3% | 170 € | 693 € |
| P0 suelto = 55% | 55.0% | 4.8% | **23.8%** | 31.3% | 65 € | 507 € |

## 3. Regla de la prueba Etsy-EN (Etsy-EN observado vivo; resto de canales puede morir)

| Techo V | Visitas en el mes 2 | v5 (actual) | P0 suelto = 35% | P0 suelto = 44% | P0 suelto = 55% |
|---|---|---|---|---|---|
| 100 | ≈ 86 | 27.7% | 21.3% | 18.3% | 14.1% |
| 150 | ≈ 130 | 36.5% | 29.6% | 28.0% | 21.4% |
| 200 | ≈ 173 | 46.7% | 41.8% | 37.3% | 32.5% |
| 300 | ≈ 259 | 64.7% | 60.4% | 57.2% | 54.4% |
| 400 | ≈ 346 | 77.3% | 74.3% | 73.5% | 70.0% |
| 500 | ≈ 432 | 85.5% | 84.1% | 83.6% | 81.3% |
| 700 | ≈ 605 | 94.2% | 93.4% | 93.1% | 92.4% |
| 1000 | ≈ 865 | 98.1% | 98.2% | 97.9% | 97.9% |
| **V para ≥ 50 %** | | **300** (≈ 259 en mes 2) | **300** (≈ 259 en mes 2) | **300** (≈ 259 en mes 2) | **300** (≈ 259 en mes 2) |

## Lectura
- Calibrar al 44 % de Gumroad multiplica las odds de muerte por ×2.03 y baja la referencia de **42.0% a 30.2%** (-11.8 pp).
- Con Etsy-EN ya observado vivo, la regla cambia poco: V para ≥ 50 % pasa de 300 a 300 visitas/mes en madurez. La prueba de Etsy-EN sigue siendo el dato que decide.
