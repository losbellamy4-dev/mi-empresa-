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

## Día 2 — 2026-12-01 (Fase 1: Investigación)

**Avances**
- Nuevo `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: competencia, precios y señales de demanda de L1, L2, L3, L5, L7, L10, L11, con fuentes.
- Datos oficiales de mercado: 8,25 M alumnos no universitarios (2025-26), ≈ 2,09 M en ESO y ≈ 0,70 M en Bachillerato (previsión), 806.178 docentes, ≈ 342.000 matriculados en la PAU (2024).
- Verificada la edad mínima: **Etsy permite vender a 13–17 años con cuenta y supervisión del padre/madre/tutor**; Gumroad exige mayoría de edad; Payhip/Lemon Squeezy → asumir cuenta del adulto.
- Puntuación ponderada: **L1 3,65** · L3 3,35 · L11 3,05 · L2 3,05.

**Decisiones**
- Descartadas **L5** (Canva regala kits para negocios; megapacks baratos) y **L10** (la EULA de Minecraft prohíbe monetizar contenido).
- **L7** (generador de horarios) y **L8** (ebook) pasan a ser complementos de L1: herramienta gratuita como imán de tráfico y bonus.

**Aprendizaje honesto**
- No encontré ningún planner pensado específicamente para ESO/Bachillerato en España (trimestres, PAU, LOMLOE): es el hueco más claro. Pero los precios de mercado son bajos (2–8 €): para llegar a 500 € netos harán falta ≈ 70–150 ventas o paquetes con precio más alto.
- No tengo herramientas de volumen de búsqueda; las señales de demanda son cualitativas y así las he puntuado.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Ritmo**: las sesiones no están siendo diarias (19-oct → 1-dic). Para llegar al 15-may-2027, la Fase 1 debe cerrarse en la próxima sesión.

**Primera tarea de mañana**: desempatar L11/L2 (o fusionar L1+L11), cerrar TAM/SAM/SOM y redactar `FINALISTAS.md` con recomendación → abrir decisión para el humano.
