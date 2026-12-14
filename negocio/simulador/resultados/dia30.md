# Día 30 — las tres finalistas con la misma calibración

Monte Carlo: 8000 corridas, semilla 42. Motor `dia10.mc` (canales muertos) + factores k del Día 29.
Cada producto, **suelto**, en web propia + Etsy-ES. **Estimaciones del modelo bajo supuestos [E] conservadores, NO garantías.**

## P(≥ 500 €) en 12 meses

| Producto | v5 (actual) | P0 suelto = 35% | P0 suelto = 44% | P0 suelto = 55% |
|---|---|---|---|---|
| A opositores (v1, 15 €) | 9.1% | 6.9% | 5.8% | 4.1% |
| A opositores 15 € + premium 24 € | 11.5% | 8.9% | 6.6% | 5.2% |
| B inmobiliarias (v1, 17 €) | 16.7% | 13.3% | 11.2% | 7.9% |
| B inmobiliarias 17 € + agencia 29 € | 19.8% | 15.0% | 12.5% | 9.0% |
| C estudiantes (v1) | 3.7% | 3.1% | 2.7% | 1.8% |
| **Ref. B catálogo BB+2EN (dia29)** | **42.0%** | **34.1%** | **30.2%** | **23.8%** |

## P(0 ventas) y mediana (calibración 44 %, la de referencia)

| Producto | P(0 ventas) | Mediana | Media |
|---|---|---|---|
| A opositores (v1, 15 €) | 40.7% | 22 € | 127 € |
| A opositores 15 € + premium 24 € | 41.1% | 24 € | 138 € |
| B inmobiliarias (v1, 17 €) | 38.8% | 35 € | 218 € |
| B inmobiliarias 17 € + agencia 29 € | 38.4% | 40 € | 244 € |
| C estudiantes (v1) | 37.3% | 15 € | 76 € |

## Lectura
- Orden con la calibración de referencia (44 %): B_niv > B > A_niv > A > C.
- Ningún producto suelto llega al 50 %. La única vía que se acerca es el catálogo de B con Etsy-EN, y solo cuando la prueba Etsy-EN confirme el tráfico (regla del Día 29).
