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

## Día 2 — 2026-12-09 (Fase 1: Investigación)

**Nota:** han pasado ~7 semanas desde el Día 1 (19-oct) sin sesiones registradas; se retoma exactamente donde se dejó.

**Avances**
- `investigacion/04_DEMANDA_COMPETENCIA.md`: competencia y precios en español para L1, L2, L3, L5, L11; datos de matrícula 2024-25 (ESO 2,09 M, Bach. 704 k, Primaria 2,71 M; Ministerio/La Moncloa).
- Edad mínima comprobada en los términos oficiales: Gumroad (≥13 + capacidad contractual), Payhip y Lemon Squeezy (sin cláusula de edad, B2B/verificación), Etsy (≥18), Stripe (tutor titular). Conclusión: todo cobro a nombre del adulto (confirma Día 1).
- `investigacion/05_PUNTUACION_PRELIMINAR.md`: primera puntuación ponderada.

**Decisiones**
- **L10 (Minecraft) descartada**: la EULA permite a Mojang retirar permisos de monetización sin aviso.
- **L3 casi descartada** (2,05/5): mucha oferta gratis de docentes, TpT se queda el 50 %.
- L1 y L7 se evalúan juntas (herramienta gratis como imán + pack de pago).

**Aprendizaje honesto**
- El competidor principal es **lo gratis** (Notion, Canva, blogs docentes), no otros vendedores.
- **Quién paga importa**: si el usuario es menor, paga el padre → peor conversión. Mejor comprador adulto.
- Precio típico de plantilla en español 2–8 € → ~100 ventas o ~10.000 visitas cualificadas para 500 €. Hay que pensar en packs de 15–30 €.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: volumen de búsqueda para las ideas vivas y explorar 1–2 ideas nuevas con comprador adulto.
