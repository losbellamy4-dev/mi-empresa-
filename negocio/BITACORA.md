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

## Día 2 — 2026-12-08 (Fase 1: Investigación)

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: señales de demanda y competencia para L1, L2, L3, L5, L11, L10 con fuentes.
- Edades mínimas verificadas en `02_PLATAFORMAS_Y_COSTES.md`: **Etsy** permite vender a 13–17 años con el tutor como titular de la tienda y de los pagos; **Hotmart** solo 18+; **Gumroad** exige edad legal para contratar; **Sellfy** 18+.
- `investigacion/05_PUNTUACION_PRELIMINAR.md`: L1+ 3.55 · L2 3.05 · L5 2.90 · L3 2.75 (calculado con Python).

**Decisiones**
- Descartadas **L10** (Minecraft: permisos revocables, venta de mods solo en plataformas aprobadas) y **L11** (Anki PAU: examen competencial, temario por comunidad, mazos gratis).
- **L7** (generador de horarios) y **L8** (ebook) pasan a ser piezas de L1: imán de tráfico y bonus.

**Aprendizaje honesto**
- Los planners escolares tienen un pico muy fuerte en septiembre–octubre. Una entrega en mayo de 2027 cae en temporada baja → el simulador necesitará un factor estacional mensual, y quizá un producto de "repaso de finales/verano" para el lanzamiento.
- Etsy bloquea la lectura automática de sus búsquedas: no tengo recuentos de anuncios ni de ventas. Lo apunto como comprobación manual opcional (10 min), no como bloqueo.
- Hoy solo hay una idea claramente fuerte. No quiero rellenar las 3 finalistas con ideas débiles, así que mañana investigo dos candidatas nuevas (L13 planner docente, L14 Canva para academias).

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: investigar L13 y L14; después, TAM/SAM/SOM de L1 con datos del Ministerio.
