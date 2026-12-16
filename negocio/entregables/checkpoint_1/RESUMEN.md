# CHECKPOINT 1 — Día 28 (2026-12-11) · cifras actualizadas el Día 30 (2026-12-14)

> Primer punto de control formal. Resume los Días 1–27 (19-oct → 10-dic-2026).
> **Las probabilidades son estimaciones del modelo con supuestos conservadores. No son garantías.**

## 1. En qué punto estamos (en una línea)
Las fases 1 y 2 están hechas. La idea recomendada (**B: plantillas Canva para inmobiliarias + psicólogos**) ya tiene producto de referencia, guía, calendario, anuncios y web. **Falta que el humano elija la idea** (pendiente desde el Día 4). Mientras no elija, no se puede tocar el mundo real.

## 2. Estado por fase
| Fase | Estado | Prueba |
|---|---|---|
| 1. Investigación | ✅ Cerrada (Día 4) | `investigacion/FINALISTAS.md` (A opositores, B inmobiliarias, C estudiantes) y 20 documentos de investigación |
| 2. Modelo + simulador | ✅ Funciona; veredicto **provisional: NO** (30,2 % calibrado; 42,0 % sin calibrar) | `modelo/modelo.md`, `modelo/VEREDICTO.md`, `simulador/` (Monte Carlo con la librería estándar de Python) |
| 3. Prototipado | 🟡 Adelantada sin elección | Web, packs en maqueta, guías PDF, calendarios, mockups y anuncios de Etsy |
| 4. Entrega | ⏳ Desde ~1-may-2027 | — |

## 3. Cómo ha cambiado la estimación (catálogo de referencia de B)
| Versión (día) | Qué cambió | P(≥ 500 €) |
|---|---|---|
| v1 (Día 5) | Primer simulador; B con un solo producto | 38,6 % |
| v2 (Día 6) | Catálogo de dos sectores (correlacionado) | 58,4 % |
| v4 (Día 8) | + Etsy en inglés | 66,5 % (**optimista**) |
| v5 (Día 10) | Auditoría: un canal nuevo puede dar **cero** visitas | **42,2 %** (corrección a la baja) |
| v5.1 (Día 13) | Oferta de prueba pequeña vs. pack completo como ancla | 28,5 % → 43,0 % |
| v5.3 (Día 20) | Oferta real de un solo nivel (sin pack agencia) | 42,0 % |
| v5.4 (Día 22) | Estrés del 2.º sector (psicólogos rinde menos en inglés) | 42,0 % (39,5 % con estrés) |
| Día 28 | Punto de control: `simulador/dia21.py` reproduce el resultado | 42,0 % · mediana 362 € · P(0 ventas) 7,1 % |
| **v5.5 (Día 29)** | **Calibración de P(0 ventas)** con el 44 % de productos sin ventas de Gumroad (`simulador/dia29.py`) | **30,2 %** (referencia conservadora; rango 23,8–34,1 % según la calibración) · mediana ≈ 170 € |

**Lectura honesta:** el resultado es **bimodal**. Si Etsy en inglés arranca, se suele pasar de 500 € con margen. Si no arranca, casi nunca se llega. Por eso la media (≈ 1.000 €) es mucho mayor que la mediana (≈ 360 €). El dato que convierte el NO en SÍ es barato: **≥ 260 visitas en el mes 2** de la prueba en Etsy-EN. Con ese dato, la probabilidad estimada es del 54–65 % en todas las calibraciones (Día 29). La calibración baja la cifra *antes* de la prueba, pero casi no cambia la decisión *después* de medir.

Las tres variables que más importan (tornado): visitas de Etsy, conversión en Etsy y SEO.

## 4. Estado de la web (`web/`)
- `index.html` (CasaPost, inmobiliarias, 17 €), `psicologos.html` (ConsultaPost, 17 €), `legal.html` (borrador para que lo complete un adulto). Son nombres provisionales: no se ha comprobado si hay dominio ni marca libres.
- Capturas de hoy en `capturas/` (escritorio 1200 px y móvil 390 px).
- **Arreglado hoy:** en móvil, el menú de `index.html` se salía 7 px de la pantalla desde el Día 27, cuando se añadió el enlace "Psicólogos". Ahora la cabecera salta de línea en pantallas de hasta 480 px. Comprobado: sin scroll horizontal y sin recursos rotos en las 3 páginas.
- Los botones de compra están desactivados. 🔴 Hacen falta el enlace de Payhip, el dominio y el hosting (lo hace un adulto).

## 5. Producto construido (`producto/`)
- **Pack de inmobiliarias**: 34 diseños por idioma (ES/EN) en 3 paletas, en maqueta SVG. Guía del comprador PDF ES/EN. Calendario de 30 días PDF ES/EN.
- **Pack de psicólogos**: 34 diseños por idioma, paleta «calma»/lavanda. Guía PDF ES/EN con el recuadro ético. Calendario PDF ES/EN. Validador que rechaza promesas, testimonios y urgencia artificial.
- Mockups de anuncio (38 PNG), textos de anuncio de Etsy ES/EN y el paquete del 1.er anuncio (`entregables/paquete_etsy_anuncio1/`).
- En total: 390 SVG y 8 PDF, todo generado con scripts que se pueden volver a ejecutar.
- ⚠️ Las maquetas son **referencias de diseño**. El producto que se vende son plantillas montadas en Canva, y eso lo tiene que hacer una persona (🔴).

## 6. Problemas del periodo
1. **Continuidad:** cada sesión arranca desde la rama por defecto, que sigue en el Día 1. Más de diez sesiones se perdieron entera o parcialmente rehaciendo el Día 2. Hoy se detectó al inicio y no se perdió nada. Solución (1 minuto, gratis): cambiar la rama por defecto en GitHub. Ver `🔴_ACCION_REQUERIDA.md` §2.
2. **Elección de idea** sin respuesta desde el Día 4 (hace 5 semanas). Todo lo construido apuesta por B. Si se elige A o C, se reutiliza la web y el simulador, pero no el producto.

## 7. Próximos pasos
- **Humano:** (1) arreglar la rama por defecto; (2) crear `negocio/RESPUESTA_HUMANO.md` con `Elijo: B` (o A/C).
- **Tarea automática, mientras tanto:** preparar la guía de lanzamiento de la prueba Etsy-EN paso a paso, pensada para un adulto, y revisar la calibración de P(0 ventas). ✅ Ambas hechas el Día 29: `entregables/GUIA_PRUEBA_ETSY_EN.md` y `simulador/resultados/dia29.md`.
