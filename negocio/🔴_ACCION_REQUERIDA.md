# 🔴 ACCIÓN REQUERIDA (actualizado el Día 32, 2026-12-16)

> 🆕 **Día 32:** ya está el borrador del **informe de simulación**: `entregables/ENTREGA_FINAL/INFORME_DE_SIMULACION.md` (≈ 30 % de llegar a 500 € antes de probar nada; 54–65 % si la prueba de Etsy-EN da ≥ 260 visitas en el mes 2). ⚠️ Hoy la sesión volvió a arrancar en el Día 1 (**28.ª vez**) y rehízo el Día 2 antes de detectarlo. Se corrigió sin pérdidas. **La rama por defecto debería ser ahora `claude/confident-tesla-5f31yu`** (incluye todo hasta el Día 32). Hay 30 PR abiertos; el que importa es el **#30**.

> 🆕 **Día 31:** hay un borrador de la **guía de lanzamiento** completa para B: `entregables/ENTREGA_FINAL/GUIA_DE_LANZAMIENTO.md`. Leedla juntos (adulto + Adrián): explica qué haría cada uno y qué cuesta (menos de 1 $ para la prueba; ≈ 15 € el primer año con dominio). Hoy la sesión arrancó otra vez en el Día 1 (27.ª vez), pero se detectó antes de trabajar y no se perdió nada.

> ⚠️ **Hoy (14 dic) la sesión volvió a arrancar en el Día 1 (26.ª vez). Rehízo el Día 2 (≈ 20 min) antes de detectarlo, y se anuló sin pérdidas.** La rama por defecto debe ser ahora **`claude/confident-tesla-mcyz32`** (incluye todo hasta el Día 31). Hay **27 PR abiertos**: casi todos son duplicados o pasos intermedios; el único que importa es el de la rama más avanzada.
>
> 📉 **Cifras actualizadas (Días 29–30):** con el simulador calibrado, la probabilidad estimada de llegar a 500 € es del **30 %** para el plan recomendado (B como catálogo + Etsy en inglés). Hoy se recalcularon también A y C con el mismo modelo: **B sigue siendo la más fuerte en todas las calibraciones** (tabla de §1).

> ⚠️ **URGENTE: se siguen perdiendo días. El 8 de diciembre (rama `g63g2w`) la sesión volvió a arrancar en el Día 1 y rehízo el Día 2 antes de detectarlo (21.ª vez). El 7 de diciembre se perdió media sesión (rama `k2553p`: rehízo el Día 2 antes de detectarlo). El 5 de diciembre se perdió otro (rama `iq23s7`, Día 2 duplicado); antes, el 1, 2 y 3 de diciembre.** Esas sesiones arrancaron en el Día 1, no se dieron cuenta y rehicieron el Día 2 (PR #16–#18: son duplicados, se pueden cerrar). Hoy (18.ª vez) se detectó al inicio y no se perdió nada.
> **Arreglo de 1 minuto, gratis y sin datos personales:** en GitHub → *Settings → General → Default branch*, pon como rama por defecto **`claude/confident-tesla-mcyz32`** (o, si ya no es la última, la que indique `ESTADO.json` → `rama_mas_avanzada`) (incluye todo hasta el Día 31). Alternativa: fusionar el PR de esa rama en `claude/confident-tesla-2gx72p` y cerrar los PR antiguos (#1–#18).
>
> Recordatorio: la **elección de idea** (A/B/C) sigue pendiente desde el Día 4. La recomendación es B. Se responde en `negocio/RESPUESTA_HUMANO.md`.

## 1. Elegir la idea de negocio (pendiente desde el Día 4)
**Quién:** Adrián (con un adulto si quiere opinar)

Comparación justa (Día 30, `simulador/resultados/dia30.md`): **mismo modelo y misma calibración para las tres** (44 % de productos sin ventas, como en Gumroad). Cada idea se vende suelta en web + Etsy en español:

| | Idea | P(≥ 500 €), producto suelto | P(0 ventas) | Mejor plan conocido |
|---|---|---|---|---|
| A | Planificador para **opositores** + generador gratis | 6–7 % | 41 % | — |
| **B** | Plantillas Canva para **inmobiliarias** | **11–13 %** | 38 % | **30 %** como catálogo (inmobiliarias + psicólogos) con Etsy en inglés · **54–65 %** si la prueba de Etsy-EN da ≥ 260 visitas en el mes 2 |
| C | Planner para **estudiantes** + generador gratis | 3 % | 37 % | — |

\* Son estimaciones de un modelo con supuestos conservadores, no garantías. Ningún producto suelto llega a 500 € en la mayoría de simulaciones (las medianas van de 15 a 40 €). Solo el catálogo de B con Etsy en inglés se acerca, y la prueba de Etsy-EN es lo que decide.

**Mi recomendación (Día 30, sin cambios desde el Día 10):** B sigue siendo la más fuerte, pero **ninguna idea pasa hoy del 50 %**; elegir B significa empezar por la prueba de Etsy-EN y decidir con su dato. Antes (Días 8–9): B como catálogo por sectores (inmobiliarias + psicólogos), vendido en web propia en español + Etsy con anuncios en español e inglés.** Antes (Día 6): (primero inmobiliarias y, cuando esté terminado, un segundo sector, como clínicas estéticas o peluquerías), con dos niveles de precio. Descarté subir el precio único y el "producto escalera" de 4 €, porque en la simulación empeoran el resultado.

### Cómo responder
Crea `negocio/RESPUESTA_HUMANO.md` en **cualquier rama** del repo (la tarea revisa todas) con:
```
Elijo: B
Comentarios: (opcional)
```

## 2. (URGENTE, 2 minutos) Arreglar la continuidad entre sesiones ⚠️ sigue pasando
Cada sesión diaria arranca desde la rama por defecto del repo (`claude/confident-tesla-2gx72p`), que sigue en el **Día 1**. El 24, 25, 26 y 28 de octubre, cuatro sesiones rehicieron el Día 2 desde cero (`kmq0em`, `odi82r`, `nksbhx`, `smd1j5`): **cuatro días perdidos de once**.
**Solución:** en GitHub → *Settings → General → Default branch*, cambia la rama por defecto a **`claude/confident-tesla-5f31yu`** (la más avanzada, Día 32; contiene todo lo anterior). Alternativa: fusionar esa rama en `claude/confident-tesla-2gx72p`. No cuesta dinero ni requiere datos personales.

## 3. (Opcional, gratis, con un adulto) Medir Etsy de verdad
Una cuenta gratuita de eRank (o de vendedor en Etsy) enseña el volumen real de búsqueda en Etsy de "plantillas inmobiliaria" y "plantillas psicologos". Es el dato que más incertidumbre quitaría al modelo. Si lo consigues, pégalo en `RESPUESTA_HUMANO.md`.

## 4. (Cuando se elija B) Montar las plantillas en Canva y pegar los enlaces
La guía del comprador (`producto/guia/guia.py`) tiene 10 huecos de enlace marcados como "[enlace pendiente]". Al montar cada grupo de plantillas en Canva: *Compartir → Enlace de plantilla*, pegar el enlace en `ENLACES` y volver a generar el PDF. Un adulto revisa el texto de la licencia antes de vender.

## 5. (Cuando se elija B y se llegue al 2.º sector) Revisión ética de los textos del pack de psicólogos
Un adulto, o mejor un psicólogo colegiado conocido, revisa los textos de ejemplo de `investigacion/17_ESPEC_PACK_PSICOLOGOS.md` §4 las 30 ideas del calendario `producto/calendario_psicologos/calendario_psi_es.pdf` y los textos de las maquetas `producto/maquetas_psicologos/index.html` (≈ 40 min, gratis). Así se comprueba que no chocan con el Código Deontológico (sin testimonios, sin promesas de resultados).
