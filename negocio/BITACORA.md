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

## Día 2 — 2026-12-07 (Fase 1: Investigación)

**Avances**
- Nuevo `investigacion/04_DEMANDA_COMPETENCIA.md`: demanda, precios y competencia de L1, L2, L3, L5, L7, L11; tabla de edad mínima por plataforma; puntuación provisional.
- Datos oficiales de mercado: ESO 2.089.403, Bachillerato 704.256, Primaria 2.707.302 alumnos y 792.378 docentes en España (curso 2024-25, La Moncloa).
- Comisiones de TpT 2026 verificadas (Basic 29 $ + 55 %; Exclusive 59,95 $/año + 77,5 %).

**Decisiones**
- L10 (Minecraft) descartada: el EULA prohíbe vender mods; permisos revocables.
- Añadida L3b: recursos de español (ELE) para profesores de EE.UU. (~7,4 M alumnos K-12 de español; dato antiguo). Es la mayor demanda *pagadora* encontrada, pero muy competida.
- L11 y L7 pasan a "imán gratuito", no producto principal.

**Aprendizaje honesto**
- Pregunta clave: *¿quién tiene la tarjeta?* Los alumnos (público donde el dueño tiene ventaja) no pagan y tienen mucha alternativa gratis; los adultos (docentes, negocios) sí pagan, pero ahí el dueño tiene menos credibilidad.
- Ninguna idea pasa de 3/5 todavía. No hay una ganadora clara: no conviene forzar finalistas antes de tiempo.
- Confirmado: todas las plataformas exigen cuenta de adulto → todo a nombre del tutor.

**Bloqueos**: ninguno. Nada requiere al humano todavía. (Nota: minecraft.net dio error 503; no afecta porque L10 está descartada.)

**Primera tarea de mañana**: contar reseñas de los 10 primeros resultados en TpT ("Spanish games", "Spanish culture") y Etsy España ("planner estudiante"); empezar `05_TAM_SAM_SOM.md`.
