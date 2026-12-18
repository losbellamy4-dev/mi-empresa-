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

## Día 2 — 2026-12-18 (Fase 1: Investigación)

*Nota: entre el día 1 (2026-10-19) y hoy no hubo sesiones registradas; se retoma exactamente donde se dejó.*

**Avances**
- Nuevo `investigacion/04_DEMANDA_COMPETENCIA.md`: ronda 1 de demanda y competencia en español para L1, L2, L3, L5, L11 y revisión de L10.
- TAM de L1 con dato oficial: 2.089.403 alumnos de ESO + 704.256 de Bachillerato (curso 2024-25, La Moncloa). SOM conservador para un recién llegado: 55–170 compradores/año, lo que da ≈ 280–850 € → el umbral de 500 € solo se alcanza en la mitad alta.
- Edad mínima verificada: Etsy Payments 18+ [V], PayPal 18+ [V], Gumroad exige edad para contratar [S]. Conclusión firme: todo cobro a nombre del adulto.

**Decisiones**
- **L10 descartada**: el EULA de Minecraft prohíbe vender mods y el uso comercial de nada de Mojang.
- L2 y L11 pasan a baja prioridad.
- Candidatas fuertes por ahora: **L1+L7** (planner ESO-España + herramienta web gratis como imán de tráfico) y **L5** (plantillas Canva para negocios locales: el comprador tiene tarjeta y paga más). L3 sigue como tercera.

**Aprendizaje honesto**
- En L1, quien usa el producto (estudiante) no es quien paga (padres) → más fricción y precio aceptable bajo. El simulador debe tenerlo en cuenta.
- En las tres ideas hay mucha competencia **gratis** (Canva, Notion, Slidesgo, blogs docentes). El producto tiene que ganar por especificidad (sistema educativo español / sector concreto), no por existir.
- Me falta una señal de volumen de búsqueda: las señales de hoy son indirectas.

**Bloqueos**: ninguno. Nada requiere al humano todavía.

**Primera tarea de mañana**: señal de volumen de búsqueda (Google Trends / autocompletado) para L1 y L5, y TAM de L5 con datos del INE (DIRCE, microempresas por sector).
