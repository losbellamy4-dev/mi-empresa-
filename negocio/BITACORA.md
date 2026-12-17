# BITÁCORA — Micro-negocio digital validado por simulación

Diario del proyecto. Una entrada por sesión. Fecha límite de entrega: 15 de mayo de 2027.

---

## Día 1 — 2026-10-19 (Fase 1: Investigación)

**Avances**
- Creada la estructura `/negocio/` (investigacion, modelo, simulador, web, entregables), `ESTADO.json` y esta bitácora.
- `investigacion/00_CRITERIOS.md`: 8 filtros obligatorios + 6 criterios de puntuación ponderados.
- `investigacion/02_PLATAFORMAS_Y_COSTES.md`: comisiones de Gumroad, Lemon Squeezy, Payhip, Etsy, TpT, Fiverr; restricciones de edad (Stripe exige tutor como titular si <18; Fiverr solo cuenta del tutor 13–17); benchmarks de conversión (2–6 % landing pages → supuesto conservador 1 %).
- `investigacion/01_PANORAMA_MODELOS.md`: 6 familias de modelos analizadas.
- `investigacion/03_LISTA_LARGA.md`: 12 ideas, 7 pasan el primer filtro.

**Decisiones**
- Todo cobro irá a nombre del adulto responsable (diseño desde el día 1).
- Descartada L4 (plantillas de facturación para autónomos): VeriFactu exige software certificado a autónomos desde 1-jul-2027.
- El hueco competitivo más claro es el **idioma español**; el riesgo principal es el **canal de tráfico** (sin audiencia, la web propia sola no vende).

**Aprendizaje honesto**
- La mediana de un creador en Gumroad ronda 70 $/año (dato 2020). 500 € está muy por encima de lo típico: el simulador deberá modelar una alta probabilidad de cero ventas si no hay canal de tráfico.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: validar demanda y competencia en español de L1 (planners de estudio), L3 (imprimibles educativos) y L5 (plantillas Canva para negocios locales).

---

## Día 2 — 2026-12-17 (Fase 1: Investigación)

> Nota: la sesión anterior fue el 2026-10-19; no hubo sesiones intermedias registradas. Se continúa donde se dejó.

**Avances**
- Nuevo `investigacion/04_DEMANDA_COMPETENCIA.md`: ronda 1 de demanda y competencia (con fuentes) para L1, L2, L3, L5, L11 y revisión de L10.
- Edad/plataformas verificadas: Etsy exige titular ≥ 18 (13–17 solo bajo cuenta del tutor); Payhip no fija edad en sus términos; Sellfy ≥ 18.
- Datos oficiales: 2.089.403 alumnos de ESO y 704.256 de Bachillerato (2024-25); 1,80 M empresas sin asalariados (DIRCE 2025), 1,83 M (DIRCE 2026).
- TAM/SAM/SOM preliminar para L1 y L5: SOM a 12 meses ≈ 200–1.800 € (L1) y 240–1.600 € (L5) — estimación, cruza los 500 € solo con un canal de tráfico.

**Decisiones**
- L10 (Minecraft) descartada por riesgo de plataforma.
- Ranking provisional: L1 > L5 > L2 > L11 (como línea de L1) > L3.

**Aprendizaje honesto**
- En L1 no apareció ningún planner específico para la ESO española (hueco real), pero el precio de mercado es muy bajo (≈ 1,3–2,5 € en Etsy) y abunda lo gratis. Quien paga son los padres.
- En L11 no se encontró ningún mazo Anki de pago para la PAU: hueco real, pero el dueño aún no ha cursado Bachillerato → riesgo de calidad.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: cuantificar demanda (búsquedas y reseñas top-5 en español) para L1/L5/L2 e identificar canales de tráfico gratuitos; empezar la matriz de puntuación P1–P6.
