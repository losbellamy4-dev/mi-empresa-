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

## Día 2 — 2026-12-02 (Fase 1: Investigación)

*Nota: han pasado ~6 semanas desde el día 1 (la tarea no se ejecutó entre medias). Se retoma sin pérdida de contexto.*

**Avances**
- Nuevo `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: ronda 1 de demanda y competencia en español para L1, L3, L5, L11, con puntuación provisional.
- Datos oficiales para TAM/SAM/SOM: 2.089.403 alumnos de ESO (2024-25), 806.178 docentes no universitarios (2025-26), 1,80 M empresas sin asalariados en España (INE, 2025).
- Etsy: verificado que de 13 a 17 años se puede vender solo con cuenta del padre/tutor y datos financieros a su nombre → encaja con el diseño "todo a nombre del adulto".
- L10 (Minecraft) **descartada**: la EULA prohíbe ganar dinero con mods/contenido de Mojang fuera del Marketplace oficial.

**Decisiones / aprendizajes**
- Ranking provisional: **L5 (plantillas Canva por vertical para negocios españoles) 3,50** > **L1 (planners ESO/Bach) 3,35** > L11 2,50 > L3 2,45. L2 sin validar aún.
- L3 y L11 bajan: competencia gratuita masiva (portales de fichas, Wuolah, apps de IA que generan flashcards) y problema de credibilidad (F8).
- Hueco común: la mayoría de la oferta en español es latinoamericana (precios en MXN, vocabulario LatAm). Un producto pensado **para España** (calendario escolar/comercial español) es diferenciable.
- Riesgo de L1: precio bajo (2–7 €) y planners gratis en Canva → necesita bundle o volumen.

**Limitaciones**
- Etsy bloquea la lectura automática (403): no hay recuentos de ventas de competidores. Falta volumen de búsqueda.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: validar L2 y L7; elegir 2–3 verticales concretos para L5 y contar competidores en cada uno.
