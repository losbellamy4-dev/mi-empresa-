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

## Día 2 — 2026-10-20 (Fase 1: Investigación)

**Avances**
- `investigacion/04_DEMANDA_Y_COMPETENCIA.md`: competencia y señales de demanda de L1, L2, L3, L5, L7 y L11, con fuentes.
- Datos oficiales de mercado: 2,09 M alumnos de ESO + 0,70 M de Bachillerato (2024-25); 3,31 M empresas activas en España, 1,80 M sin asalariados (INE DIRCE 2025).
- Cálculo de ventas y visitas necesarias para 500 € netos por idea (de 45 ventas/≈4.500 visitas en L5 a 196 ventas/≈20.000 visitas en productos de 4 € en Etsy).
- Edad mínima: Etsy permite vender a menores de 13–17 con la cuenta y la supervisión del tutor [V]. Gumroad, Lemon Squeezy y Payhip → cuenta del adulto.

**Decisiones**
- L10 (Minecraft) descartada por riesgo de licencia (decisión conservadora).
- L7 no se valora como negocio propio, sino como imán de tráfico gratuito para L1.
- L3 y L2 bajan de prioridad por la competencia gratuita fuerte (Orientación Andújar, Microsoft/Google).

**Aprendizaje honesto**
- El precio de referencia en español es muy bajo (0,99–5 €). El problema no es el producto, sino el **tráfico**: un ticket bajo exige 10.000–20.000 visitas. Esto favorece ideas de ticket alto (L5).
- Etsy y minecraft.net bloquearon el acceso directo; sigo sin volúmenes de búsqueda reales. Es el hueco principal para dar un SOM fiable.

**Bloqueos**: ninguno que requiera al humano.

**Primera tarea de mañana**: buscar volúmenes de búsqueda reales (Trends, autocompletado, artículos SEO) para "plantillas instagram [oficio]" y "planner estudiante"; identificar los verticales de plantillas para negocios que más venden.

---

## Día 3 — 2026-10-21 (Fase 1: Investigación)

**Avances**
- Continuidad: esta sesión arrancó con el estado del Día 1. Encontré el Día 2 en otra rama (`claude/confident-tesla-lauy9y`) y lo integré. Añadí una nota de continuidad al `README.md`.
- `investigacion/05_SENALES_BUSQUEDA_Y_TAM.md`: medí demanda con el autocompletado de Google (script reproducible y datos brutos en `investigacion/datos/`).
- Primer TAM/SAM/SOM: L5-inmobiliarias 112–559 €, L1+L7 71–355 €, L13 265–795 € (SOM en 7–12 meses, supuestos conservadores marcados [E]).
- Licencia de Canva verificada: se pueden vender plantillas propias; con elementos Pro, solo como enlace de plantilla.

**Decisiones**
- **Nueva idea L13: planificador de estudio para opositores.** El comprador es un adulto con dinero, la necesidad dura años, hay competencia escasa en 10–20 € y comparte motor con L7.
- **L5 se estrecha a inmobiliarias.** Ninguna búsqueda "plantillas instagram [oficio]" tiene autocompletado; "plantillas inmobiliarias" tiene 10 variantes.

**Aprendizaje honesto**
- La demanda de estudiantes está muy orientada a "gratis": encaja mejor como imán de tráfico que como fuente de ingresos.
- Ninguna idea llega a 500 € en su rango bajo. El parámetro decisivo será la tasa de captura, y el simulador debe tratarla como distribución.

**Bloqueos**: ninguno que requiera al humano.

**Primera tarea de mañana**: buscar datos reales para los % de SAM (uso de herramientas digitales entre opositores, inmobiliarias en Instagram) y hacer la puntuación formal P1–P6 de las tres candidatas.

---

## Día 4 — 2026-10-23 (Fase 1 → cierre; esperando elección)

**Avances**
- Continuidad: arrancó con el estado del Día 1; integré el Día 3 (`ise0l1`, que ya contenía el Día 2) por fast-forward.
- Datos reales de opositores [S] (OpositaTest 2025/2026): la mitad prepara por libre, gasto medio de 81 €/mes, el 52 % trabaja a jornada completa, el 84 % hace test online y el 27 % usa IA.
- Competencia de L13: el kit de PreparaOposiciones es **gratis** (cebo para una suscripción), OpoPlan de OpositApp es freemium y Redopositor cuesta 49–79 €. El hueco está en una herramienta de 12–19 € sin suscripción.
- Competencia de L5-inmobiliarias: pack de 21 posts a 12 $ en Gumroad, kits en Etsy de 11–46 €, plantillas gratis de Canva y SocialPilot. No encontré ningún dato sectorial de uso de redes.
- **`investigacion/FINALISTAS.md` v1**: A opositores 3,50 · B inmobiliarias 3,35 · C estudiantes 3,05. Recomiendo A.
- **Vista previa de simulación** (`simulador/sim_preview.py`, solo librería estándar): P(≥ 500 € en 12 meses) ≈ A 42 % · B 35 % · C 23 %. **Las tres medianas quedan por debajo de 500 €.**

**Decisiones**
- Se cumple el criterio de salida de Fase 1 → 🔴 decisión pendiente del humano (`🔴_ACCION_REQUERIDA.md`). No se bloquea: la Fase 2 se prepara en paralelo.
- El SAM de L13 baja de 30.000 a 15.000–45.000 al descontar a quienes ya tienen el plan de su academia.

**Aprendizaje honesto**
- Con supuestos razonables, lo más probable es **no** llegar a 500 €. El tráfico es la variable dominante. La Fase 2 debe acotarla con datos, y el producto tiene que diseñarse para conseguir tráfico (generador gratis, SEO), no solo para vender.

**Bloqueos**: elección de idea (🔴 humano). No impide trabajar.

- Extra: `investigacion/06_BENCHMARKS_FASE2.md` con conversión en Etsy (1–3 %), embudo gratis→pago (≈0,35 % de visita a pago) y retraso del SEO (4–6 meses). **La vista previa probablemente sobreestima A y C**: lo corregirá el simulador de Fase 2.

**Primera tarea de mañana**: comprobar `RESPUESTA_HUMANO.md` en todas las ramas; si no hay, escribir `modelo/modelo.md` (embudo de dos etapas y retraso SEO) para las tres ideas.

---

## Día 5 — 2026-10-25 (Fase 2: modelo y simulador · elección pendiente)

**Avances**
- Continuidad: la sesión arrancó otra vez desde el Día 1. Integré el Día 4 (`fnmjjw`) por fast-forward. `odi82r` y `kmq0em` son Días 2 duplicados de otras sesiones y los descarté. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- `investigacion/07_BENCHMARKS_TRAFICO.md`: CTR por posición (la 1.ª bajó al ≈ 19 % por los resúmenes de IA), anécdotas de Pinterest y de tiendas Etsy nuevas (≈ 380 visitas/mes y 1,5 % de conversión en un caso).
- `modelo/modelo.md` v1: tres canales (SEO con retraso de 3–6 meses, redes del dueño con abandono, Etsy), embudo de dos etapas, estacionalidad, comisiones e IVA.
- `simulador/simulador.py` (Python estándar): escenarios, Monte Carlo de 20.000 corridas, tornado, correlación de rangos y gráficas SVG en `simulador/resultados/`. Tarda unos 4 s.
- `modelo/VEREDICTO.md` v1 (provisional).

**Resultados (estimaciones, no garantías)**
- P(≥ 500 € en 12 meses): **A 22 % · B 39 % · C 9 %**. Caso base: A 151 €, B 262 €, C 79 €. **Ninguna idea llega en el caso base.**
- Primera corrida: B 55 % frente a A 7 %, pero la comparación no era justa (A no tenía canal Etsy y el rango de Etsy de B era alto). Corregido: A con Etsy y el rango de B bajado a 20–800 visitas/mes.

**Decisiones**
- La recomendación cambia de A a **B**, aunque A sigue siendo una alternativa razonable. Actualizado el 🔴.
- Según la regla de la Fase 2, toca **ajustar la idea** antes de construir, no avanzar a la Fase 3.

**Aprendizaje honesto**
- La vista previa del Día 4 sobreestimaba A por el doble. El canal que da ventas pronto (Etsy) pesa más que el SEO en un horizonte de 12 meses.

**Bloqueos**: elección de idea (🔴 humano). Recomendado: cambiar la rama por defecto del repo para que cada sesión arranque con el último estado.

**Primera tarea de mañana**: simular los ajustes (ticket más alto, catálogo A+B, producto escalera en Etsy) y escribir el VEREDICTO v2.

---

## Día 6 — 2026-10-27 (Fase 2: ajustes de idea · elección pendiente)

**Avances**
- Continuidad: la sesión volvió a arrancar en el Día 1. Integré el Día 5 (`bb8zsu`) en `wrrkun` por fast-forward. `nksbhx` (26-oct) es otro Día 2 duplicado, el tercero. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- `simulador.py`: ganchos opcionales de elasticidad precio-conversión, nivel premium y escalera en Etsy. Comprobado que, sin ellos, los resultados de v1 salen idénticos.
- `simulador/ajustes.py`: 8 variantes de A/B y dos catálogos (A+B y B en dos sectores), cada uno con cota independiente y cota correlacionada.
- `investigacion/08_BENCHMARKS_AJUSTES.md`: elasticidad, tripwire/upsell y entrega y licencia de plantillas de Canva en Etsy. Todas las fuentes son de proveedores, así que se usaron por su lado conservador.
- `modelo/modelo.md` §7 y `modelo/VEREDICTO.md` v2.

**Resultados (estimaciones, no garantías)**
- Subir el precio único **empeora** el resultado: A 22 → 18 %, B 39 → 29 %. La escalera de 4 € también: B 39 → 27 %, porque canibaliza el pack.
- El nivel premium ayuda poco: B 39 → **43 %**, A 22 → 25 %.
- Un catálogo de dos productos roza el umbral. **B en dos sectores:** caso base 452 €, mediana MC 615 €, **P(≥ 500 €) 58 %** (correl.) / 69 % (indep.). A + B: 62 % / 72 %, pero con mucho más trabajo.

**Decisiones**
- La recomendación se concreta: **B como catálogo por sectores** (primero inmobiliarias, luego un segundo sector), con precios de 17 € y 29 €. Actualizado el 🔴.
- Veredicto v2: un producto suelto no pasa; el catálogo pasa por poco en la mediana del Monte Carlo, aunque no en el escenario base determinista. Se puede preparar la Fase 3 con esa condición, en cuanto el humano elija.

**Aprendizaje honesto**
- La palanca no es el precio, sino **tener más oportunidades de tráfico** (más productos de nicho). El riesgo que el modelo no ve es el doble trabajo de mantener dos productos.

**Bloqueos**: elección de idea (🔴 humano). La rama por defecto sigue en el Día 1 y provoca sesiones duplicadas (🔴, recomendado).

**Primera tarea de mañana**: acotar `etsy_max` de B con datos gratuitos (autocompletado de Etsy, nº de anuncios y reseñas) y elegir con datos el segundo sector.

---

## Día 7 — 2026-10-29 (Fase 2: acotar el canal Etsy · elección pendiente)

**Avances**
- Continuidad: otra vez se arrancó en el Día 1. Integré `wrrkun` (Día 6) en `e2k4ce` por fast-forward. `smd1j5` (28-oct) es el cuarto Día 2 duplicado. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- Etsy bloquea la consulta automática (403 y captcha): no se pudieron contar anuncios ni reseñas. Recurrí a señales indirectas.
- `investigacion/09_ETSY_Y_SEGUNDO_SECTOR.md`: en las búsquedas en español no aparece Etsy, solo Canva gratis, Hotmart y Gumroad. Etsy en inglés está saturado. Tamaños de sector: 60.683 inmobiliarias, 47.396 psicólogos sanitarios, ≈ 72.300 peluquerías y centros de estética.
- Autocompletado de 35 consultas en `investigacion/datos/autocompletado_2026-10-29*.json`.
- `simulador/dia7.py`: tres rangos de Etsy y tornado del catálogo BB. `modelo/VEREDICTO.md` v3.

**Resultados (estimaciones, no garantías)**
- Con Etsy conservador (10–400): **B 43 → 28 %**, **BB 58 → 42 %** (base 275 €, mediana 408 €). Con la prueba de estrés (5–200), BB baja al 29 %.
- Tornado BB: `etsy_max` (141–843 €) > `seo_max` > `p_etsy` > `p_directa`.

**Decisiones**
- El 2.º sector de B es **psicólogos** (búsquedas explícitas de "plantillas canva para psicologos", poca competencia en español y precios de unos 30 $), con fisioterapia en reserva. Descartados estética (Hotmart saturado y barato) y restaurantes (casi todo "gratis" y otro producto).
- Veredicto v3: **NO**. Antes de la Fase 3 hay que ajustar el **canal**.

**Aprendizaje honesto**
- El Día 6 rozaba el umbral solo porque suponía mucho tráfico en Etsy. Al acotarlo con lo que se sabe, el negocio vuelve a quedarse por debajo. Mejor descubrirlo ahora que tras meses construyendo.

**Bloqueos**: elección de idea (🔴). Rama por defecto aún en el Día 1 (🔴 urgente: 4 sesiones perdidas).

**Primera tarea de mañana**: investigar Hotmart como canal (comisiones, titular adulto, tráfico del marketplace) y Etsy en inglés; añadirlos al simulador y compararlos con BB v3.

---

## Día 8 — 2026-11-12 (Fase 2: ajuste de canal · elección pendiente)

**Avances**
- Continuidad: **del 30-oct al 11-nov, 14 sesiones** arrancaron desde el Día 1 y rehicieron el Día 2 (ramas 5nedo3, mrt3hf, 10ufax, v0nom2, 75rio6, mlwmb4, a9xscj, 39cwu6, sozpm1, ws1gcz, afawuz, 6vnqfh, q1wsc1 y otras). Integré `e2k4ce` (Día 7) en `2loft6` por fast-forward. No hay `RESPUESTA_HUMANO.md` en ninguna rama. Aviso enviado al dueño.
- `investigacion/10_CANALES_HOTMART_ETSY_EN.md`: Hotmart cobra 9,9 % + 1,00 € (desde 21-sep-2026), exige titular 18+ y no publica datos de tráfico orgánico; es un canal de afiliados. Etsy-EN: mercado grande; una tienda nueva de 2026 para agentes inmobiliarios muestra 24 ventas en 3 meses.
- `simulador.py`: canal de marketplace configurable (`mkt="hotmart"`, con fracción de ventas por afiliados). Comprobado que los casos base de v3 salen idénticos (303/452/185 €).
- `simulador/dia8.py`: 8 combinaciones de canal + tornado. `modelo/VEREDICTO.md` v4.

**Resultados (estimaciones, no garantías)**
- BB con Etsy-ES (ref.): 42 %. Hotmart en su lugar: 32 %. Etsy-ES + Hotmart: 50 %.
- **BB + inmobiliarias en Etsy-EN: 66 %, base 603 €, mediana 789 €.** Todo junto: 68 %. Estrés Etsy-EN (10–500): 52 %, base 375 €.

**Decisiones**
- Veredicto v4: **SÍ condicionado**. Recomendación de canal: web ES (Payhip) + Etsy con anuncios ES/EN. Hotmart, opcional y más tarde.
- Condición para la Fase 3: validar Etsy-EN con pocos anuncios antes de construir todo el catálogo.

**Aprendizaje honesto**
- Lo que cambia el resultado no es el producto ni el precio, sino **ir a donde ya están los compradores** (Etsy en inglés). Pero el supuesto se apoya en un único caso visible, y por eso la prueba de estrés baja al 52 %.

**Bloqueos**: elección de idea (🔴). Rama por defecto aún en el Día 1 (🔴 urgente: ya son 18 sesiones perdidas).

**Primera tarea de mañana**: plan de validación de Etsy-EN (anuncios, métricas y umbral de corte), lista de las 10 plantillas del pack inmobiliarias ES/EN y esqueleto de la web en `/negocio/web/`.

---

## Día 9 — 2026-11-16 (Fase 2→3: preparar la validación · elección pendiente)

**Avances**
- Continuidad: esta sesión volvió a arrancar en el Día 1. Integré `2loft6` (Día 8) en `9sf6u8` por fast-forward. El 13, 14 y 15 de noviembre hubo **3 Días 2 duplicados más** (`uph903`, `1zg9sz`, `lfcc0k`): ya son **21 sesiones perdidas**. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- Nuevo: abrí un **PR borrador de esta rama hacia la rama por defecto**. Si se fusiona (un clic), las próximas sesiones arrancarán desde aquí.
- `simulador/dia9.py` → `resultados/dia9.md`: barrido del techo de visitas de Etsy-EN (V) para el catálogo BB+EN.
- `investigacion/11_PLAN_VALIDACION_ETSY_EN.md`: 5 anuncios en inglés (≈ 1 $), métricas cada 2 semanas y regla de decisión en el mes 2.
- `investigacion/12_ESPEC_PACK_INMOBILIARIAS.md`: las 10 plantillas (≈ 38 diseños por idioma), el pack agencia y el orden de construcción.
- `web/`: esqueleto v0 de la landing (index + borrador legal), adaptado a móvil y modo oscuro, con los botones de compra desactivados (🔴).

**Resultados (estimaciones, no garantías)**
- P(≥ 500 €) del catálogo BB+EN: 42 % con V = 10, **52 % con V = 75**, **65 % con V = 150** (caso base 501 €), 83 % con V = 300.
- Regla: con ≥ 130 visitas de los 5 anuncios en el mes 2 → seguir; 65–129 → ajustar; 25–64 → repensar canal; < 25 → Etsy-EN no aporta.

**Aprendizaje honesto**
- Revisando los resultados veo que **P(0 ventas) ≈ 0 %** en todas las combinaciones. Choca con el dato del Día 1 (el 44 % de productos de Gumroad no vende nada). El modelo probablemente da por seguro algo de tráfico de SEO y redes. Lo reviso mañana, porque podría estar inflando todas las probabilidades.

**Bloqueos**: elección de idea (🔴). La rama por defecto sigue en el Día 1 (🔴 urgente, ahora con un PR para arreglarlo en un clic).

**Primera tarea de mañana**: auditar el supuesto de P(0 ventas) (añadir un "canal muerto" con cierta probabilidad) y volver a correr dia8/dia9. Después, textos ES/EN de los 5 anuncios de prueba.

---

## Día 10 — 2026-11-17 (Fase 2: auditoría del simulador · elección pendiente)

**Avances**
- Continuidad: esta sesión también arrancó en el Día 1 (rama `2hgi05`). Integré `9sf6u8` (Día 9) por fast-forward. No hay `RESPUESTA_HUMANO.md` en ninguna rama. El PR #1 sigue abierto y sin fusionar.
- **Auditoría de P(0 ventas)** (`investigacion/13_CANAL_MUERTO.md`, `simulador/dia10.py` → `resultados/dia10.md`): cada canal (SEO, redes, Etsy-ES, Etsy-EN, Hotmart) puede quedarse en **0 visitas** con una probabilidad basada en datos (Ahrefs: 96,55 % de páginas sin tráfico de Google; Etsy: ≈ 65 % de tiendas sin ventas; Gumroad: 44 % de productos sin ventas).
- Regla de la prueba de Etsy-EN recalculada (`investigacion/11_PLAN_VALIDACION_ETSY_EN.md` §3).
- `producto/ANUNCIOS_PRUEBA.md` (+ `anuncios_prueba.py`, que comprueba los límites de Etsy): títulos, descripciones ES/EN y 13 etiquetas de los 5 anuncios de prueba.
- `modelo/VEREDICTO.md` → **v5**.

**Resultados (estimaciones, no garantías)**
- P(≥ 500 €): BB + inmobiliarias en Etsy-EN **66 % → 37 %** (mediana 784 → 300 €); BB + ambos sectores en Etsy-EN **42 %**; un solo producto **11 %** (P(0 ventas) 24 %).
- Resultado **bimodal**: si Etsy-EN arranca se suele superar 500 € con holgura; si no, casi nunca.
- Nueva regla: ≥ 260 visitas de los 5 anuncios en el mes 2 → seguir (≈ 65 %); 130–259 → ajustar; 45–129 → repensar; < 45 → volver a Fase 1.

**Decisiones**
- Veredicto v5: **NO con los supuestos actuales**, pero se puede convertir en SÍ con un dato barato (la prueba de Etsy-EN, ≈ 1 $). La prueba pasa a ser el **paso n.º 1** de la Fase 3: no se construye el catálogo completo antes de medir.
- Psicólogos también en inglés (+5 puntos).

**Aprendizaje honesto**
- El Día 9 sospeché que el modelo era optimista, y lo era: no admitía que un canal pudiera dar cero visitas. Las probabilidades de los Días 5–9 estaban infladas aproximadamente al doble. Desde hoy todo canal nuevo lleva su probabilidad de "canal muerto".

**Bloqueos**: elección de idea (🔴). La rama por defecto sigue en el Día 1 (🔴: nuevo PR desde `2hgi05`, que incluye todo).

**Primera tarea de mañana**: maquetas de referencia (SVG/HTML) de las plantillas #1–#4 para Canva; después buscar palancas que bajen la probabilidad de canal muerto del SEO.

---

## Día 11 — 2026-11-18 (Fase 2→3: maquetas · elección pendiente)

**Avances**
- Continuidad: la sesión volvió a arrancar en el Día 1 (rama `tkfnj4`) y **llegó a rehacer otro Día 2 entero** antes de que lo detectara al revisar las ramas. Integré `2hgi05` (Día 10) y anulé el duplicado. Ya van **≈ 22 sesiones perdidas**. No hay `RESPUESTA_HUMANO.md` en ninguna rama; los PR #1 y #2 siguen abiertos.
- `producto/maquetas/`: `maquetas.py` → 36 SVG (#1 A/B, #2 post/story, #3, #4 × 3 paletas × ES/EN) e `index.html` con medidas, colores hex, tipografías (Playfair Display + Montserrat) y reglas de montaje en Canva. Revisado visualmente con capturas: corregí dos desbordes de texto ("NUEVO EN CARTERA" y "UNDER CONTRACT").

**Aprendizaje honesto**
- Mientras la rama por defecto siga en el Día 1, cada sesión gasta tiempo en recuperar el estado o, peor, repite trabajo sin enterarse. Es lo que más frena el proyecto, por delante de la elección de idea.

**Bloqueos**: elección de idea (🔴, desde el Día 4). Continuidad (🔴: fusionar el PR nuevo de `tkfnj4`).

**Primera tarea de mañana**: diseños C y D de #1, carrusel #6 y los 5 mockups del anuncio de Etsy.

---

## Día 12 — 2026-11-19 (Fase 2→3: maquetas completas para la prueba · mockups de Etsy · elección pendiente)

**Avances**
- Continuidad: la sesión volvió a arrancar en el Día 1 (rama `ucgjlr`). Esta vez lo detecté **antes de trabajar** e integré `tkfnj4` (Día 11). No hay `RESPUESTA_HUMANO.md` en ninguna rama y los PR #1, #2 y #3 siguen abiertos sin fusionar.
- `producto/maquetas/`: #1 diseños **C** (dos columnas) y **D** (collage de 3 fotos), carrusel **#6** de compradores y **#6b** de vendedores (7 diapositivas cada uno; el anuncio 4 de Etsy prometía 2 carruseles y solo había uno). 132 SVG. Revisión visual: corregí un titular que tocaba el borde ("CARTERA") y las portadas de carrusel en inglés (ahora se parten en líneas).
- `producto/mockups/` (nuevo): 5 mockups del anuncio ancla #1 Just Listed en ES y EN (portada, cuadrícula de perfil, detalle en el móvil, 3 paletas, qué incluye), en PNG de 2700×2025 (4:3, con lo importante dentro del cuadrado central).
- `simulador/dia12.py` → `resultados/dia12.md`: barrido de la probabilidad de canal muerto, canal a canal. `investigacion/14_PALANCAS_CANALES.md`.

**Resultados (estimaciones, no garantías)**
- Por cada 0,1 menos de probabilidad de canal muerto, P(≥ 500 €) del catálogo `BB+2EN` sube: **Etsy-EN +4,4 pp**, Etsy-ES +1,4, SEO +1,3, redes +0,2.
- Bajar el SEO de 0,6 a 0,2, algo muy difícil según Ahrefs (solo el 2–6 % de las páginas nuevas llega al top 10 en un año), daría 42 → 48 %. Bajar Etsy-EN de 0,4 a 0,2 daría 42 → **52 %**.

**Decisiones**
- **No se invierte en SEO** más allá de lo básico. La palanca es la **calidad de los anuncios de Etsy-EN** (portada, título, etiquetas, nº de anuncios). Pinterest se usará para llevar tráfico a esos anuncios, no como canal propio.
- Descarto la tarea "palancas para bajar el p_muerto del SEO" de la cola: el modelo dice que rinde poco.

**Aprendizaje honesto**
- Medir antes de trabajar ahorró horas: la tarea que tocaba (mejorar el SEO) era la de menor rendimiento. Los mockups de hoy sí atacan el canal que más pesa.
- Los mockups llevan degradados en lugar de fotos. Para publicar en Etsy hacen falta fotos de stock reales dentro de Canva.

**Bloqueos**: elección de idea (🔴, desde el Día 4). Continuidad (🔴: fusionar un PR; hoy hay uno nuevo desde `ucgjlr`).

**Primera tarea de mañana**: buscar datos (no anécdotas) sobre qué da impresiones a un anuncio nuevo de Etsy y traducirlo al `p_muerto` de Etsy-EN; después, mockups de los anuncios 2–5.

---

## Día 13 — 2026-11-21 (Fase 2→3: cómo arranca un anuncio nuevo en Etsy · brecha de valor · elección pendiente)

**Avances**
- Continuidad: la sesión volvió a arrancar en el Día 1 (rama `sff658`). Lo detecté **antes de trabajar** e hice fast-forward a `ucgjlr` (Día 12). No hay `RESPUESTA_HUMANO.md` en ninguna rama; los PR #1–#5 siguen abiertos y la rama por defecto sigue en el Día 1.
- `investigacion/15_ETSY_NUEVOS_ANUNCIOS.md`: Etsy da a cada anuncio nuevo un **empujón corto** (horas–días, no oficial) y después lo coloca según el **Listing Quality Score** (clics, favoritos, compras). Renovar no sirve. Competencia en "real estate instagram template": ≈ 8.600 anuncios [S débil]; packs de 50–1.000+ diseños por 9–47 $.
- **Hallazgo:** nuestros anuncios de prueba dan 4 diseños por 9 $ → 10–100× menos diseños por dólar que el anuncio de al lado. Es probable que el empujón se queme sin clics.
- `simulador/dia13.py` → `resultados/dia13.md`: rejilla p_muerto de Etsy-EN × conversión de Etsy-EN para `BB+2EN`.

**Resultados (estimaciones, no garantías)**
- Oferta actual (p_muerto 0,6, conversión ×0,5): **P(≥ 500 €) ≈ 28,5 %**, mediana 187 €.
- Supuesto v5 (0,4, ×1): 41,3 % (cuadra con el Día 10).
- Pack completo como ancla (0,35, ×0,9): **43,0 %**, mediana 369 €. Corregir la brecha vale ≈ **+15 pp**.

**Decisiones**
- Cambio de plan para la prueba de Etsy-EN: el **anuncio ancla pasa a ser el pack base completo** (≈ 38 diseños × 3 paletas × ES/EN, 19–24 $); los anuncios sueltos bajan a 4–6 $ y sirven de puerta de entrada. Diferenciador: **"strategy included"** (calendario de 30 días) + versión en español.
- Consecuencia: hay que montar el pack completo en Canva **antes** de la prueba (≈ 10–15 h de Adrián [E]).

**Aprendizaje honesto**
- El supuesto v5 de Etsy-EN (p_muerto 0,4) era probablemente **optimista para la oferta que teníamos**. Con los 5 anuncios tal cual, el veredicto real estaría más cerca del 28–34 % que del 42 %.

**Bloqueos**: elección de idea (🔴, desde el Día 4). Continuidad (🔴: fusionar el PR de hoy, que incluye todo).

**Primera tarea de mañana**: rehacer `producto/ANUNCIOS_PRUEBA.md` con la oferta nueva (ancla = pack completo) y diseñar el calendario de 30 días.

---

## Día 14 — 2026-11-22 (Fase 2→3: calendario de 30 días · anuncios v2 · punto de control de los sueltos)

**Avances**
- Continuidad: la sesión volvió a arrancar en el Día 1 (rama `b5hizx`). Lo detecté **antes de trabajar** e hice fast-forward a `sff658` (Día 13). No hay `RESPUESTA_HUMANO.md` en ninguna rama; los PR #1–#6 siguen abiertos sin fusionar.
- `producto/calendario/` (nuevo): calendario de 30 días en ES y EN (HTML, PDF de 1 página A4 horizontal y CSV). Cada día dice **qué plantilla del pack** usar, el formato, el objetivo y una idea. Usa las 10 plantillas, ninguna dos días seguidos. Revisado con captura.
- `producto/ANUNCIOS_PRUEBA.md` **v2**: ancla = pack completo a **22 $**; sueltos a 5/5/4/6 $; el 5.º anuncio pasa a ser "calendario + carrusel". Todo indica "English & Spanish".
- **Corrección:** el pack base tiene **34 diseños** por idioma, no ≈ 38 (el desglose suma 34). Corregido en `12_ESPEC` y vigilado con una aserción.
- `investigacion/16_CALENDARIO_DIFERENCIADOR.md`: ya se venden calendarios para agentes en Etsy (365 días, anuales) y en Payhip (kit de 30 días ≈ 12 $). El calendario solo **no** diferencia; la combinación "calendario ligado al pack + bilingüe" parece poco común [E].
- `simulador/dia14.py` → `resultados/dia14.md` (punto de control).

**Resultados (estimaciones, no garantías)**
- Un suelto a 5 $ deja **2,80 €** netos (frente a ≈ 13,4 € del pack): las comisiones fijas de Etsy pesan mucho.
- P(≥ 500 €) de `BB+2EN`: referencia 43,0 % → **34,8–48,2 %** con la oferta v2. Si los sueltos **canibalizan** el pack, baja (41 → 35 %); si traen compradores **nuevos**, sube (47–48 %).
- Subir los sueltos a 7–8 $ cambia ±1 pp: el precio del suelto no es la palanca.

**Decisiones**
- Mantener los sueltos a 4–6 $, con texto que enseña lo que trae el pack, y **nueva regla en la prueba**: si en el mes 2 más del 50 % de las ventas son sueltos y hay ≤ 1 venta del pack → retirar los sueltos (`11_PLAN_VALIDACION_ETSY_EN.md` §6).
- Veredicto: **sigue en NO** (ningún caso llega al 50 %). Nota añadida en `modelo/VEREDICTO.md`.

**Aprendizaje honesto**
- Iba a vender "strategy included" como algo único y no lo es; buscarlo antes de escribir el título evitó una afirmación falsa. Lo mismo con el "38 diseños": los números del anuncio hay que sumarlos, no copiarlos.

**Bloqueos**: elección de idea (🔴, desde el Día 4). Continuidad (🔴: fusionar el PR de hoy, que incluye todo).

**Primera tarea de mañana**: mockups de Etsy del anuncio ancla v2 y maquetas SVG de las plantillas #5 y #7–#10 (las que faltan para que Adrián pueda montar el pack completo).

---

## Día 15 — 2026-11-23 (continuidad rota otra vez; sin avance de producto)

**Qué pasó**
- La sesión volvió a arrancar en el **Día 1** (rama por defecto `2gx72p`). Es la 7.ª vez. Esta vez **no** lo detecté al empezar: rehíce el Día 2 entero (demanda y competencia, TAM de L1, descarte de L10). Lo vi al ir a abrir el PR, porque ya había 7 PR abiertos.
- Revisé las 36 ramas: **no hay `RESPUESTA_HUMANO.md`** en ninguna. La más avanzada era `b5hizx` (Día 14).
- Anulé el Día 2 duplicado con un merge de `b5hizx` que da prioridad a esa rama. Lo único nuevo (la política de Etsy para menores, verificada) ya estaba en `02_PLATAFORMAS_Y_COSTES.md`. La rama `rzx5pl` tiene ahora el mismo contenido que `b5hizx` más esta entrada.

**Aprendizaje honesto**
- El protocolo de inicio tiene que mirar los PR abiertos y las ramas remotas **antes** de leer `ESTADO.json`. No hay que fiarse de la rama por defecto: mientras nadie fusione, cada sesión empieza con el estado del Día 1.

**Bloqueos (🔴)**: 1) fusionar el PR de hoy, o cambiar la rama por defecto; 2) elegir la idea (pendiente desde el Día 4).

**Primera tarea de mañana** (sin cambios desde el Día 14): mockups de Etsy del anuncio ancla v2 y maquetas SVG #5 y #7–#10.

---

## Día 16 — 2026-11-24 (continuidad rota otra vez, 8.ª vez; sin avance de producto)

**Qué pasó**
- La sesión volvió a arrancar en el **Día 1** (rama por defecto `2gx72p`, `ESTADO.json` con `dia_global: 2`). Igual que el Día 15, no lo detecté al empezar: rehíce el Día 2 (demanda y competencia, TAM/SAM/SOM, una versión 1 de finalistas sobre estudiantes / Canva para negocios / imprimibles, y edad mínima en Etsy y Gumroad). Lo vi al ir a abrir el PR y encontrar 8 PR abiertos.
- Comparé con `rzx5pl` (Día 15): todo lo de hoy ya estaba (licencia de Canva, INE DIRCE, edad en Etsy, descarte de L10). **Anulo el duplicado** con un merge que conserva exactamente el árbol de `rzx5pl`, más esta entrada.
- No hay `RESPUESTA_HUMANO.md` en la rama más avanzada.

**Aprendizaje honesto**
- Ya lo apunté el Día 15 y no sirvió, porque esa nota está en una rama que la sesión siguiente no lee. Desde dentro de la tarea no se puede arreglar: la rama por defecto la tiene que cambiar el humano. Por eso este aviso va también por notificación.

**Bloqueos (🔴)**: 1) cambiar la rama por defecto a `claude/confident-tesla-bc2ql2` o fusionar su PR; 2) elegir la idea (pendiente desde el Día 4).

**Primera tarea de la próxima sesión** (sin cambios desde el Día 14): antes que nada, `git ls-remote` + lista de PR abiertos y ponerse sobre la rama más avanzada; después, mockups de Etsy del anuncio ancla v2 y maquetas SVG #5 y #7–#10.

---

## Día 17 — 2026-11-25 (continuidad rota otra vez, 9.ª vez; sin avance de producto)

**Qué pasó**
- La sesión volvió a arrancar en el **Día 1** (rama por defecto `2gx72p`). Rehíce el Día 2: demanda y competencia de L1, L2, L3, L5 y L11, descarte de L10 y edad mínima en las plataformas. Lo vi al ir a abrir el PR y encontrar 9 PR abiertos.
- No hay `RESPUESTA_HUMANO.md` en ninguna de las 38 ramas. La más avanzada era `bc2ql2` (Día 16).
- **Anulo el duplicado** con un merge que conserva el árbol de `bc2ql2`. Lo único que aportaba algo nuevo eran los términos de Payhip y Lemon Squeezy leídos directamente (ninguno fija una edad explícita; Payhip depende de PayPal, que exige 18+). Lo he añadido a `02_PLATAFORMAS_Y_COSTES.md`.

**Bloqueos (🔴)**: 1) cambiar la rama por defecto a `claude/confident-tesla-dcbtqp` o fusionar su PR (y cerrar los #1–#9); 2) elegir la idea (pendiente desde el Día 4).

**Primera tarea de la próxima sesión** (sin cambios desde el Día 14): mockups de Etsy del anuncio ancla v2 y maquetas SVG #5 y #7–#10.

---

## Día 18 — 2026-11-26 (Fase 2, preparando Fase 3: pack completo en maquetas)

**Qué pasó con la continuidad**
- La sesión volvió a arrancar en el **Día 1** (10.ª vez, rama `lilbm4`). Esta vez lo detecté **al inicio** con `git fetch`: hice fast-forward a `dcbtqp` (Día 17) sin rehacer nada.
- No hay `RESPUESTA_HUMANO.md` en ninguna rama, así que la elección de idea sigue pendiente. Seguí con trabajo para B que no depende de esa decisión.

**Avances**
- `producto/maquetas/maquetas.py`: nuevas maquetas **#5 Bajada de precio (A, B), #7 Testimonio (A, B), #8 Preséntate (A, B), #9 Story de visita (3), #10 Portadas de destacadas (hoja de 12 iconos)**, y los segundos diseños que faltaban: **#2 post B, #2 story B, #3 B y #4 B**. Con esto están las **34 maquetas** que promete la especificación y el anuncio ancla de Etsy (216 SVG: 3 paletas × ES/EN). Las revisé renderizadas: corregí la línea del tachado de #5A y el texto cortado de #8B.
- `producto/maquetas/README.md`: tabla con las 34 maquetas y sus archivos. Aviso: los testimonios son de relleno y no se pueden publicar como reales.
- `web/` v1: las tarjetas usan las maquetas reales (`web/assets/`) y hay una galería de 8 diseños. La oferta dice ahora "34 diseños + calendario de 30 días", como en Etsy (antes decía "38+", que no cuadraba). Corregido el modo oscuro. Comprobada en 390 px de ancho, sin scroll horizontal.

**Aprendizaje / riesgo detectado**
- El **Pack Agencia (29 €)** de la web promete 10 posts de temporada y 3 paletas extra que no existen. No se puede vender así: hay que crearlos o quitar la tarjeta (anotado en `web/README.md`). El simulador usa el nivel de 29 € en los escenarios "niv"/catálogo, así que conviene decidirlo antes de la Fase 3.
- El simulador no se ha vuelto a correr: hoy no ha cambiado ningún parámetro (las maquetas no son el producto final de Canva).

**Bloqueos (🔴)**: 1) cambiar la rama por defecto a `claude/confident-tesla-lilbm4` (o fusionar su PR); 2) elegir la idea (pendiente desde el Día 4).

**Primera tarea de la próxima sesión**: `git fetch` y ponerse sobre la rama más avanzada. Después, mockups de Etsy del anuncio ancla v2 y guía de uso en PDF para el comprador.

---

## Día 19 — 2026-11-27 (Fase 2, preparando Fase 3: anuncio ancla y guía del comprador)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (11.ª vez, rama `ivpvmb`). Lo detecté **al inicio** con `git fetch` e hice fast-forward a `lilbm4` (Día 18) sin rehacer nada.
- No hay `RESPUESTA_HUMANO.md` en ninguna rama. La elección de idea sigue pendiente, así que seguí con trabajo para B que no depende de esa decisión.

**Avances**
- `producto/mockups/mockups_pack.py`: **7 imágenes del anuncio ancla v2** (pack completo de 22 $), en ES y EN: portada, todo lo que incluye, calendario de 30 días, bilingüe, stories y destacadas, tres paletas y qué recibes. Las revisé renderizadas y recoloqué la portada, el calendario y las stories, que quedaban descentrados.
- `producto/guia/`: **guía del comprador en PDF (ES/EN, A4, 2 páginas)**. Lleva 5 pasos para editar en Canva, una tabla con los 10 grupos de plantillas (comprueba que suman 34) y sus enlaces, trucos, aviso de responsabilidad y licencia. Los enlaces de Canva salen como "[enlace pendiente]" hasta que Adrián monte las plantillas (🔴).
- `web/index.html`: **oculta la tarjeta del Pack Agencia (29 €)**. Prometía 10 posts de temporada y 3 paletas extra que no existen. La web queda con un solo pack (17 €), coherente con Etsy.

**Riesgo / aprendizaje**
- Al ocultar el nivel de 29 €, la web ya no es la del escenario "niv" del simulador. Los escenarios de catálogo (BB+2EN, 42 %) usaban ese nivel como empuje de ticket medio. Mañana hay que volver a correr el simulador con un solo nivel para no arrastrar una probabilidad que la oferta real ya no respalda.
- El simulador no se ha corrido hoy: los mockups y la guía no cambian ningún parámetro.

**Bloqueos (🔴)**: 1) cambiar la rama por defecto a `claude/confident-tesla-ivpvmb` (o fusionar su PR); 2) elegir la idea (pendiente desde el Día 4); 3) cuando se elija B: enlaces de Canva en la guía.

**Primera tarea de la próxima sesión**: `git fetch` y ponerse sobre la rama más avanzada. Después, volver a correr el simulador sin el Pack Agencia y anotar cuánto cambia P(≥500 €).

---

## Día 20 — 2026-11-28 (Fase 2, preparando Fase 3: oferta real en el simulador y paquete de Etsy)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (12.ª vez, rama `npcn86`). Lo detecté al inicio con `git fetch` e hice fast-forward a `ivpvmb` (Día 19). No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Punto de control del simulador** (`simulador/dia20.py` → `resultados/dia20.md`): quité el Pack Agencia (29 €) de todas las piezas, porque la web ya no lo vende. Resultados para el catálogo `BB+2EN` en el escenario `oferta_grande`:
  - con Pack Agencia (referencia del Día 13): **43,0 %**;
  - un solo nivel a 17 € en todos los canales: 39,1 %;
  - **un solo nivel con el ancla de 22 $ en Etsy-EN (la oferta real): 42,0 %**, es decir, −1,0 pp;
  - con un 30 % de ventas sueltas a 5 $: 37,7 % si sustituyen al pack y 43,4 % si son ventas extra.
- **Paquete de lanzamiento del anuncio ancla** en `entregables/paquete_etsy_anuncio1/`. Lo genera `producto/paquete_etsy.py`, que además comprueba los límites: título de 140 caracteres como máximo, 13 etiquetas de hasta 20 y hasta 5 archivos digitales de 20 MB, límite verificado en la ayuda de Etsy. Incluye:
  - textos en texto plano, en inglés y en español, para copiar y pegar;
  - `LEEME.md`, una lista de 9 pasos en orden con los 🔴 marcados;
  - `MANIFIESTO.json` con las imágenes y los PDF;
  - un `--zip` opcional (10 MB, fuera de git).
- **Incoherencia corregida**: los anuncios prometían una "guía de 1 página" y la guía tiene 2. He corregido `anuncios_prueba.py` y regenerado `ANUNCIOS_PRUEBA.md`.

**Aprendizaje**
- Que el Pack Agencia desapareciera casi no cambia la probabilidad: su efecto lo compensa el ancla de 22 $, que deja más neto por venta (13,98 € frente a 11,66 € a 17 €). El riesgo principal sigue siendo que el canal Etsy-EN arranque o no. El nivel de precios importa mucho menos.
- El veredicto sigue en **NO** con supuestos conservadores. La nueva cifra de referencia es el 42,0 %.

**Bloqueos (🔴)**:
1. Cambiar la rama por defecto a `claude/confident-tesla-npcn86`, o fusionar su PR.
2. Elegir la idea (pendiente desde el Día 4).
3. Para publicar: cuenta de Canva, enlaces en la guía, fotos de stock con licencia y cuenta de Etsy del adulto (ver la lista del paquete).

**Primera tarea de la próxima sesión**: `git fetch` y ponerse sobre la rama más avanzada. Después, especificación del pack del segundo sector (psicólogos).

---

## Día 21 — 2026-11-29 (Fase 2, preparando Fase 3: especificación del 2.º sector)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (13.ª vez, rama `uuuhxr`). Esta vez **no** lo detecté al inicio: rehíce el Día 2 (demanda, edades, descarte de L10) y lo vi después del primer push, al listar las ramas del remoto. Se perdió aproximadamente media sesión.
- Arreglo: `merge -s ours` de mi Día 2 sobre `npcn86` (Día 20). El árbol es el del Día 20 y el duplicado queda en el historial, anulado. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- **Lección para la tarea:** hacer el `git fetch` de todas las ramas **antes** de leer `ESTADO.json`, no después.

**Avances**
- `investigacion/17_ESPEC_PACK_PSICOLOGOS.md`: especificación del pack del 2.º sector.
  - Reglas del **Código Deontológico del Psicólogo** (COP Madrid, versión de 2022), leídas en el texto oficial: art. 45 (casos sin identificar), 50 (comunicaciones comerciales según la ley), 51 (titulación, nada de títulos ambiguos ni técnicas dudosas), 32 (no crear falsas expectativas) y 54 (honorarios claros).
  - Consecuencias en el diseño: **sin testimonios** (se sustituyen por "mito vs. realidad" y FAQ), sin verbos de resultado, hueco fijo de **nº de colegiado** y hueco opcional de **línea de crisis** (024/112).
  - 10 plantillas y **34 diseños por idioma** (suma comprobada), 3 paletas propias y calendario de 30 días del sector (por hacer).
  - Competencia en Etsy-EN: packs de **100–200 diseños a 18–26 $**. Nuestro pack de 34 diseños a 22 $ sale caro por diseño, así que allí el diferenciador tiene que ser ES+EN, el calendario y textos que respetan la deontología, no la cantidad.
- Comprobado en el simulador: el catálogo `BB+2EN` ya da a psicólogos un **factor de demanda de 0,5** en Etsy-EN (`dia10.py:90`).

**Aprendizaje**
- El 2.º sector es más delicado que inmobiliarias (riesgo deontológico) y está más saturado en inglés. Sigue siendo buena opción para la parte **en español** (poca competencia), pero en Etsy-EN el modelo podría ser optimista.
- El simulador no se ha corrido hoy: no ha cambiado ningún parámetro. El veredicto sigue en **NO** con supuestos conservadores (referencia: 42,0 %).

**Bloqueos (🔴)**:
1. Cambiar la rama por defecto a `claude/confident-tesla-uuuhxr`, o fusionar su PR.
2. Elegir la idea (pendiente desde el Día 4).
3. Cuando toque: revisión ética de los textos del pack de psicólogos.

**Primera tarea de la próxima sesión**: `git fetch` **antes de nada** y ponerse sobre la rama más avanzada. Después, `simulador/dia21.py`: estrés con factor 0,3 para psicólogos en Etsy-EN.

---

## Día 22 — 2026-11-30 (Fase 2, preparando Fase 3: estrés del 2.º sector y su calendario)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (14.ª vez, rama `y1uhg2`). Esta vez lo detecté **al inicio**: hice `git fetch` antes de leer `ESTADO.json` y fast-forward a `uuuhxr` (Día 21). No rehíce nada. No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Punto de control del simulador** (`simulador/dia21.py` → `resultados/dia21.md`, 8.000 corridas). Parte de la oferta real del Día 20; la referencia reproduce el 42,0 %:
  - psicólogos en Etsy-EN ×0,3 (en vez de ×0,5): **39,5 %** (−2,5 pp);
  - psicólogos no vende nada en Etsy-EN: 35,4 % (−6,6 pp);
  - psicólogos ×0,3 también en Etsy-ES/web: 38,6 %;
  - sin 2.º sector (solo inmobiliarias): 32,2 %.
- **Calendario de 30 días del pack de psicólogos** (`producto/calendario_psicologos/`): PDF A4 en ES y EN y CSV. Usa la mezcla de la especificación (psicoeducación 10, confianza 8, cercanía 6, llamada a la acción 3, fechas 3), sin repetir plantilla ni objetivo dos días seguidos. El script **rechaza** ideas con palabras de promesa ("cura", "garantiza", "en X sesiones"), testimonios o urgencia ("últimas plazas"); comprobé que la validación salta con un ejemplo malo. Las fechas de salud mental son genéricas ("la próxima fecha oficial del mes") para no inventar días.
- **Corrección**: el calendario EN de inmobiliarias decía "carrusel" en vez de "carousel". Corregido en `calendario.py` y PDF regenerados.

**Aprendizaje**
- El miedo del Día 21 (packs de 100–200 diseños en Etsy-EN) pesa poco: −2,5 pp. El 2.º sector aporta ≈ +10 pp sobre todo por la parte en español y por diversificar. Prioridad: que el pack de psicólogos sea fuerte **en español**; en inglés, no invertir más (nada de ampliar a 60 diseños por ahora).
- El veredicto sigue en **NO** con supuestos conservadores (42,0 % de referencia, 39,5 % en estrés). El riesgo dominante sigue siendo el canal Etsy-EN del 1.er sector.

**Bloqueos (🔴)**:
1. Cambiar la rama por defecto a `claude/confident-tesla-y1uhg2`, o fusionar su PR.
2. Elegir la idea (pendiente desde el Día 4).
3. Cuando toque: revisión ética de los textos del pack de psicólogos **y del calendario**.

**Primera tarea de la próxima sesión**: `git fetch` **antes de nada** y ponerse sobre la rama más avanzada. Después, maquetas SVG de las plantillas #1, #2 y #4 de psicólogos (reutilizar `producto/maquetas/maquetas.py`).

---

## Día 23 — 2026-12-04 (Fase 2, preparando Fase 3: maquetas del 2.º sector)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (18.ª vez, rama `hg2jth`). Lo detecté al inicio con `git fetch` e hice fast-forward a `y1uhg2` (Día 22).
- **Las tres sesiones anteriores (1, 2 y 3 de diciembre) no lo detectaron** y rehicieron el Día 2: ramas `7o13j0`, `3kpzw6` y `kfran5` (PR #16, #17 y #18). Son duplicados, quedan descartados y no se fusionan. Se perdieron **tres días seguidos**.
- No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Maquetas SVG del pack de psicólogos** (`producto/maquetas_psicologos/maquetas_psi.py`, 78 SVG + `index.html`), las tres plantillas más distintas de inmobiliarias (espec. §7.1):
  - #1 Preséntate: 4 diseños; el C es **sin foto**, para quien no quiere mostrar su cara;
  - #2 Carrusel de psicoeducación: 7 diapositivas, con ejemplo editable sobre el sueño, aviso "no sustituye a una consulta" y pie de línea de crisis;
  - #4 Mito vs. realidad: 2 diseños, que sustituyen al testimonio.
  - Paletas propias: calma, lavanda y terracota.
- **El script valida antes de generar**: palabras prohibidas (probado: "Te garantizo resultados" se rechaza), nº de colegiado en #1 y #4, aviso y línea de crisis en el cierre del carrusel, y contraste WCAG (blanco sobre el acento entre 4,58 y 5,64).
- **Verificado el 024** en la página oficial del Ministerio de Sanidad: "Línea de atención a la conducta suicida", gratuita, confidencial y 24 h; en emergencias, 112. La especificación pasa de [E] a [V].
- **Publicidad sanitaria [S]**: la normativa exige poner el número de registro que da la comunidad autónoma, y cada comunidad tiene su decreto (Murcia 7/2021, Aragón 175/2024). Decisión: un hueco opcional "Nº reg. sanitario [ ] (si aplica)" en #1. Queda pendiente añadir un aviso en la guía.
- **Punto de control del simulador**: volví a correr `dia21.py` y reproduce la referencia (**42,0 %**). Las maquetas no cambian ningún parámetro del modelo, así que no hay cifra nueva.

**Aprendizaje**
- Con este sector conviene que las reglas sean **código que se niega a generar**, no notas: así los textos de ejemplo nunca pueden saltarse la deontología, aunque los toque otra sesión.
- El veredicto sigue en **NO** con supuestos conservadores (42,0 %). El riesgo dominante sigue siendo el canal Etsy-EN del 1.er sector. El mayor riesgo operativo es la **continuidad**: 3 de las últimas 4 sesiones se han perdido.

**Bloqueos (🔴)**:
1. **Urgente:** cambiar la rama por defecto a `claude/confident-tesla-hg2jth`, o fusionar su PR.
2. Elegir la idea (pendiente desde el Día 4).
3. Cuando toque: revisión ética de los textos del pack de psicólogos, del calendario y de las maquetas.

**Primera tarea de la próxima sesión**: `git fetch` **antes de nada** y ponerse sobre la rama más avanzada. Después, maquetas de psicólogos #3 y #5–#10.

---

## Día 24 — 2026-12-06 (Fase 2, preparando Fase 3: pack de psicólogos completo)

**Continuidad**
- La sesión volvió a arrancar en el **Día 1** (19.ª vez, rama `ck5g3u`). Detectado al inicio con `git fetch`; fast-forward a `hg2jth` (Día 23).
- La sesión del **5 de diciembre** (`iq23s7`) no lo detectó y rehízo el Día 2: duplicado, descartado. Otro día perdido.
- No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Maquetas de psicólogos #3 y #5–#10** en `producto/maquetas_psicologos/maquetas_psi.py` → el pack queda **completo**: 29 SVG por paleta e idioma, **174 SVG**, 34 diseños por idioma (contando los 12 iconos).
  - #3 Frase: A autoría conocida ("Conócete a ti mismo", inscripción de Delfos), B frase propia firmada, C tarjeta con marco.
  - #5 FAQ: 2 posts + 2 stories, con honorarios siempre visibles.
  - #6 Días: 10 de octubre (Día Mundial de la Salud Mental) + 2 con fecha editable y nota "comprobar fuente".
  - #7 Bienestar: pasos y círculo de respiración 4/6, con "No es un tratamiento".
  - #8 Cita: 2 stories sin urgencia artificial (una con hueco para el sticker de enlace).
  - #9 Modalidades e #10 hoja de 12 iconos propios del sector.
- **Validación ampliada** (el script se niega a generar si falla): honorarios en #5 (art. 54), aviso en #7, nº de colegiado en todos los diseños salvo el interior del carrusel y los iconos, y nueva lista de **urgencia artificial** ("date prisa", "solo hoy", "plazas limitadas"…). Probado: ambos casos se rechazan.
- Revisión visual de las hojas ES (calma) y EN (lavanda) con capturas: sin desbordes; corregida una hoja decorativa que tapaba el logo en 6c.
- **Recuadro "Buenas prácticas éticas al publicar"** ES/EN redactado (`producto/guia/recuadro_etico_psicologos.md`), con "comprueba la normativa de publicidad sanitaria de tu comunidad". Aún no está dentro de un PDF: `guia.py` solo genera la guía de inmobiliarias.
- **Punto de control del simulador**: `dia21.py` reproduce la referencia (**42,0 %**). Las maquetas no cambian parámetros.

**Aprendizaje**
- Con todo el pack maquetado, el cuello de botella ya no es el diseño de referencia: es **la elección de idea** (pendiente desde el Día 4) y **la continuidad** (4 de las últimas 6 sesiones perdidas).
- El veredicto sigue en **NO** con supuestos conservadores (42,0 %).

**Bloqueos (🔴)**:
1. **Urgente:** cambiar la rama por defecto a `claude/confident-tesla-ck5g3u`, o fusionar su PR.
2. Elegir la idea (pendiente desde el Día 4).
3. Cuando toque: revisión ética de los textos del pack de psicólogos (ahora también #3, #5–#10 y el recuadro).

**Primera tarea de la próxima sesión**: `git fetch` **antes de nada** y ponerse sobre la rama más avanzada. Después, parametrizar `guia.py` por sector y generar la guía del pack de psicólogos con el recuadro ético.

---

## Día 25 — 2026-12-07 (Fase 2/3: preparación del 2.º sector de B)

**Incidencia**: la sesión arrancó de nuevo en el Día 1 (rama `k2553p`, 20.ª vez) y esta vez **no lo detecté al inicio**: rehíce el Día 2 (≈35 min perdidos; commit 342741c, PR #22). Lo detecté al crear el PR (vi los PR #1–#21). Anulado con `merge -s ours` sobre `ck5g3u` (Día 24). Una idea útil de ese Día 2 duplicado, por si se reabre la Fase 1: la pregunta "¿quién tiene la tarjeta?" (alumnos no pagan; adultos sí) — ya estaba implícita en el descarte de C.

**Avances**
- `producto/guia/guia.py` parametrizada por sector: `python3 guia.py [inmobiliarias|psicologos|todos]`. Inmobiliarias sigue igual (solo cambia una regla CSS no usada).
- **Guía del comprador del pack de psicólogos** generada: `guia_psi_es.pdf` y `guia_psi_en.pdf` (2 páginas A4; paleta «calma»; 10 grupos = 34 diseños comprobado; pasos adaptados sin fotos; recuadro «Buenas prácticas éticas al publicar» de `recuadro_etico_psicologos.md`; aviso y licencia adaptados a consulta/centro).
- `pdf.js` ahora convierte todas las `guia_*.html`.

**Bloqueos / humano**: siguen pendientes (1) arreglar la rama por defecto — URGENTE, hoy se perdió media sesión; (2) elegir idea A/B/C; (3) 🔴 revisión del recuadro ético por un adulto/psicólogo colegiado antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `claude/confident-tesla-k2553p`); luego mockups de anuncio del pack de psicólogos.

---

## Día 26 — 2026-12-08 (Fase 2/3: preparación del 2.º sector de B)

**Incidencia**: la sesión arrancó otra vez en el Día 1 (rama `g63g2w`, 21.ª vez) y rehice el Día 2 (≈ media sesión; commit 8675d68) antes de verlo al crear el PR. Anulado con `merge -s ours` sobre `k2553p` (Día 25). Del Día 2 duplicado no sale nada nuevo que no estuviera ya (edades de Etsy/Hotmart ya verificadas; L10/L11 ya descartadas).
- No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Mockups del anuncio del pack de psicólogos**: `producto/mockups/mockups_psi.py` → 7 imágenes × ES/EN (`png/psi_*.png`), misma composición que el pack de inmobiliarias con la paleta «calma». Revisadas visualmente en una hoja de contacto: sin desbordes.
  - El script valida palabras prohibidas y que el recuento de SVG cuadre con "34 diseños". Al probarlo detectó que yo había contado el carrusel como 7 diseños (salían 40); se corrige a 1 diseño de 7 diapositivas, como en la guía.
- **Texto del anuncio Etsy ES/EN**: `producto/anuncio_psicologos.py` → `producto/ANUNCIO_PSICOLOGOS.md`. Títulos 125/140 (EN) y 130/140 (ES), 13 etiquetas ≤ 20 en cada idioma, descripción con el diferenciador ético y avisos ("no es consejo clínico", fotos no incluidas). Probado: si se mete "resultados garantizados" se rechaza.
- **Punto de control del simulador**: `dia21.py` reproduce la referencia (**42,0 %**). Los mockups y el texto no cambian parámetros.

**Aprendizaje**
- El pack de psicólogos ya tiene todo lo necesario para un anuncio salvo lo que requiere a un humano: plantillas montadas en Canva, fotos de stock con licencia y la revisión ética.
- El veredicto sigue en **NO** con supuestos conservadores (42,0 %).

**Bloqueos (🔴)**: 1) URGENTE: rama por defecto → `claude/confident-tesla-g63g2w`; 2) elegir idea (desde el Día 4); 3) revisión ética antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `g63g2w`); luego, sección del pack de psicólogos en la web.

---

## Día 27 — 2026-12-10 (Fase 2/3: preparación del 2.º sector de B)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `emsrak`, 23.ª vez) y rehíce el Día 2 (≈ media sesión; commit 91b8a46) antes de verlo al listar las ramas remotas. Anulado con `merge -s ours` sobre `g63g2w` (Día 26). El 9 de diciembre (rama `eh8ngt`) **se perdió la sesión entera**: no existe ningún Día 27 anterior.
- No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- Del Día 2 duplicado sale una idea útil para el riesgo de B: las plantillas genéricas están comoditizadas (Canva regala plantillas por sector y la IA las genera), así que lo defendible es el nicho más un diferenciador. En psicólogos, ese diferenciador es el enfoque ético.

**Avances**
- **Página web del pack de psicólogos**: `web/psicologos.html` (ConsultaPost, nombre provisional), con hero, qué incluye (4 tarjetas + galería de 8 maquetas), la sección "Pensado para el Código Deontológico", precio de 17 € con el botón desactivado y FAQ propias ("¿Los textos son consejo clínico?"). Enlazada desde el menú y el pie de `index.html`.
- Revisada con Playwright a 390 px y 1200 px: sin scroll horizontal y sin recursos rotos. Quité una mención literal de "plazas limitadas" (aunque iba negada) para que no salte el validador de palabras prohibidas.
- **Punto de control del simulador**: no cambia ningún parámetro (la web no altera la conversión supuesta). La referencia sigue en el **42,0 %**.

**Bloqueos (🔴)**: 1) URGENTE: rama por defecto → `claude/confident-tesla-emsrak`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `emsrak`); después, CHECKPOINT 1 en `entregables/checkpoint_1/`.

---

## Día 28 — 2026-12-11 (Fase 2/3: CHECKPOINT 1)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `s89xq4`, 24.ª vez). Esta vez **se detectó al inicio** con `git fetch`: fast-forward a `emsrak` (Día 27) sin perder nada. No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **CHECKPOINT 1** en `entregables/checkpoint_1/`: `RESUMEN.md` (estado por fase, evolución de P(≥ 500 €) desde v1 hasta hoy, estado de la web y del producto, problemas y próximos pasos), 6 capturas de la web (escritorio y móvil) y los resultados del simulador de hoy.
- **Punto de control del simulador**: `dia21.py` reproduce la referencia, **42,0 %** (mediana 362 €, P(0 ventas) 7,1 %).
- **Bug de la web corregido**: en móvil, el menú de `index.html` se salía 7 px desde el Día 27. Ahora la cabecera salta de línea en pantallas de hasta 480 px. Verificado sin scroll horizontal en las 3 páginas.

**Aprendizaje**
- Las revisiones del Día 27 no detectaron el desbordamiento porque se hicieron sobre `psicologos.html`, no sobre `index.html`. A partir de ahora hay que medir `scrollWidth` en **todas** las páginas cada vez que se toque la web.
- El veredicto sigue en **NO** con supuestos conservadores (42,0 %).

**Bloqueos (🔴)**: 1) URGENTE: rama por defecto → `claude/confident-tesla-s89xq4`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `s89xq4`). Después, guía paso a paso de la prueba Etsy-EN para un adulto.

---

## Día 29 — 2026-12-13 (Fase 2/3: calibración del modelo y guía de la prueba Etsy-EN)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `ji00za`, 25.ª vez). **Se detectó al inicio** con `git fetch` y la rama se movió a `s89xq4` (Día 28) sin perder nada. El 12 de diciembre no hay ninguna sesión guardada. No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Calibración de P(0 ventas)** (`simulador/dia29.py` → `resultados/dia29.md`), tarea pendiente desde el Día 10:
  - Fuentes revisadas: el «89 % de productos de Gumroad a 0 €» que circula en 2026 **no es una medición** (al 91 % del dataset le falta el dato de ventas). Se mantiene el 44 % de Gumroad como referencia.
  - Se multiplicaron las odds de «canal muerto» de todos los canales hasta que un producto suelto diera 35, 44 y 55 % de P(0 ventas) (×1,52, ×2,03 y ×3,09).
  - Referencia (catálogo BB+2EN, oferta real): **42,0 % → 34,1 % / 30,2 % / 23,8 %**. Mediana: 362 → 170 € con la calibración al 44 %.
  - **La regla de la prueba Etsy-EN no cambia**: con Etsy-EN observado vivo, V = 300 (≈ 260 visitas en el mes 2) da ≥ 50 % en las cuatro calibraciones (54–65 %).
- **Nueva referencia conservadora: 30,2 %.** Actualizados `modelo/VEREDICTO.md` (nota v5.4), `investigacion/13_CANAL_MUERTO.md`, `simulador/README.md` y `ESTADO.json`.
- **Guía paso a paso de la prueba Etsy-EN** para Adrián y el adulto: `entregables/GUIA_PRUEBA_ETSY_EN.md` (4 fases y 12 pasos; los 🔴 marcados; tabla de medición para copiar en `RESPUESTA_HUMANO.md`; tabla de decisión con rangos de todas las calibraciones, comprobados con el simulador).

**Aprendizaje**
- El v5 era unos 12 pp optimista *antes* de la prueba. Pero como el resultado es bimodal (Etsy-EN arranca o no arranca), la calibración apenas afecta a la decisión *después* de medir. El valor de la prueba sube: es lo único que despeja la incertidumbre.
- El veredicto sigue en **NO** con supuestos conservadores (30,2 %; sin calibrar, 42,0 %).

**Bloqueos (🔴)**: 1) URGENTE: rama por defecto → `claude/confident-tesla-ji00za`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `ji00za`). Después, actualizar `entregables/checkpoint_1/RESUMEN.md` y la tabla de la 🔴 a la referencia calibrada (30,2 %).

---

## Día 30 — 2026-12-14 (Fase 2/3: cifras calibradas y comparación justa de las finalistas)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `uk3n1s`, 26.ª vez) y **rehízo el Día 2 (≈ 20 min, commit 33f38a1) antes de detectarlo** al listar los PR abiertos (hay 27). El force-push para corregirlo fue denegado, así que se anuló con `merge -s ours` sobre `ji00za` (Día 29). El árbol es idéntico al del Día 29 y no se perdió nada. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- Lo único útil del duplicado: un dato reciente de TAM para C (ESO 2.089.403 + Bachillerato 704.256 alumnos en 2024-25, Ministerio) y la confirmación de que el EULA de Minecraft impide vender add-ons. Ninguno cambia las decisiones.

**Avances**
- `entregables/checkpoint_1/RESUMEN.md`: añadida la fila v5.5 (calibración del Día 29, **30,2 %**) y actualizada la lectura de la regla de Etsy-EN (54–65 % en todas las calibraciones).
- **Nuevo `simulador/dia30.py`**: las tres finalistas con el **mismo motor y la misma calibración**. Antes, A y C solo tenían cifras v1/v2, sin canales muertos. P(≥ 500 €) de cada producto suelto con la calibración al 44 %: **B 11,2 % (12,5 % con agencia) > A 5,8 % (6,6 %) > C 2,7 %**. El orden se mantiene en las 4 calibraciones.
- `🔴_ACCION_REQUERIDA.md`: tabla de elección reescrita con estas cifras comparables, y la rama por defecto pasa a `uk3n1s`.
- `modelo/VEREDICTO.md`: nota del Día 30.

**Aprendizaje**
- Que B fuera la mejor no era un efecto de haberla modelado con más cariño: con el mismo motor, B sigue dando unas 2 veces la probabilidad de A y unas 4 la de C.
- La comprobación de continuidad tiene que ser lo **primero**, antes incluso de leer `ESTADO.json`: `git ls-remote` y el número de PR abiertos.

**Bloqueos (🔴)**: 1) URGENTE: rama por defecto → `claude/confident-tesla-uk3n1s`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética antes de vender.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `uk3n1s`). Después, revisar la web y, si sigue sin elección, hacer el borrador de `GUIA_DE_LANZAMIENTO.md` para B.

---

## Día 31 — 2026-12-15 (Fase 2/3: revisión de la web y borrador de la guía de lanzamiento)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `mcyz32`, 27.ª vez). **Se detectó antes de trabajar** con `git fetch` y se hizo fast-forward a `uk3n1s` (Día 30). Sin duplicado y sin pérdidas. No hay `RESPUESTA_HUMANO.md` en ninguna rama.

**Avances**
- **Revisión de la web** (tarea pendiente del Día 30): `scrollWidth` medido en 320, 375, 414, 768 y 1280 px en las 3 páginas. Sin scroll horizontal. Las 12 imágenes «incompletas» de `psicologos.html` son de carga diferida (`loading="lazy"`); los 12 archivos existen. Precios visibles (17 € / 29 €) coherentes con la oferta.
- **Borrador v0 de `entregables/ENTREGA_FINAL/GUIA_DE_LANZAMIENTO.md`** para B: 6 fases y 38 pasos numerados (decidir, montar en Canva, prueba Etsy-EN, decidir con el dato, web + cobro, primer día/semana/mes, impuestos), con 🔴 en todo lo que implica dinero, identidad o condiciones legales, una lista de «cosas que NO hacer» y una lista de comprobación final.
- **Hallazgo**: las condiciones de GitHub Pages limitan su uso para tiendas o sitios que sirven sobre todo para vender ([docs de GitHub](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)). Hosting recomendado: **Netlify o Cloudflare Pages** (gratis). Corregido `web/README.md`.
- Comisión del plan gratis de Payhip confirmada en su ayuda oficial: **5 %** + PayPal/Stripe.

**Aprendizaje**
- Escribir la guía obliga a ver los huecos: falta comprobar la **edad mínima de Canva** y la de los hostings, y los nombres «CasaPost»/«ConsultaPost» siguen sin comprobar en la OEPM.
- Veredicto sin cambios: **NO** con supuestos conservadores (30,2 % calibrado).

**Bloqueos (🔴)**: 1) rama por defecto → `claude/confident-tesla-mcyz32`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética antes de vender el pack de psicólogos.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `mcyz32`). Después, borrador v0 de `INFORME_DE_SIMULACION.md`.

---

## Día 32 — 2026-12-16 (Fase 2/3: informe de simulación v0)

**Incidencia**: la sesión volvió a arrancar en el Día 1 (rama `5f31yu`, **28.ª vez**) y **rehízo el Día 2 (≈ 20 min, commit abb0cb8) antes de detectarlo** al listar los PR (había 29 abiertos). Corregido con reset de la propia rama sobre `mcyz32` (Día 31) y `--force-with-lease`, que esta vez sí se permitió. Árbol = Día 31 + Día 32, sin duplicado en el historial. No hay `RESPUESTA_HUMANO.md` en ninguna rama.
- Lo único nuevo del duplicado: el avance 2025-26 da **806.178 docentes** no universitarios, y en L7 (generadores de horarios) hay mucha competencia gratuita con IA. Ninguno de los dos datos cambia las decisiones.

**Avances**
- **Simulador reproducido**: `python3 simulador/dia29.py` → referencia calibrada **30,2 %** (idéntica al Día 29, en 31 s).
- **Nuevo `entregables/ENTREGA_FINAL/INFORME_DE_SIMULACION.md` (v0)**: respuesta corta, qué se simula, comparación de finalistas, por qué el resultado es bimodal, los **3 riesgos principales** (tráfico de Etsy-EN, competencia y conversión en Etsy, constancia y licencias), límites honestos del modelo y qué hacer.
- **Edades verificadas para la guía**: Canva exige 13+ o la edad de consentimiento de datos del país (en España, 14 años, LOPDGDD art. 7). Netlify exige 13+. Las condiciones web de Cloudflare piden 18. → Las cuentas de Canva (enlaces que se venden) y de hosting las abre **el adulto**. Añadido a `GUIA_DE_LANZAMIENTO.md` (pasos 5 y 18).

**Aprendizaje**
- La comprobación de continuidad tiene que ser lo **primero**, antes de leer `ESTADO.json`. Esta vez falló porque la rama por defecto tenía un `ESTADO.json` coherente (Día 1) que no avisaba de nada.

**Bloqueos (🔴)**: 1) rama por defecto → `claude/confident-tesla-5f31yu`; 2) elegir idea (pendiente desde el Día 4); 3) revisión ética del pack de psicólogos antes de venderlo.

**Primera tarea de mañana**: `git fetch` y ponerse en la rama con mayor `dia_global` (hoy `5f31yu`). Después, borrador de `BITACORA_COMPLETA.md` o comprobar los nombres CasaPost/ConsultaPost.
