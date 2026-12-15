# Web (Fase 3) — v1, Día 18 (esqueleto v0: Día 9)

Sitio estático sin dependencias para la idea **B (plantillas Canva para inmobiliarias)**, preparado mientras se espera la elección del humano. Si se elige otra idea, se reutiliza la estructura (hero, qué incluye, precios, FAQ, legal).

- `index.html`: landing en español con los dos packs (17 € / 29 €). Botones de compra desactivados.
- `legal.html`: borrador de aviso legal (🔴 lo completa un adulto).
- Nombre "CasaPost": provisional, no comprobado (dominio ni marca).

🔴 Antes de publicar (lo hace un adulto): enlaces de Payhip, datos del titular, dominio, hosting (Netlify o Cloudflare Pages gratis; **no GitHub Pages**: sus condiciones limitan los sitios de venta — Día 31).

## Día 18
- Las tarjetas y la galería usan las maquetas reales (`assets/*.svg`, copiadas de `producto/maquetas/svg/`). Cuando Adrián monte las plantillas en Canva, hay que sustituirlas por capturas de verdad.
- La oferta queda alineada con los anuncios de Etsy: **34 diseños + calendario de 30 días**. Antes decía "38+", que no cuadraba.
- ⚠️ El **Pack Agencia (29 €)** promete 10 posts de temporada y 3 paletas extra que **aún no existen**. No se puede vender hasta crearlos; si no da tiempo, se quita la tarjeta.

## Día 27
- Nueva página `psicologos.html` (ConsultaPost, nombre provisional): pack de psicólogos a 17 €, con una sección "Pensado para el Código Deontológico", FAQ propias y 12 maquetas en `assets/psi/`. Enlazada desde el menú y el pie de `index.html`.
- Revisada en Playwright a 390 px y 1200 px: sin scroll horizontal y sin recursos rotos. Sin palabras de promesa ni de urgencia.
- 🔴 Antes de vender: enlace de Payhip (adulto) y revisión ética (§5 de `🔴_ACCION_REQUERIDA.md`).

## Día 28
- Arreglado: en móvil (390 px), el menú de `index.html` se salía 7 px desde que se añadió "Psicólogos". Con `@media (max-width:480px)`, la cabecera salta de línea en `index.html` y `psicologos.html`. Comprobado en Playwright: sin scroll horizontal en las 3 páginas.
