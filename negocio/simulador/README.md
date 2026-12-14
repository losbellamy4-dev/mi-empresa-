# Simulador ("gemelo digital")

- `simulador.py` — simulador de Fase 2. Ecuaciones en `../modelo/modelo.md`. Desde el Día 6 admite ajustes opcionales (elasticidad, nivel premium, escalera) sin cambiar los resultados de v1.
  `python3 simulador.py [n_corridas] [semilla]` → `resultados/resultados_fase2.md`, `.json`, `hist_*.svg`, `tornado_*.svg`.
- `ajustes.py` — (Día 6) prueba variantes de las ideas: precio, premium, escalera y catálogos (con cotas independiente y correlacionada).
  `python3 ajustes.py [n_corridas] [semilla]` → `resultados/ajustes_v2.md` y `.json` (≈ 12 s).
- `sim_preview.py` — vista previa del Día 4 (histórica; sobreestimaba A y C).

Solo usa la librería estándar de Python.
- `dia7.py` — (Día 7) sensibilidad de B y BB al rango de visitas de Etsy (v2 20–800, v3 10–400, estrés 5–200) y tornado del catálogo BB.
  `python3 dia7.py [n_corridas] [semilla]` → `resultados/dia7.md`, `.json` y `tornado_BB.svg` (≈ 7 s).
- `dia8.py` — (Día 8) ajuste de canal del catálogo BB: Etsy-ES, Hotmart, Etsy-EN y combinaciones, con prueba de estrés y tornado.
  `python3 dia8.py [n_corridas] [semilla]` → `resultados/dia8.md`, `.json` y `tornado_dia8.svg` (≈ 11 s).
- `dia9.py` (Día 9): umbral de corte para la prueba de Etsy-EN → `resultados/dia9.md`.
- `dia10.py` (Día 10): auditoría de P(0 ventas) con "canales muertos" (modelo v5) y regla de la prueba Etsy-EN recalculada → `resultados/dia10.md`.
- `dia12.py`–`dia14.py`, `dia20.py`: sensibilidad de canales muertos, oferta grande, sueltos (caníbal/aditivo) y oferta real de un solo nivel (referencia actual 42,0 %) → `resultados/dia12–14.md`, `dia20.md`.
- `dia21.py` (Día 22): estrés del 2.º sector (psicólogos en Etsy-EN ×0,3 / ×0) y aporte del 2.º sector → `resultados/dia21.md`.
- `dia29.py` (Día 29): calibración de P(0 ventas) frente al 44 % de Gumroad; **referencia conservadora actual 30,2 %** (42,0 % sin calibrar) → `resultados/dia29.md`.
