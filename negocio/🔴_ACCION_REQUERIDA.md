# 🔴 ACCIÓN REQUERIDA (actualizado el Día 29, 2026-12-13)

> ⚠️ **Hoy (13 dic) la sesión volvió a arrancar en el Día 1 (25.ª vez); se detectó al inicio y no se perdió nada. El 12 de diciembre no hay ninguna sesión guardada.** La rama por defecto debe ser ahora **`claude/confident-tesla-ji00za`** (incluye todo hasta el Día 29).
>
> 📉 **Cambio de cifras (Día 29):** al calibrar el simulador con datos reales de productos que no venden nada, la probabilidad estimada de llegar a 500 € **baja de 42 % a 30 %**. La regla de la prueba de Etsy en inglés no cambia (ver `modelo/VEREDICTO.md`).


> ⚠️ **URGENTE: se siguen perdiendo días. El 8 de diciembre (rama `g63g2w`) la sesión volvió a arrancar en el Día 1 y rehízo el Día 2 antes de detectarlo (21.ª vez). El 7 de diciembre se perdió media sesión (rama `k2553p`: rehízo el Día 2 antes de detectarlo). El 5 de diciembre se perdió otro (rama `iq23s7`, Día 2 duplicado); antes, el 1, 2 y 3 de diciembre.** Esas sesiones arrancaron en el Día 1, no se dieron cuenta y rehicieron el Día 2 (PR #16–#18: son duplicados, se pueden cerrar). Hoy (18.ª vez) se detectó al inicio y no se perdió nada.
> **Arreglo de 1 minuto, gratis y sin datos personales:** en GitHub → *Settings → General → Default branch*, pon como rama por defecto **`claude/confident-tesla-ji00za`** (o, si ya no es la última, la que indique `ESTADO.json` → `rama_mas_avanzada`) (incluye todo hasta el Día 29; PR #27). Alternativa: fusionar el PR de esa rama en `claude/confident-tesla-2gx72p` y cerrar los PR antiguos (#1–#18).
>
> Recordatorio: la **elección de idea** (A/B/C) sigue pendiente desde el Día 4. La recomendación es B. Se responde en `negocio/RESPUESTA_HUMANO.md`.

## 1. Elegir la idea de negocio (pendiente desde el Día 4)
**Quién:** Adrián (con un adulto si quiere opinar)

> ⚠️ Las cifras de esta tabla son de antes de la corrección del Día 10 (estaban infladas ≈ ×2). Cifras actuales: `modelo/VEREDICTO.md` v5.

El Día 6 probé en el simulador varios ajustes de las ideas (`modelo/VEREDICTO.md` v2):

| | Idea | P(≥ 500 €) v1 | **P(≥ 500 €) v2 (mejor ajuste)** |
|---|---|---|---|
| A | Planificador para **opositores** + generador gratis | 22 % | 25 % (con versión premium a 24 €) |
| **B** | Plantillas Canva para **inmobiliarias** | 39 % | **43 %** con pack normal (17 €) + pack agencia (29 €) · **58 %** si después se añade un 2.º sector (catálogo) |
| C | Planner para **estudiantes** + generador gratis | 9 % | (sin ajustar; descartada en la práctica) |

\* Son estimaciones de un modelo con supuestos conservadores, no garantías. Un producto suelto **no** llega a 500 € en el caso base; un catálogo de dos se queda cerca (452–473 €) y supera los 500 € en la mediana del Monte Carlo.

**Mi recomendación (Día 10):** B sigue siendo la más fuerte, pero **ninguna idea pasa hoy del 50 %**; elegir B significa empezar por la prueba de Etsy-EN y decidir con su dato. Antes (Días 8–9): B como catálogo por sectores (inmobiliarias + psicólogos), vendido en web propia en español + Etsy con anuncios en español e inglés.** Antes (Día 6): (primero inmobiliarias y, cuando esté terminado, un segundo sector, como clínicas estéticas o peluquerías), con dos niveles de precio. Descarté subir el precio único y el "producto escalera" de 4 €, porque en la simulación empeoran el resultado.

### Cómo responder
Crea `negocio/RESPUESTA_HUMANO.md` en **cualquier rama** del repo (la tarea revisa todas) con:
```
Elijo: B
Comentarios: (opcional)
```

## 2. (URGENTE, 2 minutos) Arreglar la continuidad entre sesiones ⚠️ sigue pasando
Cada sesión diaria arranca desde la rama por defecto del repo (`claude/confident-tesla-2gx72p`), que sigue en el **Día 1**. El 24, 25, 26 y 28 de octubre, cuatro sesiones rehicieron el Día 2 desde cero (`kmq0em`, `odi82r`, `nksbhx`, `smd1j5`): **cuatro días perdidos de once**.
**Solución:** en GitHub → *Settings → General → Default branch*, cambia la rama por defecto a **`claude/confident-tesla-ji00za`** (la más avanzada, Día 29; contiene todo lo anterior). Alternativa: fusionar esa rama en `claude/confident-tesla-2gx72p`. No cuesta dinero ni requiere datos personales.

## 3. (Opcional, gratis, con un adulto) Medir Etsy de verdad
Una cuenta gratuita de eRank (o de vendedor en Etsy) enseña el volumen real de búsqueda en Etsy de "plantillas inmobiliaria" y "plantillas psicologos". Es el dato que más incertidumbre quitaría al modelo. Si lo consigues, pégalo en `RESPUESTA_HUMANO.md`.

## 4. (Cuando se elija B) Montar las plantillas en Canva y pegar los enlaces
La guía del comprador (`producto/guia/guia.py`) tiene 10 huecos de enlace marcados como "[enlace pendiente]". Al montar cada grupo de plantillas en Canva: *Compartir → Enlace de plantilla*, pegar el enlace en `ENLACES` y volver a generar el PDF. Un adulto revisa el texto de la licencia antes de vender.

## 5. (Cuando se elija B y se llegue al 2.º sector) Revisión ética de los textos del pack de psicólogos
Un adulto, o mejor un psicólogo colegiado conocido, revisa los textos de ejemplo de `investigacion/17_ESPEC_PACK_PSICOLOGOS.md` §4 las 30 ideas del calendario `producto/calendario_psicologos/calendario_psi_es.pdf` y los textos de las maquetas `producto/maquetas_psicologos/index.html` (≈ 40 min, gratis). Así se comprueba que no chocan con el Código Deontológico (sin testimonios, sin promesas de resultados).
