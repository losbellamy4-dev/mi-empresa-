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

## Día 2 — 2026-12-10 (Fase 1: Investigación)

*Nota: entre el 19 de octubre y hoy no hubo sesiones registradas. Se retoma donde se dejó.*

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: señales de demanda y competencia en español para L1, L2, L3, L5, L7, L8, L10 y L11, con fuentes.
- Datos de mercado: ESO 2.089.403 alumnos (2024-25) y Bachillerato ~700.000 (Ministerio de Educación).
- Edad mínima verificada: Etsy exige titular 18+ y permite a menores de 13 a 17 solo bajo la cuenta del tutor; Gumroad pide "mayoría de edad para contratar"; Payhip exige PayPal o Stripe. Se confirma el diseño "todo a nombre del adulto".

**Decisiones**
- L10 (Minecraft) descartada: el EULA prohíbe vender los mods.
- L7 deja de ser producto de pago (hay muchas alternativas gratis con IA) y queda como imán de tráfico.
- L2 y L3 pasan a reserva por falta de ventaja del dueño y por credibilidad.
- Candidatas a finalista: **A** = ecosistema de estudio "de estudiante a estudiante" para la ESO española (planner + flashcards + guía); **B** = packs de Canva de nicho (por ejemplo, peluquerías) en Etsy. Falta definir C.

**Aprendizaje honesto**
- Lo genérico está comoditizado (Canva gratis + IA). Las únicas ventajas defendibles son la autenticidad (el dueño es el usuario), el nicho español y un canal propio.
- En L1 el comprador suele ser menor y quienes pagan son los padres: habrá fricción en la conversión. El simulador debe modelarlo.
- Limitación: hoy no tuve herramientas de volumen de búsqueda y Etsy bloquea la lectura directa (403). Las cifras de ventas de tiendas son [S].

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: definir la candidata C y hacer el TAM/SAM/SOM de A y B.
