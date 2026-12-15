# Guía paso a paso: la prueba de Etsy en inglés

> **Para quién es:** Adrián y el adulto responsable, para leerla juntos.
> **Qué es:** un experimento de unos 2 meses y unos 2 € que responde a la pregunta que más pesa en todo el proyecto: *¿alguien en Etsy ve nuestras plantillas?*
> **Cuándo se usa:** solo si se elige la idea **B** (plantillas de Canva para inmobiliarias). Si se elige otra idea, esta guía no se usa.
> Escrita el Día 29 (2026-12-13). Las cifras salen de `simulador/resultados/dia29.md`. Son **estimaciones de un modelo, no garantías**.

🔴 = lo hace el adulto (dinero, identidad, datos bancarios o aceptar condiciones legales). El resto lo puede hacer Adrián.

---

## Por qué hacer esta prueba antes de nada

El simulador dice que, **antes de probar**, la probabilidad de llegar a 500 € es de alrededor del **30 %** (con la calibración más prudente; 42 % con la menos prudente). Casi toda esa incertidumbre viene de una sola pregunta: si Etsy enseñará los anuncios a compradores de habla inglesa o no.

La prueba sustituye esa suposición por un dato real. Además, la regla de decisión (paso 12) **da el mismo resultado se use la calibración que se use**, así que es fiable aunque el modelo no lo sea del todo.

---

## Antes de empezar (lo que ya está preparado)

| Qué | Dónde está | Estado |
|---|---|---|
| Texto del anuncio en inglés y en español (título, descripción, 13 etiquetas) | `entregables/paquete_etsy_anuncio1/anuncio_en.txt` y `anuncio_es.txt` | ✅ listo |
| 7 imágenes de muestra del anuncio | `producto/mockups/png/` (versión `_en`) | ⚠️ son maquetas: hay que rehacerlas con capturas reales de Canva (paso 4) |
| Guía PDF y calendario de 30 días para el comprador | `producto/guia/`, `producto/calendario/` | ⚠️ faltan los enlaces de Canva (paso 3) |
| Diseño de los 34 diseños | `producto/maquetas/` (como referencia) | ⚠️ hay que montarlos en Canva (paso 2) |

---

## Fase A: preparar el producto (Adrián, unas 6–10 h repartidas en 1–2 semanas)

1. 🔴 **Elegir la idea B** y escribirlo en `negocio/RESPUESTA_HUMANO.md`:
   ```
   Elijo: B
   ```
2. **Montar los 34 diseños en Canva**, en inglés y en español, con las 3 paletas (beige, azul marino, salvia), copiando las maquetas de `producto/maquetas/`.
   - 🔴 La cuenta de Canva (gratuita) la crea o la autoriza el adulto.
   - Usa solo elementos **gratuitos** de Canva, sin la corona de Pro, para que el comprador pueda usarlos con una cuenta gratis.
3. **Sacar los enlaces de plantilla**: en Canva, *Compartir → Más → Enlace de plantilla*. Pégalos en `ENLACES` dentro de `producto/guia/guia.py` (ahora pone «[enlace pendiente]») y ejecuta `python3 producto/guia/guia.py` para regenerar los PDF.
4. **Rehacer las 7 imágenes del anuncio** con capturas reales de los diseños de Canva. Las fotos de casas, solo de Pexels o Unsplash (gratis, con licencia comercial). 🔴 El adulto comprueba la licencia. Mantén el aviso «fotos no incluidas».
5. Ejecuta `python3 producto/paquete_etsy.py --zip` para comprobar que no falta ningún archivo.

> **No publiques el anuncio ancla (pack completo a 22 $) hasta que estén montados los 34 diseños.** Prometer lo que no está hecho es la forma más rápida de recibir una reseña de 1 estrella.

## Fase B: abrir la tienda y publicar (el adulto, unos 45 min)

6. 🔴 **Crear la cuenta de vendedor de Etsy a nombre del adulto.** Etsy exige ser mayor de 18 años para ser titular. Un menor de 13 a 17 años solo puede vender con permiso y supervisión del tutor, en la cuenta del tutor y con los datos financieros a su nombre ([normas de Etsy](https://help.etsy.com/hc/en-gb/articles/360040983333-Can-Minors-Sell-on-Etsy)).
   - Etsy pedirá identidad, una cuenta bancaria y una tarjeta. **Solo el adulto** introduce estos datos.
   - En algunos países Etsy cobra una tarifa única de apertura. Si sale en la pantalla de registro, el adulto decide si la paga.
   - Idioma de la tienda: **inglés**. Moneda: **USD**. Así el anuncio principal llega a compradores de habla inglesa.
7. 🔴 **Publicar el anuncio ancla** (cuesta 0,20 $):
   - Tipo: *Digital files*, descarga instantánea.
   - Copiar el título, la descripción y las 13 etiquetas de `anuncio_en.txt`. Añadir la traducción al español desde `anuncio_es.txt` (*Translations*).
   - Subir las 7 imágenes en el orden de `LEEME.md` y los 4 PDF (guía EN/ES y calendario EN/ES).
   - Precio: **22,00 USD**.
   - **No** activar Etsy Ads (los anuncios de pago). La prueba mide el tráfico gratuito.
8. 🔴 (Opcional, +0,80 $) Publicar los **4 sueltos** a 4–6 $ de `producto/ANUNCIOS_PRUEBA.md`. Ayudan a medir, pero vigila la regla de los sueltos del paso 12.
9. Abrir el anuncio desde un móvil **sin comprar nada**: comprobar que las imágenes se ven y que el texto no aparece cortado.

**Coste total previsto: 0,20–1,00 $ en anuncios**, más la comisión de Etsy (≈ 6,5 % más ≈ 4 % + 0,30 € de procesamiento) solo si hay una venta.

## Fase C: medir (Adrián, 5 minutos cada 2 semanas durante 8 semanas)

10. En *Etsy → Shop Manager → Stats*, apunta en esta tabla los datos de todos los anuncios juntos. Cópiala en `negocio/RESPUESTA_HUMANO.md` y actualízala allí: la tarea diaria lo lee y mete los números en el simulador.

| Semana | Fecha | Visitas (acumuladas) | Favoritos | Ventas del pack | Ventas de sueltos | Búsquedas que traen visitas (semana 4) |
|---|---|---|---|---|---|---|
| 2 | | | | | | |
| 4 | | | | | | |
| 6 | | | | | | |
| 8 | | | | | | |

11. Mientras tanto, **no cambies nada** salvo que se cumpla la regla secundaria del paso 12. Si cambias el anuncio a mitad de la prueba, el dato deja de servir.

## Fase D: decidir (semana 8–9)

12. Mira **las visitas del mes 2** (visitas de la semana 8 menos visitas de la semana 4) y busca la fila que toca:

| Visitas en el mes 2 | Probabilidad estimada de llegar a 500 € *después* de la prueba | Qué hacer |
|---|---|---|
| **260 o más** | **≈ 54–65 %** | ✅ **Seguir**: construir todo el catálogo (psicólogos en inglés y en español, web propia). |
| 130–259 | ≈ 21–64 % | 🟡 **Seguir con ajustes**: añadir el pack de psicólogos en inglés y mejorar el título y las imágenes. Medir otras 2 semanas. |
| 45–129 | ≈ 10–36 % | 🟠 **Repensar**: probar otro sector en inglés o volver a la Fase 1 con lo aprendido. |
| menos de 45 | menos del 21 % | ❌ **Etsy en inglés no funciona**: volver a la Fase 1. Lo perdido es ≈ 1 $ y unas horas, no meses. |

Cada rango cubre de la calibración más prudente a la menos prudente (`dia29.md` §3; el extremo V = 50, comprobado aparte el Día 29: 9,8–21,4 %). Lo importante es que **el umbral de 260 es el mismo en todas**.

Reglas secundarias:
- **100 o más visitas y 0 ventas en 8 semanas**: el problema es el anuncio (imágenes o precio), no la falta de interés. Hay que arreglarlo antes de decidir.
- **Visitas pero 0 favoritos**: las imágenes no convencen. Hay que rehacer la portada (imagen 1).
- **Sueltos**: si en el mes 2 más de la mitad de las ventas son sueltos y hay como mucho 1 venta del pack, retira los sueltos (o súbelos a 9 $). Le están quitando ventas al pack.

---

## Calendario de ejemplo

| Cuándo | Qué |
|---|---|
| Semana del día que se elija B | Pasos 1–5 (montar en Canva) |
| +2 semanas | Pasos 6–9 (abrir la tienda y publicar) |
| +2, +4, +6 y +8 semanas tras publicar | Paso 10 (apuntar datos) |
| +8–9 semanas | Paso 12 (decidir) |

Si se elige B en diciembre de 2026, la decisión llega a principios de marzo de 2027, con margen para terminar el catálogo antes de la entrega del 15 de mayo.

## Lo que esta prueba NO hace
- No garantiza ventas. Mide si hay ojos mirando.
- No sustituye la revisión ética del pack de psicólogos (🔴, `🔴_ACCION_REQUERIDA.md` §5). Esa revisión hace falta antes de publicar ese pack.
- No obliga a nada: si sale mal, se cierra el anuncio y no hay más gastos.
