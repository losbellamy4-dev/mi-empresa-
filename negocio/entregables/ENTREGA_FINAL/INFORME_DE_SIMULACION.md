# SIGUIENTE: borrador v0 (Día 32). Antes de mayo: rehacer con la última corrida del simulador; si se hace la prueba Etsy-EN, sustituir §3 por el dato real; confirmar la idea elegida.

# Informe de simulación: ¿puede el negocio llegar a 500 €?

> **Borrador v0, Día 32 (2026-12-16).** Está escrito para la idea recomendada (**B**: plantillas de Canva para inmobiliarias + psicólogos). **La idea todavía no está elegida.**
> **Lo más importante:** todo lo que sigue son **estimaciones de un modelo con supuestos conservadores**. No son una predicción ni una garantía. El modelo sirve para descartar ideas malas y decidir qué medir primero, no para prometer dinero.

---

## 1. La respuesta corta

| Pregunta | Respuesta del modelo |
|---|---|
| ¿Llega a 500 € con supuestos conservadores? | **Todavía no.** Veredicto: **NO** (provisional). |
| Probabilidad estimada de ≥ 500 € netos en 12 meses (plan recomendado) | **≈ 30 %** (rango 24–42 % según cómo se calibre) |
| ¿Y si la prueba de Etsy en inglés sale bien (≥ 260 visitas en el mes 2)? | **≈ 54–65 %.** Aquí el veredicto pasaría a **SÍ** |
| Ingreso «típico» (mediana) antes de probar nada | ≈ 170 € |
| Probabilidad de no vender nada en 12 meses | ≈ 20 % (catálogo); ≈ 38–44 % (un producto suelto) |

**En una frase:** hoy el negocio tiene aproximadamente **1 posibilidad entre 3** de llegar a 500 €. Hay una prueba barata (menos de 1 $) que puede subirla a más de la mitad o decirnos que paremos antes de gastar tiempo.

Reproducido el Día 32: `python3 simulador/dia29.py` → referencia calibrada **30,2 %** (8.000 corridas, semilla 42; 31 s).

## 2. Qué se ha simulado

- **El negocio:** plantillas de Canva para redes sociales de inmobiliarias (y luego psicólogos), a 17 € en una web propia en español (Payhip) y en Etsy con anuncios en español e inglés (pack completo como ancla a 22 $).
- **12 meses** desde el lanzamiento (previsto en junio de 2027). Sin anuncios de pago.
- **Monte Carlo:** miles de «vidas posibles» del negocio, cada una con valores distintos de tráfico, conversión, abandono, etc., sacados de rangos documentados en `investigacion/06_BENCHMARKS_FASE2.md` y siguientes.
- **Canales que pueden morir:** cada canal (Google, redes, Etsy-ES, Etsy-EN, Hotmart) puede dar **cero visitas**, como pasa en la vida real. Calibrado para que un producto suelto no venda nada el 44 % de las veces, como en los datos de Gumroad.
- **Neto real:** después de comisiones de Payhip/Etsy, IVA del 21 %, reembolsos del 3 % y el dominio.

Modelo completo: `modelo/modelo.md`. Historial de veredictos: `modelo/VEREDICTO.md`.

## 3. Comparación de las tres finalistas (mismo modelo, misma calibración)

| Idea | P(≥ 500 €), producto suelto | P(0 ventas) | Mediana |
|---|---|---|---|
| A: planificador para opositores | 6–7 % | 41 % | 22–24 € |
| **B: plantillas para inmobiliarias** | **11–13 %** | 38 % | 35–40 € |
| C: planner para estudiantes | 3 % | 37 % | 15 € |
| **B como catálogo + Etsy en inglés** | **30 %** | 20 % | 170 € |

Fuente: `simulador/resultados/dia30.md` y `dia29.md`. El orden B > A > C se mantiene con todas las calibraciones probadas.

## 4. Por qué el resultado es «todo o nada»

El resultado es **bimodal**: o Etsy en inglés arranca y se pasa de 500 € con margen, o no arranca y casi nunca se llega. Por eso la **media** (≈ 700 €) es mucho mayor que la **mediana** (≈ 170 €). No hay que fiarse de la media.

Las variables que más mueven el resultado (tornado):
1. **Visitas en Etsy** (sobre todo en inglés).
2. **Conversión en Etsy** (de visita a compra).
3. **Tráfico de Google** a la web propia.

## 5. Los 3 riesgos principales que vigilar en el mundo real

1. **Que Etsy en inglés no traiga visitas.** Es el riesgo n.º 1 y lo que decide todo. *Cómo vigilarlo:* hacer la prueba de Etsy-EN (`entregables/GUIA_PRUEBA_ETSY_EN.md`) y mirar las visitas del mes 2: **≥ 260 → seguir**; 130–259 → ajustar anuncios y fotos; < 45 → repensar.
2. **Competencia y precio en Etsy.** Hay packs con cientos de diseños y miles de reseñas. Si nuestros anuncios no convierten (< 1 % de visitas a compra), el modelo se hunde aunque haya visitas. *Cómo vigilarlo:* ventas ÷ visitas cada mes en el panel de Etsy. Probar fotos y título antes de tocar el precio (en la simulación, el producto «escalera» de 4 € empeoró el resultado porque canibaliza el pack).
3. **Constancia y licencias.** El modelo supone que Adrián sigue publicando y manteniendo la tienda (abandono simulado: 6 % al mes). También supone que las plantillas usan **solo elementos gratuitos de Canva** y fotos con licencia comercial. Si esto falla, el producto no se puede vender. *Cómo vigilarlo:* calendario fijo de 3–5 h/semana y una revisión de licencias por parte del adulto antes de publicar.

## 6. Lo que el modelo NO sabe (límites honestos)

- **No tiene volúmenes de búsqueda reales** (sin Keyword Planner ni eRank). Los rangos de tráfico son anchos a propósito.
- **La calibración de «0 ventas» usa un dato de Gumroad de 2020**; puede haber cambiado.
- **No cuenta el doble trabajo** de hacer dos sectores. Si el segundo retrasa al primero, la ventaja del catálogo se reduce.
- **No modela** productos nuevos, subidas de precio ni ventas recurrentes (serían ganancia extra).
- Se basa en supuestos [E] marcados en cada documento. **Un dato real de la prueba vale más que todo el modelo.**

## 7. Qué hacer con este informe

1. 🔴 Elegir la idea (`negocio/RESPUESTA_HUMANO.md` → `Elijo: B`).
2. 🔴 Con un adulto: hacer la prueba de Etsy en inglés (menos de 1 $, 5 anuncios).
3. Volver a correr el simulador con el dato real (la tarea automática lo hace si se apuntan las visitas en `RESPUESTA_HUMANO.md`).
4. Decidir con la regla de §5.1. Si sale mal, parar es una **buena** noticia: se habrá descartado un fracaso barato.
