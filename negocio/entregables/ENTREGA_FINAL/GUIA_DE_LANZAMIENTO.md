# SIGUIENTE: borrador v0 (Día 31; edades de Canva y del hosting añadidas el Día 32). Falta: confirmar idea elegida; rellenar nombres/dominio definitivos; repasar cifras con la última corrida del simulador antes de mayo.

# Guía de lanzamiento — Plantillas de Canva para inmobiliarias (idea B)

> **Borrador v0 — Día 31 (2026-12-15).** Se escribe por adelantado para la idea **B**, que es la recomendada. **Todavía no está elegida**: si se elige A o C, se reutiliza la estructura (pasos 1–4 y 8–12 casi no cambian) y se rehacen las partes del producto.
> **Para quién es:** Adrián y el adulto responsable, para leerla juntos, en orden.
> **Qué no es:** una promesa. El simulador estima hoy un **≈ 30 %** de probabilidad de llegar a 500 € con este plan antes de probar nada (`modelo/VEREDICTO.md`). La prueba de Etsy en inglés (Fase 2 de esta guía) es lo que dirá si merece la pena seguir.

**Leyenda**
- 🔴 = lo hace **el adulto**: pagar, dar datos personales o bancarios, verificar identidad o aceptar condiciones legales.
- 🧒 = lo puede hacer Adrián solo.
- ⏱ = tiempo aproximado [estimación].
- 💶 = cuesta dinero.

---

## Resumen en una pantalla

| Fase | Qué | Quién | Tiempo | Coste |
|---|---|---|---|---|
| 0 | Decidir y repartir papeles | Los dos | 30 min | 0 € |
| 1 | Montar el producto en Canva | 🧒 (cuenta: 🔴) | 6–10 h en 1–2 semanas | 0 € |
| 2 | Prueba de Etsy en inglés (8 semanas) | 🔴 abre, 🧒 mide | 45 min + 5 min/2 semanas | ≈ 0,20–1 $ |
| 3 | Decidir con el dato | Los dos | 30 min | 0 € |
| 4 | Web propia + cobro (si la prueba sale bien) | 🔴 + 🧒 | 2–3 h | ≈ 10–15 €/año de dominio (opcional) |
| 5 | Primer día, primera semana, primer mes | 🧒 (+🔴 para dinero) | 2–4 h/semana | 0 € |
| 6 | Impuestos y papeles | 🔴 | según caso | según caso |

**Coste total mínimo:** menos de 1 $ (solo la prueba). **Con web y dominio propio:** ≈ 15 € el primer año. Todo por debajo del límite de 50 € fijado el Día 1.

---

## Fase 0 — Antes de empezar (los dos, 30 min)

1. **Leer juntos esta guía entera** y el resumen de `modelo/VEREDICTO.md`. Que el adulto entienda que lo probable *no* es ganar 500 € en el primer mes: la mitad de las simulaciones se quedan bastante por debajo.
2. 🔴 **Elegir la idea** y escribirlo en `negocio/RESPUESTA_HUMANO.md`:
   ```
   Elijo: B
   Comentarios: (opcional)
   ```
3. **Repartir papeles** (recomendado):
   - **Adrián:** diseña en Canva, prepara textos e imágenes, mide los datos, contesta mensajes de clientes (con el adulto al tanto).
   - **Adulto:** titular de todas las cuentas que cobran (Etsy, Payhip, PayPal/Stripe), cuenta bancaria, impuestos, aceptar condiciones, revisar licencias.
4. 🔴 **Elegir un correo para el negocio.** Mejor uno nuevo y gratuito (p. ej. una cuenta nueva de Gmail) que gestiona el adulto, para no mezclar con el correo personal ni del colegio. No pongáis el nombre real de Adrián en público.

---

## Fase 1 — Montar el producto (🧒, ≈ 6–10 h)

> Todo el diseño ya está hecho como maqueta: `producto/maquetas/index.html` (inmobiliarias) y `producto/maquetas_psicologos/index.html` (psicólogos, solo si se llega al 2.º sector). Se trata de **copiarlo en Canva**.

5. 🔴 **Crear la cuenta gratuita de Canva** (o autorizar la de Adrián). *Edad mínima (verificado el Día 32):* según sus condiciones de uso, Canva exige **13 años** o la edad de consentimiento de datos del país. En España esa edad es **14 años** (LOPDGDD, art. 7). Un resumen de terceros indica que de 13 a 18 años hace falta permiso y supervisión de un adulto. → Adrián puede tener su propia cuenta con permiso del adulto, pero **los enlaces de plantilla que se venden conviene crearlos en una cuenta del adulto**, para que no se pierdan si se cierra la cuenta del menor. ([canva.com/policies/terms-of-use](https://canva.com/policies/terms-of-use/), [eSafety](https://esafety.gov.au/key-topics/esafety-guide/canva))
6. 🧒 **Montar los 34 diseños** en inglés y en español, en las 3 paletas, siguiendo las medidas de las maquetas.
   - ⚠️ Usa **solo elementos gratuitos** (sin la corona de Pro). Así el comprador puede editarlas con Canva gratis y se cumple la licencia de Canva para vender plantillas.
   - ⚠️ **No** metas logos de portales inmobiliarios (Idealista, Fotocasa…) ni fotos de casas reales sin licencia.
7. 🧒 **Sacar los enlaces de plantilla**: en Canva, *Compartir → Más → Enlace de plantilla*. Pégalos en `ENLACES` dentro de `producto/guia/guia.py` y ejecuta:
   ```
   python3 producto/guia/guia.py
   ```
   Así se regeneran los PDF que recibe el comprador.
8. 🧒 **Rehacer las imágenes de muestra** con capturas reales de Canva. Fotos de casas solo de Pexels o Unsplash. 🔴 El adulto comprueba que la licencia permite uso comercial.
9. 🧒 Comprobar que no falta nada:
   ```
   python3 producto/paquete_etsy.py --zip
   ```
10. 🔴 **Revisar el texto de la licencia para el comprador** (está dentro de la guía PDF): qué puede hacer con las plantillas (usarlas para su negocio) y qué no (revenderlas).

**Regla de oro:** no se pone a la venta nada que no esté terminado. Una reseña de 1 estrella en la primera semana cuesta más que dos semanas de retraso.

---

## Fase 2 — La prueba de Etsy en inglés (8 semanas)

La guía detallada, con todos los pasos y la tabla de medición, está en **`entregables/GUIA_PRUEBA_ETSY_EN.md`**. Resumen:

11. 🔴💶 **Abrir la tienda de Etsy a nombre del adulto.** Etsy exige que el titular sea mayor de 18 años; un menor de 13–17 solo puede vender con permiso y supervisión del tutor, en la cuenta del tutor ([normas de Etsy](https://help.etsy.com/hc/en-gb/articles/360040983333-Can-Minors-Sell-on-Etsy)). Etsy pedirá identidad, banco y tarjeta: **solo el adulto** los introduce. Si aparece una tarifa de apertura, el adulto decide.
12. 🔴💶 **Publicar el anuncio ancla** (pack completo, 22 $; el anuncio cuesta 0,20 $). Textos listos en `entregables/paquete_etsy_anuncio1/`. **No** activar Etsy Ads (de pago).
13. 🧒 **Apuntar cada 2 semanas** visitas, favoritos y ventas en `negocio/RESPUESTA_HUMANO.md` (la tarea diaria los lee y los mete en el simulador).
14. 🧒 **No tocar el anuncio** durante la prueba, salvo lo que diga la regla secundaria de la guía.

---

## Fase 3 — Decidir con el dato (semana 8–9, los dos)

15. Mirar las **visitas del mes 2** (semana 8 menos semana 4):

| Visitas en el mes 2 | Qué hacer |
|---|---|
| **260 o más** | ✅ Seguir: Fase 4 completa (web propia, pack de psicólogos, más anuncios). |
| 130–259 | 🟡 Seguir con ajustes (mejorar portada y título, añadir psicólogos en inglés) y medir 2 semanas más. |
| 45–129 | 🟠 Repensar: otro sector o volver a la investigación. |
| menos de 45 | ❌ Parar. Se ha perdido ≈ 1 $ y unas horas. Es un buen resultado: se ha descartado un fracaso barato. |

Las probabilidades estimadas de cada fila están en la guía de la prueba. Son de un modelo, no garantías.

---

## Fase 4 — Web propia y cobro (solo si la Fase 3 sale ✅ o 🟡)

> La web ya existe en `negocio/web/` (`index.html`, `psicologos.html`, `legal.html`). Es estática: no necesita servidor ni base de datos. Los botones de compra están desactivados hasta tener los enlaces de Payhip.

### 4.1 Nombre y dominio
16. 🧒 **Elegir el nombre definitivo.** «CasaPost» y «ConsultaPost» son provisionales y **no están comprobados**. Antes de decidir, buscar el nombre en Google, en Instagram y en el buscador de marcas de la OEPM (gratis) para no chocar con una marca existente.
17. 🔴💶 (Opcional) **Comprar el dominio** (.es o .com, ≈ 10–15 €/año [estimación; comprobar el precio el día de la compra]). Se puede empezar sin dominio, con la dirección gratuita del hosting, y comprarlo más adelante.

### 4.2 Publicar la web (gratis)
18. 🔴 **Crear la cuenta de hosting** en **Netlify** o **Cloudflare Pages** (planes gratuitos para sitios estáticos). *Edad (verificado el Día 32):* el acuerdo de Netlify fija un mínimo de **13 años** (o más, según el país). En Cloudflare, sus condiciones web piden **18** y el acuerdo de suscripción no está claro. → La cuenta la abre **el adulto**: es lo más sencillo y deja la web a nombre del mismo titular que el cobro. ([Netlify self-serve agreement](https://www.netlify.com/legal/self-serve-subscription-agreement.md), [Cloudflare website terms](https://cloudflare.com/fr-fr/website-terms))
    - ⚠️ **No usar GitHub Pages para esto**: sus condiciones limitan su uso para tiendas o sitios que sirvan sobre todo para vender ([documentación de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)).
19. 🧒 **Subir la carpeta `negocio/web/`** (en Netlify basta con arrastrarla a la página de *Deploys*). Abrir la dirección que da el hosting en el móvil y en el ordenador y comprobar que todo se ve bien.
20. 🔴 Si se compró dominio: conectarlo desde el panel del hosting (el propio hosting explica qué registros DNS poner) y activar HTTPS.

### 4.3 Cobro
21. 🔴💶 **Crear la cuenta de Payhip a nombre del adulto** y conectar PayPal o Stripe (también a su nombre; PayPal exige 18+, y Stripe exige que un tutor sea el titular si el vendedor es menor). Plan gratuito: Payhip se queda un **5 %** por venta, más la comisión de PayPal o Stripe ([ayuda de Payhip](https://help.payhip.com/article/102-what-are-the-fees)). Con 17 € de precio quedan ≈ 15 € netos por venta [estimación].
22. 🧒 Subir a Payhip los PDF del producto (guía con los enlaces de Canva + calendario), con el mismo título, descripción y precio que en la web (17 €).
23. 🧒 Pegar el enlace de compra de Payhip en los botones de `index.html` (y de `psicologos.html` si ya está ese pack) y quitar el estado «desactivado». Volver a subir la web.
24. 🔴 **Hacer una compra de prueba** (Payhip permite cupones del 100 %): comprobar que llega el correo y que los enlaces de Canva abren la plantilla.

### 4.4 Textos legales
25. 🔴 **Completar `legal.html`** con los datos del titular (el adulto): nombre o razón social, NIF, correo de contacto. En España la ley de servicios de la sociedad de la información (LSSI) pide que una web que vende muestre estos datos. Añadir una política de privacidad sencilla (la web no usa cookies ni recoge datos; Payhip gestiona los datos de la compra).
26. 🔴 Revisar la política de devoluciones: en productos digitales descargados al momento, la ley permite no aceptar devoluciones **si el comprador lo acepta expresamente antes de descargar**. Payhip tiene una casilla para eso: activarla.

---

## Fase 5 — Salir al mercado

### El primer día (≈ 1 h)
27. 🧒 Comprobar los enlaces una última vez (web → Payhip → descarga → Canva).
28. 🧒 Publicar 3 pines en Pinterest (cuenta del negocio, 🔴 la crea el adulto) con las imágenes del pack y el enlace a la web. Pinterest es el canal gratuito con más sentido para plantillas.
29. 🔴 (Opcional) Si el adulto conoce a algún agente inmobiliario, enseñarle el pack y pedirle su opinión sincera. Nada de spam ni mensajes masivos.

### La primera semana (≈ 2–4 h)
30. 🧒 Un pin nuevo cada día (hay 34 diseños: material para más de un mes).
31. 🧒 Contestar en menos de 24 h cualquier mensaje de Etsy o de correo. Si alguien pide algo que no está claro, decirlo con honestidad.
32. 🧒 Apuntar visitas y ventas en `RESPUESTA_HUMANO.md` el domingo.

### El primer mes
33. 🧒 Si llega la primera venta: pedir con educación una reseña (en Etsy, no se puede ofrecer nada a cambio).
34. 🧒 Si la Fase 3 salió ✅: montar el **pack de psicólogos** (solo después de la 🔴 **revisión ética** de sus textos: `🔴_ACCION_REQUERIDA.md` §5).
35. Los dos: a final de mes, mirar los números con el simulador (la tarea diaria lo hace si los datos están en `RESPUESTA_HUMANO.md`) y decidir si seguir, ajustar o parar.

**Cosas que NO hacer**
- No pagar anuncios (Etsy Ads, Instagram, Google) sin haberlo decidido antes los dos y con un límite escrito. 🔴💶
- No comprar cursos, «packs para vender más» ni herramientas de pago.
- No prometer resultados a los clientes («consigue más ventas de pisos»). El producto es diseño, no asesoría.
- No dar datos personales de Adrián (nombre completo, colegio, ciudad) en la web, en Etsy ni en redes.

---

## Fase 6 — Dinero e impuestos (🔴, el adulto)

36. 🔴 Todo el dinero entra en cuentas del adulto. Lo que se le dé a Adrián es decisión de la familia.
37. 🔴 **Consultar con una gestoría o con la Agencia Tributaria** cómo declarar estos ingresos (en España suelen ir en la declaración de la renta; si las ventas son habituales puede hacer falta darse de alta como actividad económica). Esta guía **no** es asesoramiento fiscal: depende de la situación de cada familia.
38. 🔴 Guardar los justificantes que dan Etsy y Payhip (informes de ventas y comisiones) cada trimestre.

---

## Lista de comprobación final

- [ ] Idea elegida en `RESPUESTA_HUMANO.md`
- [ ] 34 diseños montados en Canva (solo elementos gratuitos)
- [ ] Guía PDF regenerada con los enlaces reales
- [ ] Imágenes de muestra con capturas reales y fotos con licencia
- [ ] 🔴 Tienda de Etsy a nombre del adulto
- [ ] Prueba de Etsy-EN medida durante 8 semanas
- [ ] Decisión de la Fase 3 tomada y escrita
- [ ] 🔴 Payhip + PayPal/Stripe a nombre del adulto
- [ ] Web publicada en Netlify o Cloudflare Pages, con botones activos
- [ ] 🔴 `legal.html` completo
- [ ] Compra de prueba hecha
- [ ] 🔴 Revisión ética del pack de psicólogos (si se publica)

---

*Fuentes consultadas el 2026-12-15: [comisiones de Payhip (ayuda oficial)](https://help.payhip.com/article/102-what-are-the-fees), [qué es GitHub Pages y sus limitaciones de uso](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages), [Etsy y menores](https://help.etsy.com/hc/en-gb/articles/360040983333-Can-Minors-Sell-on-Etsy). Las comisiones y precios cambian: comprobadlos el día que abráis cada cuenta.*
