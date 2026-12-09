# Plan de audio · Video para captar clientes «Un piso para tu casa, otro para tu negocio» · v1

**Cliente:** corporacion-aji (AJI IMPORTACIONES CHINA) · **Fecha:** 2026-12-09 · **Autor:** Oto (Audio y Sonido)
**Base:** `neko_guion-video-clientes_v2.md` (§4, §5, §8 y §9). Todavía no existe `shiro_video-clientes_v1/plan-visual.md`; cuando Shiro lo entregue, reviso este plan contra él.
**Fuente única de tiempos:** `mapa_tiempos.json`, que usan la maqueta y la mezcla.

## 0. Resumen ejecutivo
1. **Motor de voz recomendado:** primero la voz (ElevenLabs vía Higgsfield, con 2 voces de catálogo) y después el **lipsync solo de los planos en cámara** (Sync Lipsync). Así la voz de P1 y la de P2 son las mismas en las 15 tomas, el acento se elige y se controla, y una corrección de voz no obliga a regenerar el video. La voz nativa de Seedance queda descartada para este proyecto (detalle en §1.2).
2. **SFX:** 14 SFX propios sintetizados con numpy, sin muestras de terceros y, por tanto, sin licencias de por medio. Son WAV de 48 kHz, 24 bits y estéreo, con un pico de −3,00 dBFS medido en todos. El de pasos y el de rueditas resultan aceptables solo como guía. El ambiente de calle no se sintetizó: propongo grabarlo en el local (§4).
3. **Maquetas** de 30 s y 15 s: SFX, click a 100 BPM y tonos guía de diálogo. Medidas con ebur128: **−14,1 LUFS / −1,0 dBTP** la de 30 s y **−14,3 LUFS / −1,0 dBTP** la de 15 s.
4. **Costo de lo pagado:** música 4,4 créditos (una sola pista de 30 s; la de 15 s se edita de ella), más voz y lipsync `[COTIZAR]`. La música sola ya supera los **4 créditos disponibles**: **no se generó nada pagado**, y todo queda pendiente de la aprobación de Izumi.
5. **Locución con el CTA alternativo sin WhatsApp** («Ven a Ají. ¡Te esperamos en los dos pisos!») hasta que se confirme el `[VALIDAR número de ventas]`. «AJI» se pronuncia **«a-JÍ»** `[VALIDAR con el cliente]`.

---

## 1. Casting de voz y locución

### 1.1 Perfiles
| | **P1 · Presentadora** | **P2 · Clienta bodeguera** |
|---|---|---|
| Edad aparente | 24–28 años | 45–50 años |
| Acento | Peruano urbano (limeño), claro y neutro, sin jerga forzada. Seseo, «j» suave /x/ (ni aspirada caribeña ni fuerte peninsular), entonación limeña con finales descendentes suaves | Peruano urbano, registro de comerciante, un poco más grave y con más «calle» que P1 |
| Timbre | Medio-agudo, brillante, «voz que sonríe» | Medio, cálido y con algo de cuerpo; nada de voz de anciana ni caricatura |
| Energía | 7/10 (pico de 8 en «¡Sube al segundo piso!») | 6/10 |
| Ritmo | 2,3–2,5 palabras/s (≈ 5,5–6 sílabas/s), con micropausas en los «:» | 2,0 palabras/s |
| Voz IA de catálogo | Voz femenina joven «Latin American Spanish», filtrada por *Peruvian* si la biblioteca lo permite `[VERIFICAR disponibilidad]` | Voz femenina madura «Latin American Spanish» `[VERIFICAR disponibilidad]` |
- **No se clona ninguna voz real.** Solo voces de catálogo con licencia comercial.
- **Licencia:** verificar que el plan de Higgsfield con el que se genere permita uso comercial de la voz y de la música. Los planes gratuitos suelen restringirlo `[VALIDAR términos vigentes]`.
- **Texto para el motor TTS:** se escribe **«Ají»** con tilde para forzar el acento agudo (en el subtítulo y en pantalla se mantiene «AJI»).
- **Casting en la práctica:** se escuchan de 3 a 5 voces candidatas por personaje con la línea del gancho y la de «Señorita…», y elige Izumi. Escuchar las muestras de catálogo es gratis; generar las pruebas no lo es (§8).

### 1.2 Motor de voz: comparación
| Opción | Acento peruano | Sincronía labial | Costo y riesgo | Veredicto |
|---|---|---|---|---|
| **A. ElevenLabs v4 vía Higgsfield (diálogo con varias voces)** | El mejor control: se elige la voz de catálogo, se repite la toma y se ajusta línea por línea. Las voces «latinoamericanas» tienden a sonar mexicanas o neutras, así que hay que escoger bien la voz y revisar «Ají», «bodega» y «señorita» | No la resuelve: necesita lipsync aparte en los planos en cámara | Barato por carácter (461 caracteres únicos en total) `[COTIZAR]`. Las correcciones cuestan poco porque solo se rehace el audio | **Recomendada para la voz** |
| B. Voz nativa del modelo de video (Seedance: audio y labios en una pasada) | Poco control. El acento y el timbre salen de lo que «entienda» el prompt, y es probable un español neutro o de otro país. Tampoco es seguro que pronuncie bien «Ají» | Es la mejor de las tres, porque es nativa | **Cada toma genera una voz distinta**: P1 sale en 6 planos y sonaría a 6 personas. Corregir una palabra obliga a regenerar el video (15 créditos en 2.0 Mini 15 s; 105–210 en 2.5). Además, el guion compone a las personas IA sobre fotos reales y la voz quedaría atada a cada clip | **Descartada**: la inconsistencia de voz es un riesgo y los arreglos salen caros |
| C. Voz primero + **Sync Lipsync** | Igual que A (la voz es la de A) | Buena en planos medios y frontales. En planos con la cabeza girada (P2 de perfil, escena 4) hay que revisar fotograma a fotograma | Lipsync de 22,5 s únicos (§8) `[COTIZAR]` | **Recomendada: A + C** |

**Flujo recomendado:** (1) se genera la voz de las 11 líneas únicas (2 tomas por línea) → (2) se edita el diálogo sobre el mapa de tiempos y se fija → (3) Shiro genera los planos de los personajes **sin audio** → (4) lipsync solo de los planos en cámara (las escenas 2, 5 y 6 y la C son voz en off y no lo necesitan) → (5) mezcla final con `mezcla_final.sh`.

### 1.3 Dirección de locución, versión de 30 s
Notación: **negrita** = énfasis · `/` = micropausa (≈ 0,15 s) · `//` = pausa (≈ 0,3–0,4 s) · ↗ = entonación ascendente · ↘ = descendente.

| Esc. | Ventana (s) | Pj | Línea (texto TTS) | Intención | Énfasis y pausas | En cámara |
|---|---|---|---|---|---|---|
| 1 | 0,15–1,75 | P1 | ¿Por unidad o por mayor? | Pregunta cómplice, como quien ya sabe la respuesta. Sonrisa audible | «¿Por **unidad** / o por **mayor**?» ↗. La micropausa deja caer el «ding» de 1,00 entre las dos opciones | Sí |
| 2 | 2,20–4,70 | P1 | En Ají Importaciones China tienes las dos. | Revelación orgullosa, «aquí está la respuesta» | «En **Ají** Importaciones China / tienes **las dos**» ↘. «Ají» claro y agudo, sin correr | No (off) |
| 3 | 5,25–8,75 | P1 | Primer piso: para tu casa y para regalar esta Navidad. | Cálida, familiar, invita a pasear | «**Primer piso**: // para tu **casa** / y para **regalar** esta Navidad» ↘. Las campanitas de 5,10 suenan por debajo de «Primer piso» | Sí |
| 4 | 9,30–11,25 | P2 | Señorita, ¿y para mi bodega? | Curiosidad genuina y práctica; le habla a P1, no a la cámara | «Señorita, / ¿y para **mi bodega**?» ↗. Que no suene a queja | Sí |
| 5 | 11,75–14,25 | P1 | ¡Sube al segundo piso! Ventas por mayor. | **Pico de energía (8/10)**, entusiasmo de quien comparte un dato bueno | «¡**Sube** al **segundo piso**! // Ventas **por mayor**» ↘. Arranca 0,25 s después del «ding» y del *drop* de 11,50 | No (off) |
| 6 | 15,00–18,85 | P1 | Menaje, organizadores, decoración, regalos… para surtir tu negocio. | Enumeración con ritmo, una palabra por chip | Comienzos de palabra fijos: «**Menaje**» 15,00 · «**organizadores**» 15,80 · «**decoración**» 16,60 · «**regalos**» 17,40 · «para surtir tu **negocio**» 18,05–18,85. Si la toma no cae ahí, se corta y desliza cada palabra en la edición | No (off) |
| 7 | 19,20–20,60 | P2 | ¡Uy, cuánta variedad! | Sorpresa sincera, sin exagerar | «¡**Uy**, / cuánta **variedad**!» «Uy» corto y espontáneo | Sí |
| 8 | 21,30–25,55 | P1 | Primer piso para tu casa. Segundo piso para tu negocio. | Resumen claro, con firmeza amable | «**Primer piso** para tu **casa**.» (21,30–22,95) // pausa de 0,75 s // «**Segundo piso** para tu **negocio**.» (23,70–25,55). El «ding» (2) de 23,60 suena en la pausa | Sí |
| 9 | 26,30–29,20 | P1 | Ven a Ají. ¡Te esperamos en los dos pisos! | Bienvenida, más pausada y amable (energía 6) | «Ven a **Ají**.» // «¡Te **esperamos** en los **dos pisos**!» ↘. Termina antes de 29,40 para que el «ding-ding» suene limpio. *Con número confirmado:* «Ven a Ají o escríbenos al WhatsApp de ventas.» en la misma ventana | Sí |

### 1.4 Dirección de locución, versión de 15 s
Las líneas A, D y E son idénticas a las escenas 1, 7 y 9 de la de 30 s y se reutilizan (misma toma y mismo lipsync). B y C son nuevas.

| Esc. | Ventana (s) | Pj | Línea (texto TTS) | Intención | Énfasis y pausas | En cámara |
|---|---|---|---|---|---|---|
| A | 0,15–1,75 | P1 | ¿Por unidad o por mayor? | = escena 1 | = escena 1 | Sí |
| B | 2,25–4,70 | P1 | En Ají, primer piso: para tu casa. | Cálida, guía | «En **Ají**, / **primer piso**: // para tu **casa**» ↘ | Sí |
| C | 5,20–8,70 | P1 | Segundo piso: ventas por mayor para surtir tu negocio. | Energía 8 al arrancar, entra con el *drop* de 5,00 | «**Segundo piso**: // ventas **por mayor** / para surtir tu **negocio**» ↘ | No (off) |
| D | 9,20–10,60 | P2 | ¡Uy, cuánta variedad! | = escena 7 | = escena 7 | Sí |
| E | 11,30–14,20 | P1 | Ven a Ají. ¡Te esperamos en los dos pisos! | = escena 9 | Termina antes del «ding-ding» de 14,40 | Sí |

> Las ventanas de voz son **estimadas** (≈ 5,5–6 sílabas/s). Con la voz real se re-sincronizan el mapa, los .srt (`subtitulos_provisional_*.srt`) y la mezcla.

---

## 2. Música

### 2.1 Brief
- **Estilo:** cumbia-pop peruana alegre y luminosa, instrumental y **sin letra ni coros**, con un toque navideño de cascabeles suaves. **Ningún villancico reconocible.**
- **Tempo y tonalidad:** **100 BPM**, 4/4, **La mayor** sugerida (los «ding» de los SFX son E5 y A5, la 5.ª y la tónica, así que suenan afinados con la pista).
- **Instrumentación:** güiro en corcheas, bajo con tónica y quinta saltarín, guitarra rítmica limpia, timbal ligero y un riff de teclado o guitarra en el *drop*. Cascabeles muy suaves (en enero, la misma pista sin cascabeles).
- **Espacio para la voz:** arreglo despejado en el rango de 1–4 kHz durante los diálogos; el riff va en registro medio-agudo y entra solo en los compases señalados.
- **Fuente:**
  - **(a) Generada con ElevenLabs Music vía Higgsfield:** ≈ 4,4 créditos por 30 s (dato de Maki). **Recomendada:** pista propia, sin Content ID de terceros.
  - **(b) Librería con licencia comercial clara**, por ejemplo Pixabay Music `[VALIDAR licencia vigente y riesgo de reclamos de Content ID]`.
  - **(c)** Biblioteca comercial de TikTok o Meta añadida en la app (solo en orgánico y con cuenta de empresa `[VALIDAR tipo de cuenta]`). En ese caso se exporta además la versión con solo voz y SFX.
  - **Nunca** música con derechos sin licencia.

**Prompt para el generador** (en inglés, porque estos modelos responden mejor así):
```text
Instrumental Latin cumbia-pop, 100 BPM, A major, bright, friendly and festive. Peruvian cumbia feel:
güiro in eighth notes, bouncy root-fifth bass, clean rhythm guitar, light timbales, very soft sleigh
bells for a Christmas touch. No vocals, no choir, no recognizable Christmas carol melody.
Structure: light 2-second intro; groove verse; one-bar build with timbal fill; big but clean drop at
11.5 s with a catchy keyboard riff; sparse breakdown around 21 s; short final tag and one clean final
hit at 28.3 s with a short ring-out, ending at 30 s. Mixed as a bed for voice-over: keep the
1–4 kHz range open.
```

### 2.2 Grilla y alineación
A 100 BPM, un pulso dura 0,60 s y un compás 2,40 s. Los cortes del guion (5,00 · 11,50 · 21,00) **no caen todos en una sola grilla de 100 BPM**, porque sus separaciones (6,5 s y 9,5 s) no son múltiplos de 0,6. Se resuelve así, sin mover el guion ni los subtítulos:
- **30 s:** la música se desliza para que el **downbeat del *drop* caiga en 11,50**. Los pulsos quedan en 0,10 + 0,6·k y los compases empiezan en 1,90 · 4,30 · 6,70 · 9,10 · **11,50** · 13,90 · 16,30 · 18,70 · 21,10 · 23,50 · 25,90 · 28,30. Desvíos: el corte de 5,00 queda a 0,10 s de un pulso (4,90) y el de 21,00 a 0,10 s de un downbeat (21,10). Son 3 fotogramas, imperceptibles bajo el whoosh.
- **15 s:** downbeats en 0,20 · 2,60 · **5,00 (*drop*)** · 7,40 · 9,80 · 12,20 · 14,60. Los cortes de 2,00, 5,00 y 11,00 caen en un pulso exacto; el de 9,00 queda a 0,20 s.
- **Cierre:** Neko pedía cerrar en un tiempo fuerte en 30,0. Propongo un **golpe final en 28,30 (30 s) y en 13,40 (15 s)** con una cola que decae, para que la firma «ding-ding» (29,40 / 14,40) suene **limpia y sola**: es lo último que se escucha. Un golpe en 30,00 caería en el último fotograma y se perdería.

### 2.3 Estructura por segundos, versión de 30 s
| Tramo (s) | Sección | Escenas | Qué hace la música |
|---|---|---|---|
| 0,00–1,90 | Intro / anacrusa | 1 (gancho) | Solo güiro y cascabeles, −6 dB respecto al groove. Deja espacio a los «ding» de 0,00 y 1,00 |
| 1,90–9,10 | Verso (3 compases) | 2–3 | Groove completo de cumbia, sin riff |
| 9,10–11,50 | Subida (1 compás) | 4 | Redoble de timbal de 10,30 a 11,20 y **stop** de 11,20 a 11,50 (P2 termina en 11,25) |
| **11,50** | ***Drop*** | 5 | Entrada completa con riff (+3 dB), junto con el «ding» del piso 2 |
| 11,50–21,10 | Coro instrumental (4 compases) | 5–7 | Riff solo en los compases de 11,50 y 16,30; entre ellos, base. Los «pop» de chips siguen a la voz, no a la grilla |
| 21,10–25,90 | *Breakdown* (2 compases) | 8 | Baja la densidad (bajo + güiro), porque es la línea más cargada de texto |
| 25,90–28,30 | Tag final (1 compás) | 9 | Riff corto |
| **28,30** | Golpe final | 9 | Acorde + platillo corto, cola ≤ 1 s |
| 29,40–30,00 | — | 9 | Solo el «ding-ding» y la cola musical por debajo de −30 dB |

### 2.4 Estructura por segundos, versión de 15 s (se edita de la pista de 30 s)
| Tramo (s) | Sección | Escenas | Fuente en la pista de 30 s |
|---|---|---|---|
| 0,00–2,60 | Intro (anacrusa + 1 compás) | A | Intro |
| 2,60–5,00 | Verso (1 compás) con subida corta de 4,40 a 4,90 | B | Último compás de la subida (9,10–11,50) |
| **5,00** | ***Drop*** | C | 11,50 |
| 5,00–12,20 | Coro (3 compases) | C–E | 11,50–18,70 |
| 12,20–13,40 | Tag | E | 25,90–27,10 |
| **13,40** | Golpe final con cola; ding-ding en 14,40 | E | 28,30 |
Si los cortes por compás no suenan naturales, se genera una pista propia de 15 s `[COTIZAR ≈ 2,2 créditos, estimado proporcional]`.

---

## 3. Mapa de tiempos (al centésimo)
Las ganancias de los SFX van en dB sobre el archivo, que tiene un pico de −3 dBFS. La lista completa y legible por máquina está en `mapa_tiempos.json`.

### 3.1 Versión de 30 s
| t (s) | Voz | Música | SFX (ganancia) |
|---|---|---|---|
| 0,00 | | Intro suave | ding_1 (−4) |
| 0,15–1,75 | P1 «¿Por unidad o por mayor?» | | |
| 1,00 | | | ding_2 (−4) |
| 1,90 | | Downbeat del verso | |
| 2,00 | | | whoosh (−8) · ambiente de calle 2,00–3,50 **[PENDIENTE de grabar]** |
| 2,20–4,70 | P1 (off) «En Ají Importaciones China tienes las dos.» | | |
| 3,50 | | | swish_zoom (−12) |
| 5,00 | | | barrido_franjas (−8) |
| 5,10 | | | campanitas (−14), 0,80 s |
| 5,25–8,75 | P1 «Primer piso: para tu casa y para regalar esta Navidad.» | | |
| 9,00 | | | rueditas_carrito (−12), 1,20 s, de izquierda a centro |
| 9,10 | | Subida | |
| 9,30–11,25 | P2 «Señorita, ¿y para mi bodega?» | | |
| 10,30–11,20 / 11,20–11,50 | | Redoble / stop | |
| **11,50** | | ***Drop*** | ding_2 (−4) |
| 11,60 | | | pasos_escalera (−14), 1,40 s |
| 11,75–14,25 | P1 (off) «¡Sube al segundo piso! Ventas por mayor.» | | |
| 15,00–18,85 | P1 (off) «Menaje, organizadores, decoración, regalos… para surtir tu negocio.» | Coro | pop_chip (−10) en 15,00 · 15,80 · 16,60 · 17,40 · whoosh_suave (−14) en 16,50 |
| 19,00 | | | sparkle (−10) |
| 19,20–20,60 | P2 «¡Uy, cuánta variedad!» | | |
| 21,00 | | | whoosh (−8) |
| 21,10 | | *Breakdown* | |
| 21,20 | | | ding_1 (−7) |
| 21,30–22,95 / 23,70–25,55 | P1 «Primer piso para tu casa.» // «Segundo piso para tu negocio.» | | ding_2 (−7) en 23,60 |
| 25,90 | | Tag | |
| 26,00 | | | whoosh_logo (−8) |
| 26,30–29,20 | P1 «Ven a Ají. ¡Te esperamos en los dos pisos!» | | |
| 28,30 | | Golpe final y cola | |
| **29,40** | | | **ding_ding (−2)**, firma |
| 30,00 | Fin | | |

### 3.2 Versión de 15 s
| t (s) | Voz | Música | SFX (ganancia) |
|---|---|---|---|
| 0,00 / 1,00 | | Intro (downbeat 0,20) | ding_1 (−4) / ding_2 (−4) |
| 0,15–1,75 | P1 «¿Por unidad o por mayor?» | | |
| 2,00 / 2,10 | | | barrido_franjas (−8) / campanitas (−14) |
| 2,25–4,70 | P1 «En Ají, primer piso: para tu casa.» | Verso 2,60 · subida 4,40–4,90 | |
| **5,00** | | ***Drop*** | ding_2 (−4) |
| 5,10 | | | pasos_escalera_corto (−14), 1,20 s, hasta 6,30 |
| 5,20–8,70 | P1 (off) «Segundo piso: ventas por mayor para surtir tu negocio.» | Coro | pop_chip (−10) en 7,00 y 7,60 |
| 9,00 | | | sparkle (−10) |
| 9,20–10,60 | P2 «¡Uy, cuánta variedad!» | | |
| 11,00 | | | whoosh_logo (−8) |
| 11,30–14,20 | P1 «Ven a Ají. ¡Te esperamos en los dos pisos!» | Tag 12,20 · golpe final 13,40 | |
| **14,40** | | | **ding_ding (−2)** |
| 15,00 | Fin | | |

---

## 4. SFX propios (sintetizados en local)
Los genera `generar_sfx.py` (numpy, semilla fija y reproducible): son 100 % propios y no usan muestras externas. Se guardan en `sfx/` como WAV PCM de 24 bits, 48 kHz y estéreo. **Cifras medidas con ffmpeg** (`medir.sh` → `mediciones_sfx.txt`):

| Archivo | Duración (s) | Pico (dBFS) | True peak (dBTP) | RMS (dB) | LUFS int. | Credibilidad | Nota |
|---|---|---|---|---|---|---|---|
| ding_1 | 0,500 | −3,00 | −3,0 | −12,7 | −10,5 | Alta | Campanilla de ascensor en E5 (659 Hz), parciales tipo vibráfono |
| ding_2 | 0,500 | −3,00 | −3,0 | −17,0 | −14,5 | Alta | A5 (880 Hz), una 4.ª más aguda |
| ding_ding | 0,600 | −3,00 | −3,0 | −14,8 | −11,7 | Alta | **Firma sonora** E5 → A5 (+0,18 s) |
| whoosh | 0,300 | −3,00 | −3,0 | −18,2 | n/a* | Media-alta | Ruido con barrido de 400 → 2500 → 900 Hz y paneo de izquierda a derecha |
| whoosh_suave | 0,300 | −3,00 | −2,9 | −19,1 | n/a* | Media-alta | Más grave y estrecho |
| whoosh_logo | 0,400 | −3,00 | −3,0 | −20,1 | −14,4 | Media-alta | Subida de 250 → 3200 Hz |
| swish_zoom | 0,300 | −3,00 | −2,8 | −20,9 | n/a* | Alta | Barrido ascendente de 900 → 6500 Hz + «zuum» tonal leve |
| barrido_franjas | 0,300 | −3,00 | −3,0 | −21,9 | n/a* | Media-alta | Whoosh «rasposo» con modulación de 25 → 60 Hz (franjas que pasan) |
| pop_chip | 0,150 | −3,00 | −3,0 | −16,5 | n/a* | Alta | Pop con caída de tono de 1230 → 330 Hz |
| campanitas | 0,800 | −3,00 | −3,0 | −22,6 | −17,2 | Media | Cascabeles: 3 sacudidas en corcheas a 100 BPM |
| sparkle | 0,500 | −3,00 | −2,5 | −17,7 | −11,2 | Alta | Arpegio pentatónico de La ascendente + brillo |
| rueditas_carrito | 1,200 | −3,00 | −3,0 | −21,0 | −18,3 | **Media-baja** | Rodadura + juntas de cerámica cada 0,17 s, de izquierda a centro |
| pasos_escalera | 1,400 | −3,00 | −3,0 | −21,3 | −19,8 | **Media-baja** | 5 pasos cada 0,30 s (corcheas), con eco de escalera |
| pasos_escalera_corto | 1,200 | −3,00 | −2,9 | −21,5 | −19,7 | **Media-baja** | 4 pasos (versión de 15 s) |
\* ebur128 necesita al menos 0,4 s para calcular el LUFS; por eso se reporta el RMS.

**Lo que no sale creíble sintetizado, y la alternativa (gratis):**
- **Pasos y rueditas:** sirven como guía y quedan pasables bajo la voz (−14/−12 dB), pero suenan «a sintetizador» si se escuchan solos. **Alternativa:** grabar *foley* real con un celular en el propio local: subir la escalera amarilla y pasar un carrito por la cerámica. Son 2 minutos, auténtico y sin licencias. Si no se puede, bancos con licencia **CC0** (por ejemplo Freesound filtrado por CC0) `[VALIDAR licencia de cada archivo]`.
- **Ambiente de calle (2,00–3,50):** **no se sintetizó**, porque un murmullo sintético suena a ruido rosa. **Alternativa:** grabar 20 s de ambiente frente al local, sin voces inteligibles (se pasa por un pasa-bajos para que nadie sea identificable), o CC0.
- Las campanitas son correctas a −14 dB bajo la voz. Si Izumi las quiere protagonistas, la música generada ya trae cascabeles.

---

## 5. Maquetas (scratch) para Shiro
Las genera `armar_maquetas.py` y van en `maqueta/`. Contienen los SFX en sus tiempos, un **click a 100 BPM** (pulso de 1,6 kHz; el downbeat sube a 2,2 kHz y +4 dB, alineado con la grilla de §2.2) y **tonos guía de diálogo**: P1 = tono continuo agudo (≈ 600 Hz) y P2 = tono grave pulsante (≈ 330 Hz con trémolo de 6 Hz). Están normalizadas con loudnorm en dos pasadas. **Medición con ebur128:**

| Archivo | Duración | LUFS integrados | True peak | LRA | Pico |
|---|---|---|---|---|---|
| maqueta_30s.wav | 30,000 s | **−14,1** | **−1,0 dBTP** | 3,5 LU | −0,99 dBFS |
| maqueta_15s.wav | 15,000 s | **−14,3** | **−1,0 dBTP** | 2,8 LU | −0,99 dBFS |
| stem_sfx_30s.wav (solo SFX, para la mezcla) | 30,000 s | −20,7 | −5,0 dBTP | — | −5,00 dBFS |
| stem_sfx_15s.wav | 15,000 s | −19,6 | −5,0 dBTP | — | −5,00 dBFS |
Diferencia de loudness entre versiones: 0,2 LU (objetivo ≤ 0,5 LU).

---

## 6. Especificación de mezcla y máster
| Parámetro | Objetivo | Cómo se logra |
|---|---|---|
| Loudness integrado | **−14 LUFS** (±0,5 entre las versiones de 15 s y 30 s) | loudnorm en dos pasadas (lineal) |
| True peak | **≤ −1 dBTP** en el archivo final codificado | Se masteriza a −1,5 dBTP para dejar margen al AAC |
| Voz | Manda. Stem a −16 LUFS, pasa-altos de 80 Hz | `mezcla_final.sh` |
| Música | −22 LUFS sin voz (6 dB bajo la voz); **ducking por sidechain** con la voz como llave → **≈ −18 dB bajo la voz** | `sidechaincompress` threshold 0,012, ratio 2, ataque 40 ms, release 400 ms |
| Ducking | **12–18 dB** (pedido de Maki), compatible con el −18/−20 dB que pide Neko | **Medido con stems de prueba: 14,6 dB (p10 13,7 dB) y música a −18,0 dB bajo la voz.** Se recalibra con la voz real |
| SFX | 6–14 dB bajo la voz; ninguno tapa una palabra | Ganancias de `mapa_tiempos.json` |
| Entrega | **AAC-LC 48 kHz estéreo, 256 kbps** (≥ 192) en MP4 H.264, y un WAV de 24 bits de respaldo | Remux sin recodificar el video |
**Prueba de la cadena completa** (voz = tonos guía, música = ruido + acorde de prueba): AAC final de **−14,0 LUFS / −2,1 dBTP** en 30 s y de **−14,1 LUFS / −2,3 dBTP** en 15 s; AAC 48 kHz estéreo ≈ 244 kbps medidos. Las salidas quedaron en el scratchpad y no en el repositorio.

Uso: `./mezcla_final.sh 30 voz_30s.wav musica_30s.wav [video_30s.mp4]`. Genera `mezcla/master_30s.wav`, `master_30s.m4a` y, si se pasa el video, `video_30s_con-audio.mp4`, que **no va a git**: `.gitignore` ya excluye `*.mp4`.

---

## 7. QA de audio
**Sincronía labial (planos en cámara: 1, 3, 4, 7, 8 y 9 / A, B, D y E)**
1. Revisión fotograma a fotograma a 30 fps en las consonantes **bilabiales**, donde los labios deben cerrarse: «**P**or», «**m**ayor», «**b**odega», «**p**rimer **p**iso», «**V**en», «es**p**era**m**os». Hay una referencia de desfase tolerable: el audio no debe adelantarse más de unos 45 ms ni atrasarse más de unos 125 ms (umbrales de detectabilidad de la Rec. UIT-R BT.1359 `[VERIFICAR la cifra en la norma]`). Mi criterio interno es más estricto: ±1 fotograma (33 ms).
2. Video de control con la onda debajo de la imagen:
   `ffmpeg -i video.mp4 -filter_complex "[0:a]showwaves=s=1080x200:mode=cline:colors=white[w];[0:v][w]overlay=0:1720" -c:a copy qa_sync.mp4`, además de reproducirlo al 50 %.
3. Hay que revisar en especial a **P2 en la escena 4**, que mira hacia P1 o fuera de cuadro: el lipsync de perfil falla más.

**Pronunciación**
- **«AJI» se pronuncia «a-JÍ»** /aˈxi/, palabra aguda como el ají peruano, coherente con el logo de los tres ajíes. Se descarta deletrearla («a-jota-i»). En el TTS se escribe «Ají». **`[VALIDAR con el cliente]`**: hay que preguntar cómo dicen la marca ellos mismos y en su publicidad previa.
- Checklist por toma: acento agudo en «Ají»; «j» suave peruana; seseo; «Importaciones», «organizadores» y «decoración» sin comerse sílabas; «Navidad» con la «d» final suave; ningún giro mexicano o peninsular. **No hay números ni precios en la locución.**

**Técnico** (en cada máster):
- `ebur128=peak=true` sobre el **AAC final**: −14 ±0,5 LUFS y TP ≤ −1,0 dBTP.
- Diferencia entre las versiones de 15 s y 30 s ≤ 0,5 LU.
- `astats`: 0 muestras recortadas.
- `silencedetect=n=-50dB:d=0.5`: ningún silencio salvo los previstos.
- Los .srt se re-sincronizan con la voz real; los comienzos de los pops de chip se comparan con las palabras de la escena 6.

---

## 8. Cotización de lo pagado (estimación; no se generó nada)
| Concepto | Cantidad (base de cálculo) | Créditos Higgsfield | Estado |
|---|---|---|---|
| Voz P1 + P2, ElevenLabs v4 vía Higgsfield | 11 líneas únicas, **461 caracteres** (P1 412 · P2 49); con 2 tomas por línea, ≈ 920 caracteres. La de 15 s reutiliza A, D y E | `[COTIZAR]` (tarifa por carácter o por generación) | Sin cotizar: no tuve herramienta de precios en esta sesión |
| Música de 30 s, ElevenLabs Music | 1 pista de 30 s | **≈ 4,4** (dato de Maki) | Pendiente de aprobación |
| Música de 15 s | Se edita de la de 30 s | **0** (≈ 2,2 si se genera aparte, proporcional) `[COTIZAR]` | — |
| Lipsync (Sync Lipsync) | Planos en cámara: 19,5 s (30 s) + 11,0 s (15 s); **únicos 22,5 s** reutilizando A, D y E | `[COTIZAR]` (tarifa por segundo) | Sin cotizar |
| SFX, maquetas, mezcla y máster | Local | **0** | Hecho |
| **Total conocido** | | **≈ 4,4 créditos + voz `[COTIZAR]` + lipsync `[COTIZAR]`** | **Supera el saldo de 4 créditos** |
*Referencia (lo cotiza Shiro, no es audio): Seedance 2.0 Mini de 15 s en 720p, 15 créditos; Seedance 2.5 de 15 s, 105, y de 30 s, 210.*
**Decisión para Izumi:** con 4 créditos no alcanza ni la música. Hay que (a) recargar o cambiar de plan (y confirmar de paso que ese plan permita uso comercial), o (b) usar música de librería con licencia comercial clara (0 créditos) y gastar solo en voz y lipsync.

---

## 9. Pendientes
- `[VALIDAR número de ventas]` → mientras no esté, CTA alternativo. `[VALIDAR dirección]` → solo en la tarjeta, no en la locución.
- `[VALIDAR con el cliente]` pronunciación «a-JÍ».
- `[VALIDAR términos]` del uso comercial de la voz y la música en el plan de Higgsfield que se use.
- `[COTIZAR]` voz y lipsync.
- Grabar el *foley* (escalera, carrito, ambiente de calle) en el local, o buscarlo en CC0.
- Revisar contra `plan-visual.md` de Shiro cuando exista, y re-sincronizar todo con la voz real.
- Al publicar, activar la etiqueta de contenido IA en TikTok y Meta (voces y personas IA).

## 10. Archivos
`plan-audio.md` · `mapa_tiempos.json` · `generar_sfx.py` · `armar_maquetas.py` · `mezcla_final.sh` · `medir.sh` · `mediciones_sfx.txt` · `mediciones_maquetas.txt` · `subtitulos_provisional_30s.srt` · `subtitulos_provisional_15s.srt` · `sfx/*.wav` (14) · `maqueta/maqueta_{30,15}s.wav` · `maqueta/stem_sfx_{30,15}s.wav`
