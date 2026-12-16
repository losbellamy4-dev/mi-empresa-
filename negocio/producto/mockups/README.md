# Mockups del anuncio ancla de Etsy — #1 Just Listed (Día 12)

- `mockups.py` → `html/` (5 mockups × ES/EN, 2700×2025 px, 4:3; lo importante cabe en el cuadrado central por si Etsy recorta). `node render.js` → `png/`.
- Las 5 imágenes: 1 portada · 2 cuadrícula de perfil · 3 detalle en el móvil · 4 tres paletas · 5 qué incluye.
- **Son composiciones de referencia.** Los huecos de foto llevan un degradado. Para Etsy, Adrián pone fotos de stock gratuitas con licencia comercial (Pexels/Unsplash; 🔴 un adulto revisa la licencia) dentro de las plantillas de Canva y rehace las capturas con esta misma composición.
- El texto "Fotos no incluidas / photos not included" del mockup 5 es obligatorio para no confundir al comprador.

## Anuncio ancla v2 — Pack completo (Día 19)
- `mockups_pack.py` → `html/pack_*.html` → `node render.js` → `png/pack_*.png` (7 imágenes × ES/EN, 2700×2025).
- Orden para Etsy: 1 portada (34 diseños + calendario, ES+EN) · 2 todo lo que incluye (10 tipos) · 3 calendario de 30 días · 4 español E inglés · 5 stories + destacadas · 6 tres paletas · 7 qué recibes.
- Igual que los de Just Listed: composición de referencia con huecos de foto en degradado. Adrián los rehace con capturas de Canva y fotos de stock con licencia comercial (🔴 un adulto revisa la licencia).

## Anuncio del pack de psicólogos (Día 26)
- `mockups_psi.py` → `html/psi_*.html` → `node render.js` → `png/psi_*.png` (7 imágenes × ES/EN, 2700×2025, paleta «calma»).
- Mismo orden que el pack de inmobiliarias: 1 portada · 2 todo lo que incluye · 3 calendario · 4 ES e EN · 5 stories + iconos · 6 paletas · 7 qué recibes.
- El script se niega a generar si algún texto lleva palabras de promesa/testimonio/urgencia, o si el recuento de SVG no cuadra con "34 diseños" (el carrusel cuenta como 1 diseño de 7 diapositivas, como en la guía).
- Texto del anuncio: `../ANUNCIO_PSICOLOGOS.md` (generado por `../anuncio_psicologos.py`).
