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

## Día 2 — 2026-11-29 (Fase 1: Investigación)

*Nota: entre el día 1 (19-oct) y hoy no hubo sesiones registradas; se retoma desde `ESTADO.json`.*

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: demanda y competencia en español de L1, L2, L3, L5, L7, L8, L10, L11.
- Población objetivo con datos oficiales 2024-25: ESO 2.089.403 · Bachillerato 704.256 · Primaria 2.707.302 · docentes 792.378.
- Edad mínima verificada (actualizado en `02_PLATAFORMAS_Y_COSTES.md`): Etsy (titular 18+, de 13 a 17 años solo con un tutor como titular), Payhip (sin edad, pero exige Stripe/PayPal), Lemon Squeezy (exige capacidad legal), Gumroad (edad legal para contratar). En todas, la cuenta va a nombre del adulto.

**Decisiones**
- **L10 (Minecraft) descartada**: vender mods fuera del Marketplace aprobado choca con la EULA/Usage Guidelines.
- **L11 (flashcards EBAU) descartada como idea principal**: competencia gratis (Wuolah, StuDocu, StudySmarter) y el dueño aún no domina el temario.
- **L1 + L7 + L8 fusionadas** en "Kit de estudio ES". Es la candidata más fuerte: el dueño es el usuario objetivo y hay un hueco claro (planners adaptados al calendario escolar español: evaluaciones, LOMLOE, cuenta atrás de la PAU).
- L3 sigue viva: es la demanda mejor probada (elDiario.es, oct-2025: decenas de docentes venden por Instagram + Gumroad/eduki), pero tiene un problema de credibilidad.

**Aprendizaje honesto**
- El mayor enemigo de casi todas las ideas es **lo gratis** (Notion, Canva, Microsoft, Wuolah). El producto tiene que ser claramente más específico o más cómodo que la alternativa gratuita.
- Sin acceso a volúmenes de búsqueda, la demanda de hoy es cualitativa. Hay que cuantificarla antes de la puntuación final.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: generar 1-2 ideas nuevas donde la edad del dueño sea ventaja y cuantificar la demanda (Trends, autocompletado, reseñas). Después, puntuación formal P1–P6 y primer TAM/SAM/SOM del "Kit de estudio ES".
