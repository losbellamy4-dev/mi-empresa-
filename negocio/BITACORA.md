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

## Día 2 — 2026-12-05 (Fase 1: Investigación)

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md` (nuevo): tamaños oficiales de público (Ministerio, curso 2024-25: ESO 2.092.405 · Bachillerato 711.651 · Primaria 2.715.544 · profesorado 784.425), validación de demanda y competencia de L1, L2, L3, L5 y L11, TAM/SAM/SOM estimado de L1 y ranking provisional.
- Reglas de edad comprobadas: Etsy permite 13–17 solo con cuenta del padre/tutor; Gumroad exige edad legal para contratar; Lemon Squeezy y Payhip sin cláusula encontrada → se asume cuenta del adulto (coherente con la decisión del día 1).

**Decisiones**
- **L10 (Minecraft) descartada**: el EULA prohíbe vender mods/contenido sin acuerdo con Mojang.
- L3 y L5 bajan mucho: L3 compite con miles de fichas gratis de docentes (p. ej. Orientación Andújar, CC BY-NC-SA); L5 tiene precios derrumbados (packs de 400 plantillas a ~1,6 €).
- Ranking provisional: **L1 (3,65) > L2 (3,38)** > L11 (2,63) > L3 (2,35) > L5 (2,28). Falta una tercera finalista sólida.

**Aprendizaje honesto**
- SOM estimado de L1 para un recién llegado: 40–670 compradores/año → 160–4.000 € netos. Los 500 € caen dentro del rango pero no está asegurado; el factor decisivo es el **canal de tráfico**.
- No tengo acceso a volúmenes de búsqueda reales; las señales de demanda son indirectas. El simulador tendrá que usar rangos amplios.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: TAM/SAM/SOM de L2 con el nicho "finanzas para adolescentes" y canales de tráfico de L1 (studytok en español, Pinterest, Etsy).
