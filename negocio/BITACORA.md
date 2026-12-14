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

## Día 2 — 2026-12-14 (Fase 1: Investigación)

**Nota de calendario**: la sesión anterior fue el 2026-10-19 y no hay registro de sesiones intermedias, así que se perdieron unas 8 semanas. Para recuperarlas, la Fase 1 se cerrará en 1–2 sesiones más en lugar de alargarse.

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: demanda, competencia y precios de L1, L2, L3, L5, L7 y L11, con fuentes.
- `investigacion/05_TAM_SAM_SOM.md`: primer borrador de L1 (TAM 2,79 M de alumnos de ESO + Bachillerato, dato del Ministerio) y de L5 (2,70 M de empresas con ≤ 2 asalariados, dato del INE DIRCE 2025). SOM honesto: 50–300 ventas/año (L1) y 30–200 (L5).
- Edad mínima verificada en Etsy (de 13 a 17 años solo con el tutor como titular), Gumroad (mayoría de edad) e itch.io (adulto gestor). Payhip y Lemon Squeezy siguen sin confirmar, así que se asume 18+.

**Decisiones**
- **L10 descartada**: el EULA de Minecraft no permite vender mods ni add-ons.
- **L2 baja**: está saturada, los precios rondan 1–1,7 € y hay plantillas gratis de Microsoft.
- **L7 solo como imán de tráfico** gratuito para L1, porque ya hay muchas herramientas gratis con IA.
- Clasificación provisional: 1) L1+L7+L8, 2) L5, 3) L11 acotada o L3.

**Aprendizaje honesto**
- L1 tiene demanda real, pero el ticket es bajo (la competencia cobra 1,3–5,4 €). Llegar a 500 € netos exige unas 100–170 ventas. La variable crítica sigue siendo el **tráfico**.
- L5 es la demanda mejor probada (tiendas de Etsy con ~1.800–2.600 ventas), pero el dueño no tiene ventaja propia en ese nicho.

**Bloqueos**: ninguno. Todavía no hace falta nada del humano.

**Primera tarea de mañana**: puntuar formalmente L1, L5, L11 y L3 (P1–P6) y redactar el borrador de `FINALISTAS.md`.
