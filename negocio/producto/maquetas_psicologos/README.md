# Maquetas de referencia: pack de psicólogos completo, plantillas #1–#10 (Días 23–24)

- `maquetas_psi.py` genera `svg/` (29 SVG × 3 paletas × ES/EN = **174 SVG**) e `index.html` (ábrelo en el navegador: muestra medidas, paletas y un filtro por idioma). Reutiliza los ayudantes de `../maquetas/maquetas.py` y la lista de palabras prohibidas de `../calendario_psicologos/`.
- Especificación: `../../investigacion/17_ESPEC_PACK_PSICOLOGOS.md` (§4, y §7.1: primero lo más distinto de inmobiliarias).

| # | Plantilla | Maquetas | Archivos `svg/` |
|---|---|---|---|
| 1 | Preséntate / Meet your therapist | 4: A foto lateral, B retrato circular, C **sin foto** (tarjeta de credenciales), D foto arriba | `psi1a`–`psi1d` |
| 2 | Carrusel de psicoeducación (7 diapositivas) | 1: portada, 5 ideas y cierre con aviso y línea de crisis | `psi2_1`–`psi2_7` |
| 4 | Mito vs. realidad / Myth vs. fact | 2: A partido en horizontal, B tarjetas ✕/✓ | `psi4a`, `psi4b` |
| 3 | Frase o reflexión (Día 24) | 3: A comillas + autoría conocida, B frase propia firmada, C tarjeta con marco | `psi3a`–`psi3c` |
| 5 | Preguntas frecuentes (Día 24) | 2 post (lista; honorarios destacados) + 2 story (1.ª sesión; honorarios) | `psi5a`–`psi5d` |
| 6 | Días de salud mental (Día 24) | 3: A 10 de octubre, B y C con fecha editable + "comprobar fuente" | `psi6a`–`psi6c` |
| 7 | Ejercicio de bienestar (Día 24) | 2: A pasos, B círculo de respiración; ambos con "No es un tratamiento" | `psi7a`, `psi7b` |
| 8 | Disponibilidad y cita (Día 24) | 2 story: A lista de huecos, B hueco para sticker de enlace; sin urgencia | `psi8a`, `psi8b` |
| 9 | Modalidades (Día 24) | 1: cuadrícula de 4 servicios con iconos | `psi9` |
| 10 | Portadas de destacadas (Día 24) | hoja con 12 iconos propios del sector | `psi10` |

Paletas del sector: **calma** (salvia + arena), **lavanda** y **terracota**. Tipografías: Playfair Display (titulares) y Montserrat (texto), las mismas que inmobiliarias.

## Lo que el script comprueba antes de generar
1. Ningún texto de ejemplo (ES/EN) contiene palabras de promesa, testimonio o urgencia ("cura", "garantiza", "resultados", "últimas plazas"…). Probado: si se mete "Te garantizo resultados", el script se niega a generar.
2. Todos los diseños (salvo las diapositivas interiores del carrusel y la hoja de destacadas) llevan el hueco **"Nº col. [XXXX]"** (art. 51 del Código Deontológico). #1 lleva además un hueco opcional **"Nº reg. sanitario [ ] (si aplica)"**, porque la normativa autonómica de publicidad sanitaria suele exigir el número de registro del centro (varía según la comunidad).
3. La última diapositiva de #2 dice "No sustituye a una consulta profesional" y lleva el pie de línea de crisis.
4. (Día 24) #5 lleva siempre "Honorarios" (art. 54); #7 lleva "No es un tratamiento"; y ningún texto usa urgencia artificial ("date prisa", "solo hoy", "plazas limitadas"…; probado: se rechaza).
5. Contraste (WCAG): tinta sobre fondo ≥ 4,5:1 y blanco sobre el acento ≥ 3:1 (calma 4,58 · lavanda 5,64 · terracota 5,5).

## Línea de crisis (pie opcional del carrusel)
- ES: "¿Pensamientos de suicidio? Llama al 024 (gratuito, 24 h). Si hay una emergencia, llama al 112." Basado en la página oficial del Ministerio de Sanidad, ["024. Línea de atención a la conducta suicida"](https://www.sanidad.gob.es/linea024/home.htm): gratuita, confidencial, 24 h; para emergencias vitales, 112.
- EN: genérico ("contact your local crisis line or emergency number"), porque el comprador puede estar en cualquier país.

## Notas
- El texto del carrusel (higiene del sueño) es un **ejemplo editable** de consejos generales, no contenido clínico. El comprador pone su propio tema.
- El mito de ejemplo ("Ir al psicólogo es solo para problemas muy graves") no hace afirmaciones clínicas.
- 🔴 Antes de vender: un adulto, o mejor un psicólogo colegiado, revisa estos textos (≈ 10 min más sobre la revisión ya prevista).
- Para Adrián en Canva: mismo método que inmobiliarias (ver `../maquetas/README.md`).
