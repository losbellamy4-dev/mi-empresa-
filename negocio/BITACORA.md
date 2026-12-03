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

## Día 2 — 2026-12-03 (Fase 1: Investigación)

*(Nota: la sesión anterior fue el 2026-10-19; la tarea programada no corrió entre medias. Se retoma sin pérdida de estado.)*

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: demanda, competencia y hueco de L1, L2, L3, L5, L11 (+ notas de L7, L8, L10), con fuentes.
- `investigacion/05_EDAD_Y_LICENCIAS.md`: Etsy permite vender a 13–17 años **con cuenta y datos de cobro del tutor** [V]; Gumroad exige edad legal para contratar; Sellfy 18+; Canva solo permite vender plantillas con contenido Pro como enlace.
- L10 (Minecraft) **descartada**: las guías oficiales prohíben vender mods.
- Primer borrador de TAM/SAM/SOM para L1: 2,79 M alumnos ESO+Bach [V] → SOM conservador 70–280 compradores/año [E].

**Hallazgo clave**
- No existe (que haya encontrado) ningún planner con el **calendario escolar de cada comunidad autónoma**. Los calendarios oficiales se publican en mayo–junio → el del curso 2027-28 encaja justo tras la entrega (15-may-2027) y antes del pico de vuelta al cole (agosto–septiembre de 2027).
- Combo candidato: **herramienta web gratis "tu calendario escolar + horario" (L7) → planner de pago localizado (L1) + guía de estudio de regalo (L8).**

**Aprendizaje honesto**
- En el extremo bajo de mi estimación, L1 NO llega a 500 €. Todo depende del canal de tráfico (Etsy + búsqueda + TikTok del propio dueño). Así lo tendrá que reflejar el simulador.
- L3, L5, L2 y L11 pierden puntos porque el comprador es un adulto que pide credibilidad profesional, o porque hay mucha competencia gratuita.
- Limitación: Etsy bloquea la lectura automática (HTTP 403), así que no se han podido contar reseñas directamente.

**Bloqueos**: ninguno. No hace falta nada del humano todavía.

**Primera tarea de mañana**: buscar una 3.ª finalista con otro ángulo (recursos para familias de ESO, FP o creadores jóvenes) y hacer la primera puntuación ponderada P1–P6.
