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

## Día 2 — 2026-12-19 (Fase 1: Investigación)

*Nota: han pasado dos meses desde la sesión anterior (19-oct). Se retoma donde se dejó.*

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: datos oficiales del Ministerio (ESO 2.092.405, Bachillerato 711.651, Primaria 2.715.544 alumnos; 784.425 docentes), competencia y precios de cada idea viva, y verificación de edad mínima en Etsy (vender con 13–17 años está permitido si el tutor es el titular) y Payhip (sin regla propia; aplican las de Stripe).
- TpT cambió sus condiciones en octubre de 2026 (Basic 29 $ + 55 %; Exclusive exige exclusividad) → no conviene para empezar.
- `investigacion/05_PUNTUACION_PRELIMINAR.md`: ranking provisional L1 (3,65) > L3 (3,35) > L2-adolescentes (3,15) > L11 (3,00).

**Decisiones**
- Descartadas **L10** (el EULA de Minecraft prohíbe ganar dinero con los mods) y **L5** (saturada y Canva da plantillas gratis).
- Reformulada L1: no un "planner genérico" (ya hay muchos gratis en Notion), sino un kit **adaptado al sistema español** (evaluaciones de ESO, medias, EBAU).
- Idea nueva: usar una herramienta web gratuita (L7, calculadora de nota media de la ESO) como imán de tráfico para L1. Las calculadoras de PAU ya existen; la de la ESO parece un hueco (sin verificar).

**Aprendizaje honesto**
- En todas las ideas hay competencia **gratuita**. Solo se cobra por algo más específico y listo para usar.
- No pude obtener volúmenes de búsqueda reales (requieren herramientas de pago) → será un supuesto conservador marcado en el simulador.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: verificar el hueco "calculadora nota media ESO" con varias búsquedas y calcular el TAM/SAM/SOM de L1 y L3.
