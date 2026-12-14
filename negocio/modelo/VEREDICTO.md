> **Nota del Día 30 (2026-12-14): las tres finalistas con la misma calibración** (`simulador/resultados/dia30.md`). Productos sueltos en web + Etsy-ES, con el motor de canales muertos y los factores k del Día 29. P(≥ 500 €) con la calibración al 44 %: **B 11,2 % (12,5 % con el pack agencia) · A 5,8 % (6,6 % con premium) · C 2,7 %**. El orden B > A > C se mantiene en las cuatro calibraciones. La recomendación B no cambia, y el veredicto sigue en **NO** (referencia del catálogo: 30,2 %).

> **Nota del Día 29 (2026-12-13) — calibración de P(0 ventas)** (`simulador/resultados/dia29.md`): el modelo daba P(0 ventas) = 24 % a un producto suelto, frente al 44 % medido en Gumroad. Si se suben las probabilidades de "canal muerto" hasta igualar ese 44 % (odds ×2,03), la referencia **baja de 42,0 % a 30,2 %** (mediana 362 → 170 €); al 35 % queda en 34,1 % y al 55 % en 23,8 %. **Nueva referencia conservadora: 30,2 %** (rango 24–42 % según calibración). **Veredicto: sigue en NO.** Lo importante: **la regla de la prueba Etsy-EN no cambia** con ninguna calibración (≥ 260 visitas en el mes 2 → P(≥ 500 €) 54–65 %). La incertidumbre de la calibración solo afecta a la estimación *antes* de la prueba; el dato de Etsy-EN la sustituye.

> **Nota del Día 20 (2026-11-28) — oferta de un solo nivel:** la web ya no vende el Pack Agencia (29 €). Sin ese nivel y con el ancla de 22 $ en Etsy-EN, P(≥ 500 €) del catálogo `BB+2EN` pasa de **43,0 % a 42,0 %** (−1,0 pp; `simulador/resultados/dia20.md`). Con sueltos al 30 %: 37,7 % (caníbal) – 43,4 % (aditivo). **Veredicto: sigue en NO** con supuestos conservadores; la nueva referencia es 42,0 %.

> **Nota del Día 14 (2026-11-22) — punto de control de la oferta v2:** ancla = pack completo (34 diseños, ES+EN, calendario de 30 días) a 22 $ + sueltos a 4–6 $. `simulador/resultados/dia14.md`: P(≥ 500 €) **35–48 %** (referencia 43 %), según si los sueltos canibalizan el pack o traen compradores nuevos. El precio del suelto apenas importa. **Veredicto: sigue en NO** (ningún caso llega al 50 %); la prueba de Etsy-EN medirá también la cuota de sueltos (`investigacion/11_PLAN_VALIDACION_ETSY_EN.md` §6).

> **Nota del Día 13 (2026-11-21):** el v5 suponía p_muerto 0,4 para Etsy-EN. Con la oferta de prueba actual (4 diseños a 9 $ frente a packs de 50–1.000+ diseños de la competencia) ese supuesto es optimista: `simulador/resultados/dia13.md` da **≈ 28,5 %** con la oferta actual y **≈ 43 %** si el anuncio ancla es el pack completo. Veredicto: sigue en **NO**, y la prueba de Etsy-EN debe hacerse con el pack completo. Detalle: `investigacion/15_ETSY_NUEVOS_ANUNCIOS.md`.

# VEREDICTO del simulador — v5 (Día 10, 2026-11-17) · PROVISIONAL

> Provisional porque el humano no ha elegido idea. **Estimaciones del modelo bajo supuestos conservadores, no garantías.**
> Datos: `../simulador/resultados/dia10.md` (20.000 corridas, semilla 42, cota correlacionada). Auditoría: `../investigacion/13_CANAL_MUERTO.md`.

## Respuesta corta
- **El v4 era optimista.** No tenía en cuenta que un canal nuevo puede dar **cero** visitas (lo más habitual según Ahrefs, Gumroad y Etsy). Con "canales muertos":
  - BB + inmobiliarias en Etsy-EN: **P(≥ 500 €) 66 % → 37 %**, mediana 784 → 300 €. Estrés: 24 %.
  - Mejor combinación probada, **BB + inmobiliarias y psicólogos en Etsy-EN: 42 %** (mediana 360 €, media 1.032 €).
  - Un solo producto: 27 % → **11 %**, con P(0 ventas) = 24 %.
- El resultado ahora es **bimodal**: si Etsy-EN arranca, se suele pasar de 500 € con holgura; si no arranca, casi nunca. Por eso la media (≈ 800–1.000 €) es mucho mayor que la mediana (≈ 300 €).
- **Veredicto v5: NO con los supuestos conservadores actuales** (ninguna combinación llega al 50 %). **Pero es un NO que se puede convertir en SÍ con un dato barato:** si la prueba de 5 anuncios en Etsy-EN muestra **≥ 260 visitas en el mes 2**, la probabilidad pasa a ≈ 65 %; con ≥ 170 visitas, ≈ 47 %.
- Consecuencia práctica: **no tiene sentido construir el catálogo completo antes de medir Etsy-EN.** La prueba (≈ 1 $, 5 anuncios) pasa a ser el paso n.º 1 de la Fase 3, no un extra.

## Qué cambia en la regla de la prueba
Ver `../investigacion/11_PLAN_VALIDACION_ETSY_EN.md` §3 (actualizada a v5): seguir con ≥ 260 visitas en el mes 2; ajustar con 130–259; repensar por debajo.

## Lo que sigue valiendo del v4
Etsy-EN es la palanca que más mueve el resultado; Hotmart aporta poco (+2 puntos); la web propia en español sola no basta.

---

## Anexo — VEREDICTO v4 (Día 8, 2026-11-12)

> Provisional porque el humano no ha elegido idea. **Estimaciones del modelo bajo supuestos conservadores, no garantías.**
> Datos: `../simulador/resultados/dia8.md` (20.000 corridas, semilla 42, cota correlacionada). Investigación: `../investigacion/10_CANALES_HOTMART_ETSY_EN.md`.

## Respuesta corta
- **Hotmart no arregla el canal**: en lugar de Etsy-ES baja BB de 42 % a 32 %; sumado a Etsy-ES sube solo a 50 % (base 343 €).
- **Etsy en inglés sí**: vender también el pack de inmobiliarias traducido (misma tienda de Etsy) lleva el catálogo a **P(≥ 500 €) ≈ 66 %**, **caso base 603 €**, mediana 789 €.
- Prueba de estrés (Etsy-EN 10–500 visitas/mes): **52 %**, base 375 €.
- **Veredicto v4: SÍ, CONDICIONADO.** El modelo conservador supera 500 € en el caso base y en la mediana con el catálogo **BB + inmobiliarias en inglés (Etsy)**, pero ese resultado se apoya en **un solo dato** de Etsy-EN (una tienda nueva con 24 ventas en 3 meses). Se puede pasar a Fase 3 cuando el humano elija B, con esta condición: **validar Etsy-EN pronto y barato** (pocos anuncios) antes de construir el catálogo completo.

## Qué hay que acertar sí o sí (tornado de `BB_todo`)
1. `etsy_max` (visitas de Etsy, ahora ES + EN): 190 € ↔ 2.853 €.
2. `p_etsy` (conversión en Etsy): 346 € ↔ 1.360 €.
3. `seo_max`: 600 € ↔ 971 €.

## Recomendación de canal
Web propia en español (Payhip) + **una tienda de Etsy con anuncios en español e inglés**. Hotmart queda como extra opcional (+1 punto, no compensa el trabajo al principio).

---

## Anexo — VEREDICTO v3 (Día 7)


> Sigue siendo provisional porque el humano no ha elegido idea. Son **estimaciones del modelo bajo supuestos conservadores, no garantías**.
> Datos: `../simulador/resultados/dia7.md` (20.000 corridas, semilla 42). Investigación: `../investigacion/09_ETSY_Y_SEGUNDO_SECTOR.md`.

## Respuesta corta
- **El v2 era demasiado optimista con Etsy.** En español, el comprador de plantillas para profesionales compra en Hotmart, Gumroad y webs propias, no en Etsy. Con un rango de Etsy conservador (10–400 visitas/mes en madurez, antes 20–800):
  - B en un sector: **P(≥ 500 €) 43 % → 28 %** (base 185 €).
  - **Catálogo BB (inmobiliarias + psicólogos): 58 % → 42 %** (base 275 €, mediana 408 €).
  - Prueba de estrés (Etsy 5–200): BB 29 %.
- **Veredicto v3: NO.** Con supuestos conservadores, el modelo no llega a 500 € ni en el caso base ni en la mediana. Según la regla de la Fase 2, **todavía no toca construir (Fase 3)**: hay que ajustar el **canal**, no el producto.
- El 2.º sector elegido con datos es **psicólogos** (47.396 colegiados sanitarios, búsquedas explícitas de "plantillas canva para psicologos" y poca competencia en español).

## Qué hay que acertar sí o sí (tornado BB, Etsy v3)
1. `etsy_max`: entre 141 € y 843 €. **Sigue siendo la variable dominante**, aunque ya acotada a la baja.
2. `seo_max`: entre 204 € y 576 €.
3. `p_etsy`: entre 177 € y 496 €.
4. `p_directa`: entre 208 € y 440 €.

Gráfica: `../simulador/resultados/tornado_BB.svg`.

## Qué hacer ahora (ajuste de canal, sin depender de la elección)
- **Modelar Hotmart como canal.** Es el canal en español con más señales: marketplace con afiliados que se llevan una comisión y el productor pone el porcentaje. Hay que investigar sus comisiones, la edad mínima (necesitará el adulto) y si su marketplace genera tráfico sin afiliados.
- **Probar Etsy en inglés** como mercado alternativo: mucha más demanda, pero saturado (anuncios con más de 3.000 reseñas). El dueño compite en diseño, no en idioma.
- Reestimar el SEO en español con los datos de autocompletado.

## Anexo — VEREDICTO v2 (Día 6, 2026-10-27), conservado como historial

> Sigue siendo provisional porque el humano no ha elegido idea. Son **estimaciones del modelo bajo supuestos conservadores, no garantías**.
> Datos: `../simulador/resultados/ajustes_v2.md` (20.000 corridas por variante, semilla 42, lanzamiento en junio de 2027, 12 meses). Supuestos nuevos: `modelo.md` §7.

## Respuesta corta
- **Ningún producto suelto llega a 500 € en el caso base**, aunque se ajuste. El mejor, **B con dos niveles (17 € y "pack agencia" de 29 €)**, se queda en 303 € en el caso base, con **P(≥ 500 €) = 43 %**.
- **Un catálogo de dos productos roza el umbral:** el caso base queda en 452–473 € (todavía por debajo), pero la mediana del Monte Carlo pasa a 615–666 € y **P(≥ 500 €) = 58–62 %** con la cota conservadora (correlacionada).
- **Veredicto v2:** NO en el escenario base estricto; **SÍ por poco** en la mediana del Monte Carlo, y solo con catálogo. Es suficiente para preparar la Fase 3, **con la condición** de diseñar el negocio como catálogo desde el principio y medir pronto el tráfico real de Etsy.

## Qué ajustes funcionan y cuáles no

| Ajuste | Efecto en P(≥ 500 €) | Conclusión |
|---|---|---|
| Subir el precio único (A a 21 €, B a 29 €) | A 22 → 18 % · B 39 → 29 % | ❌ Con elasticidad 1–2, la caída de la conversión se come la subida de precio. **Descartado** (se puede volver a probar con datos reales de una prueba A/B). |
| Nivel premium opcional (A 15/24 €, B 17/29 €) | A 22 → 25 % · B 39 → **43 %** | ✅ Sube el ticket medio sin perder compradores (supuesto: el premium no resta ventas al pack). **Adoptado.** |
| Escalera en Etsy (4 € → pack) | B 39 → 27 % | ❌ El producto barato canibaliza las ventas del pack en Etsy y el upsell es demasiado bajo. **Descartado.** |
| Catálogo A + B | → 62 % (correl.) / 72 % (indep.) | ✅ en números, pero son **dos productos muy distintos** (una herramienta web y unas plantillas): mucho trabajo. |
| **Catálogo B en dos sectores** (inmobiliarias + 2.º sector con la mitad de tráfico) | → **58 %** (correl.) / 69 % (indep.) | ✅ **Recomendado:** reutiliza el mismo flujo de trabajo en Canva, y el segundo sector cuesta mucho menos que el primero. |

## Por qué el catálogo funciona (y su trampa)
- Con un solo producto, todo depende de **un** valor de tráfico en Etsy, que es muy incierto. Con dos productos hay dos oportunidades, y el dominio y la tienda se pagan una sola vez.
- **Trampa:** el modelo no cuenta el doble de trabajo. Si construir el segundo producto retrasa o empeora el primero, la ventaja desaparece. Por eso el plan es: **primero B-inmobiliarias completo, y después el segundo sector** reutilizando las plantillas base.
- La cota "correlacionada" asume que si el vendedor o Etsy fallan en un producto, fallan también en el otro. Es la que se toma como referencia.

## Qué hay que acertar sí o sí (sin cambios respecto a v1)
1. **Las visitas en Etsy** (`etsy_max`) y **su conversión** (`p_etsy`). Siguen siendo los rangos más anchos y los que más mueven el resultado.
2. **Diseño original** (no se puede revender una plantilla de Canva apenas modificada ni usar elementos de Canva Pro sueltos), o el producto no se puede vender.
3. **Constancia** publicando en redes y Pinterest (el abandono está modelado con un 6 % al mes).

## Siguiente trabajo útil (no depende de la elección)
- Acotar `etsy_max` con datos gratuitos (autocompletado de Etsy, número de anuncios y reseñas en "plantillas inmobiliaria"/"real estate canva template").
- Elegir el 2.º sector de B con datos (clínicas estéticas, peluquerías, academias…).
- Tornado de sensibilidad del catálogo BB.

---

## Anexo — VEREDICTO v1 (Día 5, 2026-10-25), conservado como historial

> Provisional porque el humano todavía no ha elegido idea. Es una **estimación del modelo** bajo supuestos conservadores, **no una garantía**.
> Datos: `../simulador/resultados/resultados_fase2.md` (20.000 corridas por idea, semilla 42).

### Pregunta de salida de Fase 2: ¿el modelo conservador alcanza ≥ 500 €?

**No, en ninguna de las tres ideas.** En el escenario **base** (todos los parámetros en su mediana) ninguna llega a 500 € en 12 meses:

| Idea | Pesimista | Base | Optimista | P(≥ 500 €) | Ventas necesarias |
|---|---|---|---|---|---|
| A Opositores | −1 € | 151 € | 2.882 € | **22 %** | ≈ 48 |
| B Inmobiliarias | 9 € | 262 € | 3.301 € | **39 %** | ≈ 42 |
| C Estudiantes | −7 € | 79 € | 1.563 € | **9 %** | ≈ 106 |

### Qué ha cambiado respecto a la vista previa del Día 4
- La vista previa daba A 42 % · B 35 % · C 23 %. Con el embudo de dos etapas (visita → generador → compra ≈ 0,3 %) y el retraso del SEO, **A baja a la mitad y B pasa a ser la más fuerte**.
- La razón es el **canal Etsy**: da visitas desde el primer mes, sin esperar a Google, y convierte directamente (1–3 %). En B es el parámetro que más mueve el resultado (correlación +0,7).

### Qué hay que acertar sí o sí (sensibilidad)
- **A:** el tráfico de Google en madurez (`seo_max`) y la conversión del generador al pack (`p_compra`).
- **B:** las visitas en Etsy (`etsy_max`) y su conversión (`p_etsy`).
- **C:** el ticket de 7 € obliga a vender más de 100 unidades; aunque crezca el tráfico, sigue débil.

### Qué significa para el proyecto
1. Según la regla de la Fase 2, **ninguna idea pasa todavía a Fase 3 tal cual**. Toca **ajustar la idea** (volver a Fase 1 con lo aprendido), no empezar de cero.
2. Ajustes candidatos a simular en el Día 6 (sin coste real):
   - **Etsy + web en todas las ideas** desde el primer día (ya incluido en A y B).
   - **Subir el ticket:** packs por oposición concreta a 19–24 € (A) o un pack "agencia" de 29 € (B).
   - **Combinar A+B como catálogo** (dos públicos y dos canales): probar si la suma supera el umbral en la mediana.
   - **Producto escalera:** artículo barato en Etsy (3–5 €) que lleve al pack completo.
3. **Recomendación provisional actualizada: B (inmobiliarias)**, con A como alternativa sólida. El 🔴 sigue siendo tuyo: ver `../🔴_ACCION_REQUERIDA.md`.

### Límites conocidos del modelo
- Sin volúmenes absolutos de búsqueda: los rangos de tráfico son estimaciones [E] anchas.
- El rango de Etsy para B sale de anécdotas de vendedores, no de datos sistemáticos.
- La comparación de lanzamiento en febrero o junio de 2027 apenas cambia la probabilidad, porque se miden 12 meses desde el lanzamiento en ambos casos. **La ventaja de lanzar antes es llegar antes a esos 12 meses**, no vender más dentro de ellos.
