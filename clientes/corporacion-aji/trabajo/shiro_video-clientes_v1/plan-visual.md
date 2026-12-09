# Plan visual: video para captar clientes «Un piso para tu casa, otro para tu negocio» (v1)

**Cliente:** corporacion-aji · **Fecha:** 2026-12-09 · **Autor:** Shiro (Diseño y Visual)
**Base:** pautas de Izumi (09/12), fotos 00–07 de `insumos/video-clientes_referencias/` y el guion v2 de Neko (`trabajo/neko_guion-video-clientes_v2.md`), que manda en textos y tiempos.
**Estado:** preparación. No se generó nada con IA ni con servicios pagados, y no se renderizó el video final.

## 0. Resumen ejecutivo
1. **Fotos reales listas:** 11 encuadres 9:16 de 1080 × 1920 en `trabajo/shiro_video-clientes_v1/fotos/` (excluida de git). Todas las caras de personas reales están pixeladas y desenfocadas, y los dos carteles con precio están desenfocados.
2. **Tomas IA reducidas a 4** (unos 31 s de generación) para cubrir las versiones de 30 s y 15 s del guion de Neko. Para eso se reutilizan las tomas entre escenas y se graba a las personajes sobre croma, que luego se compone sobre las fotos reales. Hay una 5.ª toma opcional (la mamá y su hija) que solo se hace si Izumi aprueba el gasto.
3. **Todo lo demás se hace en local y gratis:** Ken Burns, paneo, parallax, pantalla partida, títulos, chips, indicador de piso y subtítulos, con ffmpeg y la línea de tiempo HTML que ya tengo preparada.
4. **Antes de gastar créditos `[VALIDAR]`:** el costo por toma en la plataforma (la cuenta tiene 4 créditos), si el modelo genera voz con sincronía labial, la autorización para subir las fotos del local a un servicio externo y el archivo original del logo AJI.

---

## 1. Dirección de arte

**Idea visual:** el edificio es el guion. El 1.er piso es luminoso y familiar (vitrinas, árbol), el 2.º piso es abundancia ordenada (estantes llenos, cajas) y la escalera amarilla los une. La gráfica no compite con el local, solo lo señaliza, como si fuera la señalética de un ascensor.

### 1.1 Paleta (máximo 3 colores principales + neutros)
| Rol | Color | HEX | Uso | Contraste verificado (WCAG) |
|---|---|---|---|---|
| Primario | Rojo AJI | `#D62828` | Indicador de piso, botón activo, borde de chips, píldora del CTA | Blanco sobre rojo: **5,01:1** ✅ AA |
| Secundario | Amarillo escalera | `#FFC20E` `[VALIDAR tono con la foto 03]` (alterna `#FFD23F`) | Franjas de transición, flecha ▲, subrayados | Negro `#231F1C` sobre `#FFD23F`: **11,32:1** ✅ |
| Acento | Verde del logo | `#3FA535` (texto blanco solo sobre `#2E7D27`) | Detalle del indicador «piso 1», destellos | Blanco sobre `#3FA535`: **3,16:1** ❌ como texto · blanco sobre `#2E7D27`: **5,15:1** ✅ · negro sobre `#3FA535`: **5,17:1** ✅ |
| Neutro oscuro | Negro tinta | `#231F1C` | Display del ascensor, píldora de subtítulos (70 %) | Blanco sobre negro: **16,35:1** ✅ |
| Neutro claro | Blanco | `#FFFFFF` | Texto principal y chips | — |

Regla de uso: el verde es solo un acento gráfico. Nunca lleva texto blanco directo encima (ver la tabla). Para la Navidad no se agregan colores: el rojo ya cumple ese papel y solo se suman destellos blancos.

### 1.2 Tipografías (todas OFL, guardadas en `trabajo/shiro_video_v1/fonts/`)
| Uso | Fuente | Tamaño a 1080 px de ancho | Notas |
|---|---|---|---|
| Títulos (H1) | **Big Shoulders Display 900** (sin esténcil: la esténcil queda para la campaña de reclutamiento) | **96–130 px**, en mayúsculas, interlínea 0,92 | Máximo 2 líneas y 6 palabras (regla de Neko) |
| Chips de categoría | IBM Plex Sans 700, en versalitas | 54–60 px | Fondo blanco, texto `#231F1C` y borde rojo de 6 px |
| Subtítulos | IBM Plex Sans 700 | **56 px** (mín. 54) | Blanco sobre una píldora `#231F1C` al 70 %, máximo 2 líneas de 32 caracteres, entre y = 1380 y y = 1600 |
| Display de piso y números | IBM Plex Mono 700 | Dígito de 150 px dentro de la banda superior | Rojo `#D62828` sobre `#231F1C` (3,27:1; es gráfica grande, no texto de lectura) |
| Tarjeta final | Big Shoulders Display 900 + IBM Plex Sans 700 | 110 px marca · 60 px datos | El dato de contacto siempre va sobre un fondo liso |

### 1.3 Grilla y zonas seguras (1080 × 1920)
- **Banda superior de 0 a 240 px:** solo el indicador de piso (gráfica, sin texto clave), como pide Neko.
- **Texto clave** entre y = 290 y y = 1630, y entre x = 60 y x = 900. La columna x > 900 la tapan los botones de TikTok y Reels.
- **Títulos** en y = 300–620 · **personaje IA** en la zona central (cabeza entre y = 520 y y = 760 en plano medio) · **subtítulos** en y = 1380–1600 · de y = 1630 a 1920 sin texto (ahí van la descripción y la UI de la app).

### 1.4 Estilo de textos en pantalla y movimiento
- **Títulos:** entran con un rebote corto (escala de 1,15 a 1, *easeOutBack*, 0,35 s) y salen con un fundido y un desplazamiento de 40 px hacia arriba (0,2 s). Llevan una sombra de 12 px al 35 % para separarlos de la foto.
- **Chips:** aparecen escalonados cada 0,8 s, sincronizados con el «pop» de Neko (rebote tipo *spring*, de 0,6 a 1).
- **Indicador de piso:** al cambiar de piso, el dígito rueda en vertical (0,3 s, *easeOutCubic*) y la flecha ▲ parpadea dos veces.
- **Transición principal:** un barrido de franjas amarillas y `#231F1C` inclinadas 18° que cruza la pantalla de abajo hacia arriba en 0,4 s (se sube al 2.º piso) o de arriba hacia abajo (se baja al 1.er piso).
- **Transiciones secundarias:** un *push* rápido (zoom de 1,0 a 1,08 con un desenfoque de movimiento de 4 cuadros) entre fotos del mismo piso. No se usan transiciones genéricas de la app (cubo, remolino).
- **Fotos reales:** siempre en movimiento lento. Ninguna foto queda fija más de 1 s.

---

## 2. Fotos reales procesadas → `trabajo/shiro_video-clientes_v1/fotos/`

Se procesaron con `procesar_fotos.py`, en este orden: (1) desenfoque de carteles con precio, (2) pixelado + desenfoque de **todas** las caras sobre la foto original, de forma irreversible, (3) corrección de color común, (4) recorte 9:16 y ampliación Lanczos con un enfoque leve.
**Corrección de color (igual para todas):** balance de grises parcial al 35 % (quita los tintes azules o verdes de los fluorescentes sin cambiar los colores reales), calidez +1,5 %, contraste +6 % y saturación +8 %.
**Revisión:** la hoja de contactos está en `fotos/hoja-contactos_fotos_v1.png`. Cada resultado se revisó a ojo y, en las dudosas (02, 05, 04b), también con ampliaciones con grilla (`zoomgrid.py`). Esas ampliaciones se borraron después de revisarlas, porque las de las fotos originales mostraban caras sin anonimizar.

| Archivo (1080 × 1920) | Fuente | Recorte | Caras anonimizadas | Calidad o nota | Movimiento propuesto (gratis, ffmpeg) |
|---|---|---|---|---|---|
| `01a_calle-carga` | 01 panorámica | x 400–766 | Toda la franja de transeúntes del recorte | Ampliación de 2,95x: se ve suave, apta para tomas cortas (≤ 1,5 s) | Push-in lento + leve deriva lateral |
| `01b_calle-multitud` | 01 | x 610–976 (termina antes de la bolsa de otra tienda) | Todos los transeúntes | Igual que 01a | Paneo de izquierda a derecha |
| `01c_calle-panoramica-enmarcada` | 01 (x 0–990) | Banda nítida de 1080 × 709 sobre un fondo desenfocado y oscurecido | Todos | **La opción más nítida.** Deja espacio arriba y abajo para el título | Zoom suave de la banda (1,0 a 1,05) |
| `01p_calle-paneo-fuente_2924x1920` | 01 (x 0–990) | Tira para paneo | Todos | Sin la bolsa de terceros (se corta en x = 990) | **Paneo horizontal** (ver la receta) |
| `02_primer-piso-pasillo` | 02 | x 150–1050 | No hay personas (verificado a 2x) | Cartel de precio del árbol desenfocado | Push-in hacia el letrero «VENTAS AL X MAYOR» |
| `03_escalera-201` | 03 | x 150–1050 | 3 trabajadores | Muy buena | **Tilt** de los escalones a la puerta 201 (crop vertical animado) |
| `04_zona-mayorista-201` | 04 | x 560–1235 | 11 personas | Ampliación de 1,6x. Las personas se ven de cuerpo entero (sin rostro reconocible) | Parallax suave |
| `04b_estantes-201` | 04 | x 405–745, y 150–755 | 2 personas en el recorte | **Preferida por Neko** (los protagonistas son los estantes). Ampliación de 3,2x: suave, úsala ≤ 2 s | Push-in |
| `05_letrero-aji` | 05 | x 220–1120 (el letrero entra completo) | 1 persona de fondo | Cartel de precio del árbol desenfocado. Es el fondo principal de la presentadora | Fondo fijo con un *drift* mínimo bajo la presentadora |
| `06_ingreso-mayor-2do-piso` | 06 | x 100–1000 | 4 zonas (clienta en la escalera, trabajadoras, fondo) | El ventilador de otra marca queda fuera del recorte | Fondo de la clienta IA, con *drift* lateral |
| `07_almacen` | 07 | x 450–1125 | No hay personas (verificado) | Ampliación de 1,6x. Buena profundidad | Push-in lento por el pasillo |

**Recetas ffmpeg (probadas en baja resolución):**
```bash
# Paneo horizontal 4 s con aceleración suave (01p)
ffmpeg -loop 1 -framerate 30 -i 01p_calle-paneo-fuente_2924x1920.jpg -t 4 \
  -vf "crop=1080:1920:'(iw-1080)*(0.5-0.5*cos(PI*t/4))':0,format=yuv420p" -c:v libx264 -crf 18 paneo.mp4
# Ken Burns: push-in del 8 % en 4 s (120 cuadros), centrado en el letrero (30 % de la altura)
ffmpeg -loop 1 -i 05_letrero-aji_1080x1920.jpg -vf "scale=2160:3840,zoompan=z='1+0.08*on/120':\
x='iw/2-(iw/zoom/2)':y='ih*0.30-(ih/zoom*0.30)':d=120:s=1080x1920:fps=30,format=yuv420p" -frames:v 120 kb.mp4
```
Nota: la escala previa a 2160 × 3840 evita el temblor de *zoompan*. En el montaje final, el movimiento se hará en la línea de tiempo HTML determinista (render(t) cuadro a cuadro), con estas mismas curvas.

---

## 3. Biblia de personaje: presentadora IA (P1, prototipo 00 de Izumi)

> Uso: pegar el **bloque de identidad en inglés** completo en cada prompt y subir **siempre** `00_prototipo-presentadora-ia.png` como image_reference de personaje. Misma semilla en todas las tomas cuando el modelo lo permita. Ojo: el prototipo pesa solo 189 × 322 px. Si Izumi tiene el original en mayor resolución, usarlo `[VALIDAR]`; con una referencia tan pequeña, la identidad se mantiene peor.

**Descripción (español):**
- **Edad aparente y tipo:** mujer joven de 25–28 años, peruana mestiza, piel trigueña clara con subtono cálido y cutis uniforme.
- **Rostro:** ovalado y suave, pómulos redondeados y mandíbula suave. Ojos almendrados de color marrón oscuro, cejas castañas oscuras, definidas y con arco suave. Nariz recta, de punta redondeada. Labios medianos de tono rosado natural. **Sonrisa amable con los labios cerrados o apenas abiertos** (en el prototipo no muestra los dientes; en las tomas habladas, sonrisa natural). Maquillaje natural.
- **Cabello:** castaño oscuro, con reflejos castaño medio en las ondas. Largo hasta la mitad del pecho, raya al medio, suelto, liso en la raíz y con ondas amplias de la mitad hacia las puntas. Cae por delante de los dos hombros. Sin flequillo y sin accesorios.
- **Vestuario (fijo):** polo piqué **rojo AJI #D62828** de manga corta, cuello camisero rojo, **ribete blanco fino en el borde de las mangas**, tapeta con **3 botones blancos** (el de arriba desabrochado). El **logo AJI de los 3 ajíes** (verde, rojo y naranja) va bordado y pequeño en el pecho, del lado izquierdo de ella (a la derecha de quien mira). **Pantalón beige** (drill o caqui) de tiro medio, con el polo por fuera. Zapatos cerrados oscuros y sencillos `[VALIDAR]`: no se ven en el prototipo. Sin joyas visibles, salvo unos aretes mínimos.
- **Actitud:** vendedora cercana y segura. Postura erguida, hombros relajados, mirada a cámara y gestos abiertos con las palmas visibles. Nunca coqueta ni exagerada.
- **Encuadre de referencia:** plano medio (de la cadera a la cabeza), cámara a la altura de los ojos, 35–50 mm.
- **Control de continuidad en cada toma:** (1) el polo es rojo (no naranja ni guinda) y tiene el ribete blanco, (2) la raya al medio y las ondas, (3) el logo está en el lado correcto. Si el logo se deforma, se cubre en postproducción con el logo real `[VALIDAR archivo original del logo]`, (4) las manos con 5 dedos y sin objetos inventados.

**Identity block (English, paste into every prompt):**
```text
Same woman as the reference image: Peruvian mestiza woman, 25-28 years old, light-tan warm skin, soft oval face,
rounded cheekbones, dark-brown almond eyes, softly arched dark-brown brows, straight nose with rounded tip, natural
pink lips, warm friendly smile, natural makeup. Long dark-brown hair with medium-brown highlights, center part,
straight at the roots and loose wide waves from mid-length to the ends, falling over both shoulders, chest length,
no bangs, no accessories. Wearing a short-sleeve red piqué polo shirt (exact color #D62828) with a red collar, thin
white trim on the sleeve hems, a 3-button white placket with the top button open, and a small embroidered three-chili
AJI logo (green, red and orange chili peppers) on her left chest; beige chino trousers, polo untucked. Confident,
warm salesperson attitude, open hand gestures with visible palms.
```

**P2, clienta «bodeguera» (de la ficha de Neko; sin referencia visual previa):** mujer peruana de 45–50 años, piel trigueña, cabello negro con algunas canas recogido en un moño bajo, aretes pequeños dorados, blusa o polo turquesa liso sin marcas, casaca ligera beige, carrito de compras plegable rojo y negro y un cuaderno de pedidos pequeño. Su representación es digna: es una emprendedora exitosa, nunca una caricatura. La **primera** toma aprobada de P2 se convierte en su image_reference para las demás.
```text
Peruvian woman, 45-50 years old, tan skin, black hair with a few grey strands in a low bun, small gold stud earrings,
plain turquoise blouse with no logos, light beige jacket, pulling a red-and-black folding shopping trolley, holding a
small order notebook. Practical, cheerful, curious small-business owner; dignified, realistic, not a caricature.
```

---

## 4. Plan de tomas: foto real con movimiento vs. video IA

**Criterio:** la IA solo se usa donde hace falta una persona que hable o actúe. Todo el escenario es **foto real**. Sigo el método de Neko: las personajes se generan **sobre croma verde** y se componen encima de la foto real con parallax 2.5D. Así el modelo no inventa ni deforma productos de los estantes, lo que sería publicidad engañosa. La foto real se sube **solo como referencia de luz, color y perspectiva**, no como primer fotograma.

### 4.1 Tomas IA (4; cubren las versiones de 30 s y 15 s)
| Toma | Dur. | Personaje | Qué contiene | Escenas que cubre (30 s) | Escenas que cubre (15 s) |
|---|---|---|---|---|---|
| **IA-1 Gancho** | 5 s | P1 | Plano medio a cámara: levanta la mano derecha («unidad») y luego la izquierda («mayor»), con cara de pregunta cómplice; termina sonriendo | 1 (0–2 s) | A (0–2 s) |
| **IA-2 Pasillo** | 6 s | P1 | Plano americano caminando despacio hacia la cámara; señala a su derecha, hacia las vitrinas, y sonríe. **Sin sincronía labial** (voz en off) para que sirva con las dos líneas distintas del guion | 3 (5–9 s) | B (2–5 s) |
| **IA-3 Bodeguera** | 10 s | P2 | Entra por la izquierda jalando el carrito, se detiene, habla hacia fuera de cuadro («Señorita, ¿y para mi bodega?»), mira alrededor sorprendida («¡Uy, cuánta variedad!») y anota en su cuaderno. Se corta en dos | 4 (9–11,5 s) sobre la foto 06 · 7 (19–21 s) sobre la 07 | C (6,5–9 s) · D (9–11 s) |
| **IA-4 Cierre** | 10 s | P1 | Plano medio: señala abajo («Primer piso para tu casa»), señala arriba («Segundo piso para tu negocio») y hace un gesto de bienvenida con la mano («Ven a AJI o escríbenos…»). Un fragmento del gesto «señala arriba» se reutiliza como inserto circular | 5 (inserto, 11,5–14,5 s) · 8 (21–26 s) · 9 (26–30 s) | E (11–15 s) |
| *IA-5 opcional* | 5 s | Extras (mamá e hija) | Eligen un adorno navideño, de espaldas o de perfil | Fondo de la escena 3 | Fondo de B |

**Total: 4 tomas, unos 31 s de generación** (36 s con la opcional). Las escenas 2 y 6 de la versión de 30 s, y la primera mitad de la C en la de 15 s, son **solo foto real**.

### 4.2 Mapa por escena (30 s del guion de Neko)
| Esc. | Tiempo | Fondo (foto real, movimiento) | IA encima | Gráfica |
|---|---|---|---|---|
| 1 | 0–2 | `05_letrero-aji` fijo con *drift* | IA-1 | Botones 1 y 2, título |
| 2 | 2–5 | `01p` paneo (2–3,5) → `05` push rápido (3,5–5) | — | Título |
| 3 | 5–9 | `02_primer-piso-pasillo` push-in | IA-2 | Barrido de franjas, indicador «1», título |
| 4 | 9–11,5 | `06_ingreso` *drift* | IA-3 (parte 1) | Subtítulo |
| 5 | 11,5–14,5 | `03_escalera-201` tilt | IA-4 (inserto circular) | Indicador 1 → 2, título |
| 6 | 14,5–19 | `04b_estantes-201` (14,5–16,5) → `07_almacen` (16,5–19) | — | Chips |
| 7 | 19–21 | `07_almacen` *drift* | IA-3 (parte 2) | Subtítulo |
| 8 | 21–26 | Pantalla partida: `07` arriba / `02` abajo | IA-4 | Franja divisoria, «1 · TU CASA» y «2 · TU NEGOCIO» |
| 9 | 26–30 | `05` desenfocada | IA-4 | Tarjeta final (logo, concepto, datos `[VALIDAR]`) |

### 4.3 Prompts en inglés (9:16, listos para pegar)
Estructura: *Subject · Action · Environment · Style · Lighting · Camera · Palette · Aspect · Negatives*. En las 4 tomas: **image_references** = `00_prototipo-presentadora-ia.png` (personaje) + la foto real procesada indicada (solo luz y color).

**IA-1 (5 s)**
```text
[IDENTITY BLOCK P1]. Action: she looks into the camera with a playful, knowing expression, raises her right hand
palm-up at shoulder height as if presenting option one, then raises her left hand the same way as if presenting
option two, then smiles warmly; subtle natural head movement, she says "¿Por unidad o por mayor?" in Latin American
Spanish. Environment: plain flat chroma-key green background (#00B140), evenly lit, no props, no floor visible.
Style: photorealistic commercial video, natural skin texture. Lighting: soft, bright, cool-white overhead
store-fluorescent key light from above-front with a gentle fill, matching the lighting of the reference store photo
05; soft rim light to separate her hair from the green. Camera: medium shot from hips to head, eye level, 50 mm,
locked-off tripod, sharp focus on face. Palette: red polo #D62828, beige trousers, neutral skin tones. Aspect ratio
9:16 vertical, 1080x1920. Negatives: no text, no extra logos, no deformed logo, no extra fingers, no jewelry changes,
no hair color change, no green spill on hair or skin, no background objects, no other people.
```
**IA-2 (6 s)**
```text
[IDENTITY BLOCK P1]. Action: she walks slowly toward the camera, then turns slightly and points with her open right
hand toward the side of the frame as if showing display cases, smiling; mouth relaxed, not speaking. Environment:
plain flat chroma-key green background (#00B140), green floor visible for a full-body shadow pass, no props.
Style: photorealistic commercial video. Lighting: bright cool-white ceiling panel light, like the reference store
photo 02, soft shadows. Camera: medium-wide shot from knees up, slow dolly back matching her walk, 35 mm, eye level.
Palette: red #D62828 polo, beige trousers. Aspect ratio 9:16 vertical. Negatives: no text, no shelves or products
generated, no extra people, no deformed hands, no logo distortion, no green spill.
```
**IA-3 (10 s)**
```text
[IDENTITY BLOCK P2]. Action: she enters from frame left pulling her folding shopping trolley, stops at center, turns
her head to an off-screen salesperson on the right and asks "Señorita, ¿y para mi bodega?" in Latin American Spanish;
then she looks up and around in pleasant surprise, says "¡Uy, cuánta variedad!", and writes quickly in her small
notebook. Environment: plain flat chroma-key green background (#00B140) and green floor, no props other than the
trolley and notebook. Style: photorealistic commercial video, natural and dignified. Lighting: bright cool-white
store fluorescents from above, matching reference photos 06 and 07. Camera: medium-wide shot, eye level, 35 mm,
locked-off. Palette: turquoise blouse, beige jacket, red-and-black trolley. Aspect ratio 9:16 vertical.
Negatives: no text, no logos, no products on the trolley, no caricature, no exaggerated expressions, no extra people,
no deformed hands, no green spill.
```
**IA-4 (10 s)**
```text
[IDENTITY BLOCK P1]. Action: facing the camera, she points down with her right index finger while saying "Primer piso
para tu casa", then points up with her left hand while saying "Segundo piso para tu negocio", then opens both arms
in a warm welcoming gesture and says "Ven a AJI o escríbenos al WhatsApp de ventas", ending with a smile and a small
nod; Latin American Spanish. Environment: plain flat chroma-key green background (#00B140), no props.
Style: photorealistic commercial video. Lighting: same as IA-1 (cool-white overhead store light, soft fill, rim
light). Camera: medium shot hips to head, eye level, 50 mm, locked-off, leave headroom. Palette: red polo #D62828,
beige trousers. Aspect ratio 9:16 vertical. Negatives: no text, no phone or products in hands, no logo distortion,
no extra fingers, no green spill, no other people.
```
**IA-5 opcional (5 s)**
```text
A Peruvian mother (about 35) and her daughter (about 8), casual clothes with no logos, seen from behind and in
three-quarter profile, choosing a small red Christmas ornament together, gentle movement. Plain chroma-key green
background (#00B140). Photorealistic, bright cool store light like reference photo 02. Medium-wide shot, 35 mm.
9:16 vertical. Negatives: no faces facing camera, no text, no logos, no extra people.
```

**Variante sin croma (solo si el modelo no respeta el fondo verde):** se reemplaza «Environment» por *"standing in the store shown in reference photo 05; keep the background exactly as in the reference, do not add, remove or change any products, signs or prices"*. Riesgo: el modelo puede inventar productos. Habría que revisar cada cuadro, y con esta variante se pierde la reutilización de las tomas entre fondos.

### 4.4 Composición local (gratis)
- **Recorte del croma:** `ffmpeg -i ia.mp4 -vf "chromakey=0x00B140:0.12:0.06,despill=green" -c:v qtrle ia_alpha.mov`. Si quedan bordes, se usa un recorte de fondo dentro de la plataforma, que tiene costo `[VALIDAR]`.
- Las personajes se integran sobre la foto con una sombra de contacto suave, el mismo grano y la misma corrección de color del punto 2. Escala: en plano medio, la cabeza mide unos 230 px de alto.
- La línea de tiempo HTML de render(t), con títulos, chips, indicador, franjas y subtítulos del .srt de Neko, se renderiza cuadro a cuadro a 30 fps y se codifica en H.264 yuv420p con CRF 20 y +faststart, más audio AAC de 48 kHz.

---

## 5. Audio (obligatorio según Izumi)
- **Voz:** si el modelo IA genera voz con sincronía labial `[VALIDAR capacidad del modelo elegido]`, se usa la voz de las tomas IA-1, IA-3 e IA-4. Si no, la voz va grabada o con TTS de licencia comercial `[VALIDAR proveedor y costo]`, y se ajusta a la boca con las tomas en las que se habla poco. IA-2 y las fotos reales siempre van con voz en off.
- **SFX** de Neko («ding» de ascensor, pops, whoosh, campanitas): se pueden sintetizar en local con ffmpeg, sin costo y sin derechos de terceros.
- **Música:** biblioteca comercial de TikTok o Instagram dentro de la app (las cuentas de empresa tienen un catálogo restringido) o una pista libre de derechos con licencia documentada. Si la música se agrega en la app, el MP4 se exporta con voz y SFX, y con un espacio de mezcla de unos -6 dB.

## 6. Privacidad, transparencia y pendientes
- **Ley N.° 29733:** todas las caras reales están anonimizadas. Las fotos procesadas quedan solo en `trabajo/shiro_video-clientes_v1/fotos/` (excluida de git) y no se copian a `docs/` ni fuera del cliente. Subir estas fotos a un servicio de IA externo es una transferencia a terceros: **se requiere la autorización del cliente** `[VALIDAR]`, y solo se suben las versiones anonimizadas.
- **Etiqueta de IA:** activar la etiqueta de «contenido generado con IA» que ofrecen TikTok e Instagram, porque la presentadora y la clienta son personas sintéticas. Se recomienda además un rótulo discreto, «Personajes generados con IA», en la tarjeta final.
- **Logo:** el polo y la tarjeta final necesitan el archivo original del logo de los 3 ajíes `[VALIDAR]`. Mientras tanto, la tarjeta final puede usar el letrero real de la foto 05 recortado, con baja resolución, solo para la maqueta.
- **Créditos:** la cuenta tiene 4 créditos, y no sé si alcanzan para 4 tomas de 5 a 10 s. Hay que consultar el costo por toma en la plataforma antes de pedir la aprobación de Izumi `[VALIDAR]`. Sugiero generar primero **solo IA-1** como prueba de identidad y croma.
- **Datos de la tarjeta final** (dirección, WhatsApp de ventas, condiciones mínimas para comprar por mayor): `[VALIDAR]`. No entran en el video hasta que se confirmen. El WhatsApp 966 378 988 es de reclutamiento y no se usa aquí.
- **Después del 25/12:** las fotos 02 y 05 tienen árbol de Navidad. Para la versión de enero hacen falta fotos sin decoración `[VALIDAR]`.

## 7. Archivos
- Scripts: `trabajo/shiro_video-clientes_v1/procesar_fotos.py` · `hoja_contactos.py` · `zoomgrid.py`
- Fotos y hoja de contactos (fuera de git): `trabajo/shiro_video-clientes_v1/fotos/`
- Fuentes OFL: `trabajo/shiro_video_v1/fonts/`
