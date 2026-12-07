# Importaciones China AJI (Corporación AJI) — Plan de difusión y lanzamiento de la convocatoria Ventas y Almacén

**Cliente:** corporacion-aji · **Área:** Marketing y Contenido (Neko) · **Para:** Izumi (ejecuta), persona de AJI que atiende el WhatsApp, Shiro (Diseño), Teru (Talento), Kuro (Analítica), Itachi (Idiomas)
**Fecha:** 2026-12-07 · **Versión:** v1 · **Base:** brief creativo v2 (concepto C «Por cajón, por docena… y por talento» + A «¡Chamba YA!» táctico), proceso de selección v2 de Teru y perfiles de puesto v1.
**Estado:** listo para ejecutar en cuanto AJI confirme los 4 datos bloqueantes (sección 6.1).

---

## 0. Resumen ejecutivo

1. **Qué es:** el plan para salir a la calle y a las redes en 14 días con **todas las piezas ya escritas** (6 posts, 3 guiones de reel, 6 estados, 2 difusiones, 4 avisos de portal, afiche de puerta, comentario fijado, 12 respuestas tipo y 3 anuncios de Meta). Izumi solo copia, pega y reemplaza los `___`.
2. **Mañana, martes 08/12 (feriado nacional, Día 0):** no se publica. Se cierran los **4 datos bloqueantes** con AJI (monto del sueldo, horas de entrada y salida, distrito y dirección, persona que responde el WhatsApp), se preparan cuentas, enlaces y grupos, y se firman las autorizaciones de imagen. **Día 1 propuesto: miércoles 09/12** `[VALIDAR]`; **cierre: martes 22/12** `[VALIDAR fecha límite]`, antes de Navidad.
3. **Canales:** Facebook (página + grupos de empleo por distrito) e Instagram como motor; TikTok y Reels para Ventas y Mostrador; estados y difusión de WhatsApp + referidos; Computrabajo, Bumeran e Indeed para Encargado(a) de almacén y Asesor(a) mayorista; afiche de puerta, volanteo y perfil de Google como canal de calle. Cada canal tiene **su código** (AJI-FB, AJI-IG, AJI-TT, AJI-WA, AJI-QR, AJI-PORTAL, REFERIDO), el mismo del registro de Teru, para que Kuro mida el embudo.
4. **Reglas que no se rompen:** el puesto **no es por planilla** → ninguna pieza menciona beneficios de ley; si alguien pregunta, se responde con la verdad (texto de Teru). No se promete bono de referidos, «pago puntual» ni «línea de carrera» sin aprobación. No se publica ninguna pieza con «S/ ___» sin completar.
5. **Pauta de Meta (opcional):** anuncios de clic a WhatsApp con dos escenarios de presupuesto `[VALIDAR]`. En Perú la categoría especial «Empleo» de Meta **no es obligatoria** (lo es para EE. UU., Canadá y partes de Europa), pero se aplican igual sus criterios: 18+, todos los géneros, sin filtrar por perfil personal.

---

## 1. Objetivo y KPIs

### 1.1 Objetivo

> **Conseguir, en 14 días de campaña, una terna de candidatos recomendados por Teru para cada vacante de los 4 puestos.**

| Puesto | Vacantes | Meta de postulantes calificados (pasan el filtro de WhatsApp) | Meta de asistentes a la jornada de evaluación |
|---|---|---|---|
| Asesor(a) de ventas mayorista | ___ `[VALIDAR]` | vacantes × 8 `[supuesto de trabajo]` | vacantes × 5 `[supuesto de trabajo]` |
| Vendedor(a) de mostrador | ___ `[VALIDAR]` | vacantes × 8 | vacantes × 5 |
| Auxiliar de almacén | ___ `[VALIDAR]` | vacantes × 8 | vacantes × 5 |
| Encargado(a) de almacén | ___ `[VALIDAR]` | vacantes × 8 | vacantes × 5 |

**Cómo se llegó al «× 8» y «× 5» (supuesto, no dato de mercado):** Teru recomienda una **terna** por vacante; para tener 3 recomendables suele hacer falta evaluar más personas, porque algunas no asisten y otras no alcanzan el puntaje. AJI no tiene datos de convocatorias anteriores, así que estos multiplicadores son **solo un punto de partida** y se recalibran con datos reales en el **corte del Día 7** `[VALIDAR con Teru y Kuro]`.

### 1.2 KPIs (alineados con el registro de postulantes de Teru, sección 8)

| KPI | Fórmula | Columna(s) del registro | Lectura |
|---|---|---|---|
| **Respuestas (mensajes recibidos)** | N.º de filas con `fecha_primer_mensaje` en el periodo | `fecha_primer_mensaje` | Volumen total que genera la campaña |
| **Postulantes por canal y puesto** | Conteo por `canal` × `puesto` | `canal`, `puesto` | Qué canal trae a quién |
| **Tasa de calificados** | Filas con `filtro_resultado` = PASA ÷ filas con filtro respondido × 100 | `filtro_resultado` | Calidad del canal (no solo cantidad) |
| **Calificados por canal** | Conteo de PASA por `canal` | `canal`, `filtro_resultado` | El KPI que decide dónde reforzar |
| **Tiempo de respuesta de AJI** | `fecha_respuesta_aji` − `fecha_primer_mensaje` (días) | ambas | Meta de Teru: 1 día o menos |
| **Asistencia a la jornada** | `asistio_jornada` = SI ÷ citados × 100 | `asistio_jornada` | Si cae, revisar recordatorio M4 y claridad de la dirección |
| **Costo por postulante (CPP)** | Inversión en pauta (S/) ÷ postulantes con canal de pauta | `canal` = AJI-AD (propuesto, ver 1.3) | Solo si hay pauta |
| **Costo por calificado** | Inversión en pauta (S/) ÷ calificados con canal de pauta | `canal`, `filtro_resultado` | El que manda para subir o bajar presupuesto |
| **Motivo principal de descarte** | Moda de `motivo_no_pasa` por canal | `motivo_no_pasa` | Si es HORARIO o LLEGADA_AL_LOCAL, el aviso no está dejando claro el dato |
| **Métricas nativas** (no van al registro) | Alcance, reproducciones, retención a 3 s, clics al enlace, comentarios | Paneles de Meta, TikTok, portales | Comparar ganchos y piezas entre sí |

**Metas numéricas de CPP y tasa de calificados:** no se fijan hoy (no hay línea base). Se fijan en el corte del Día 7.

### 1.3 Códigos de canal y enlaces de WhatsApp

Los 7 primeros códigos ya existen en el registro de Teru. Se **proponen 2 nuevos** para no mezclar orgánico con pauta ni con Google `[VALIDAR con Teru y Kuro para agregarlos a la lista desplegable]`.

| Código | Canal | Enlace que se usa en la pieza (el código llega escrito solo) |
|---|---|---|
| AJI-FB | Facebook orgánico (página y grupos) | `https://wa.me/51966378988?text=AJI-FB` |
| AJI-IG | Instagram orgánico | `https://wa.me/51966378988?text=AJI-IG` |
| AJI-TT | TikTok | `https://wa.me/51966378988?text=AJI-TT` |
| AJI-WA | Estados y difusión de WhatsApp | `https://wa.me/51966378988?text=AJI-WA` |
| AJI-QR | Volante A5 y afiche de puerta (QR) | `https://wa.me/51966378988?text=AJI-QR` |
| AJI-PORTAL | Computrabajo, Bumeran, Indeed | Se escribe en el texto del aviso |
| REFERIDO | Recomendado por un trabajador o contacto | Se escribe en el mensaje de difusión |
| **AJI-AD** *(nuevo)* | Anuncios pagados de Meta | Mensaje prellenado del anuncio |
| **AJI-GM** *(nuevo)* | Perfil de empresa en Google (Maps) | `https://wa.me/51966378988?text=AJI-GM` |

> Si el postulante escribe sin código, la persona de AJI le pregunta C4 («¿Cómo te enteraste?») y registra el canal (Teru, sección 3.1).

---

## 2. Mapa de canales en Lima: qué pieza va en cada uno y por qué

| Canal | Pieza | Puestos que prioriza | Por qué este canal | Código |
|---|---|---|---|---|
| **Página de Facebook** de Importaciones China AJI `[VALIDAR si existe; si no, crearla en el Día 0]` | P1 (estrella), P2 (carrusel), P3, P4, P5, P6 + Reels 1–3 + comentario fijado | Todos | Es la «casa» a la que llegan los que ven el aviso en grupos: tiene que verse viva y con el aviso fijado arriba | AJI-FB |
| **Grupos de empleo de Facebook** por distrito y por zona comercial | P1 versión para grupos (P1-G) + imagen del post estrella | Mostrador, Auxiliar de almacén, Asesor(a) mayorista | El brief v2 (hipótesis 1.3) los pone como segundo lugar donde se busca chamba; se segmenta por zona sin pagar | AJI-FB |
| **Instagram** | P1–P6 (carrusel P2 como pieza principal), historias H1–H3 del brief, Reels 1–3 | Ventas y Mostrador | El carrusel «Abre la caja» funciona mejor en Instagram; las historias permiten sticker de enlace a WhatsApp | AJI-IG |
| **TikTok** `[VALIDAR si existe cuenta]` | Reels 1–3 (mismos videos, subidos de forma nativa) | Ventas y Mostrador | Formato de video vertical con descubrimiento por intereses y ubicación, aun sin seguidores | AJI-TT |
| **Estados de WhatsApp** (número 966 378 988 y celulares de quienes acepten compartir) | E1–E6 | Todos | Llegan a los contactos que ya tienen guardado el número: clientes, proveedores, conocidos de la zona | AJI-WA |
| **Difusión a red de contactos** | D1 (contactos de AJI) | Todos | Aprovecha la red real del negocio. Las listas de difusión de WhatsApp solo llegan a quien tiene guardado el número de AJI | AJI-WA |
| **Programa de referidos** (trabajadores actuales) | D2 + volante digital | Todos, sobre todo almacén | Quien recomienda conoce el trabajo real; **sin bono** mientras AJI no apruebe uno `[VALIDAR]` | REFERIDO |
| **Computrabajo** (pe.computrabajo.com) | Aviso de portal × 4 puestos | Encargado(a) de almacén, Asesor(a) mayorista | Para perfiles con experiencia que buscan por portal y filtran por distrito | AJI-PORTAL |
| **Bumeran** (bumeran.com.pe) | Aviso de portal × 4 | Encargado(a), Asesor(a) mayorista | Idem; amplía el alcance a candidatos con CV | AJI-PORTAL |
| **Indeed** (pe.indeed.com) | Aviso de portal × 4 | Encargado(a), Asesor(a) mayorista | Publicación gratuita con revisión previa; útil como tercer portal | AJI-PORTAL |
| **Afiche en la puerta** del local y del almacén | Afiche A3 (texto en 4.9) con QR | Mostrador, Auxiliar | El brief v2 (hipótesis 1.3) señala el cartel de la puerta como forma habitual de buscar trabajo en zonas comerciales | AJI-QR |
| **Volanteo** en zona de comercio mayorista cercana al local `[VALIDAR distrito]` | Volante A5 del brief v2 (3.8) | Mostrador, Auxiliar, Asesor(a) | Llega a gente que ya trabaja en el rubro (bazares, galerías, tiendas por mayor) | AJI-QR |
| **Perfil de empresa en Google (Maps)** `[VALIDAR si AJI tiene perfil verificado]` | Publicación «Novedad» (texto en 4.10) + foto del afiche | Todos | Quien busca «Importaciones China AJI» o pasa por la zona ve que están contratando y la dirección exacta | AJI-GM |
| **Meta Ads** (opcional) | Anuncios A1–A3 (sección 5) | El puesto con menos calificados en el corte | Acelera el alcance por radio alrededor del local | AJI-AD |

### 2.1 Grupos de Facebook: cómo encontrarlos y cuáles usar (sin inventar nombres)

**Cómo buscarlos (Día 0, 30–45 min):**
1. En el buscador de Facebook escribir, filtrando por **Grupos**: «empleo [distrito]», «trabajo [distrito]», «bolsa de trabajo [distrito]», «chamba [distrito]», «empleos Lima», «trabajo Lima Centro / Lima Norte / Lima Este / Lima Sur», y búsquedas del rubro: «trabajo almacén Lima», «trabajo ventas Lima», «empleo [zona comercial cercana]». `[distrito]` = el del local y los distritos vecinos `[VALIDAR]`.
2. Anotar cada grupo en una hoja simple (Kuro puede agregarla al registro): nombre del grupo, enlace, n.º de miembros, ¿acepta avisos de empresas?, ¿pide aprobación?, días y horas permitidos, fecha de cada publicación.

**Criterios para elegir (quedarse con 10–15 grupos):**
| Criterio | Sí | No |
|---|---|---|
| Actividad | Publicaciones de las últimas 24–48 h con comentarios reales | Último post de hace semanas o solo spam |
| Ubicación | El nombre o las reglas mencionan el distrito del local o uno vecino, o Lima en general | Grupos de otra ciudad o país |
| Reglas | Permiten avisos de empleo (leer «Reglas del grupo» antes de pedir unirse) | Prohíben avisos o cobran por publicar |
| Moderación | Hay administradores activos que eliminan estafas | Lleno de «gana S/ 5 000 desde casa» (ahí el aviso pierde credibilidad) |
| Tamaño | Mezclar 2–3 grandes (Lima) con varios medianos (distrito) | Elegir solo por número de miembros |

**Cómo publicar:** desde la **página** de AJI si el grupo lo permite (refuerza a la marca); si no, desde el perfil de Izumi o de quien AJI designe `[VALIDAR]`. Usar P1-G + imagen del post estrella. **Máximo una publicación por grupo cada 5–7 días** (o lo que digan las reglas), en **lotes de 3–5 grupos por día** para no ser marcado como spam. Responder los comentarios con las respuestas tipo (4.12) y desviar a WhatsApp.

---

## 3. Calendario de 14 días

**Fechas propuestas** `[VALIDAR]`: Día 0 = martes 08/12 (feriado: preparación, sin publicar). Día 1 = miércoles 09/12. Día 14 = martes 22/12 (cierre). Los domingos 13/12 y 20/12 AJI no atiende: no se publica nada nuevo y queda activo el mensaje de ausencia del WhatsApp Business.

**Horas sugeridas** = hipótesis de trabajo (camino al trabajo, refrigerio y noche), no estadística. Desde el Día 4 se ajustan con las estadísticas de la página («Cuándo están conectados tus seguidores» en Meta Business Suite) `[VALIDAR]`.

**Responsables:** **Izumi** = publica en redes y portales · **AJI-WA** = persona de AJI que responde el WhatsApp `[VALIDAR]` · **AJI-Tienda** = personal de AJI para afiche y volanteo `[VALIDAR]` · **Teru** = filtro y jornadas · **Kuro** = corte de datos · **Shiro** = piezas gráficas.

| Día · fecha | Canal | Pieza | Hora sugerida | Responsable | KPI que se mira |
|---|---|---|---|---|---|
| **D0 · mar 08/12** (feriado) | Interno | Checklist 6.1 y 6.2: 4 datos bloqueantes, cuentas, WhatsApp Business (M1 de Teru como saludo + mensaje de ausencia), enlaces wa.me, cuentas de empresa en portales, lista de grupos (2.1), autorizaciones de imagen | Todo el día | Izumi + AJI | Checklist al 100 % |
| **D1 · mié 09/12** · ráfaga | Local y almacén | Grabación del kit de tomas (6.3) para los 3 reels | 08:00–10:00 (antes de la hora punta) `[VALIDAR]` | Izumi + AJI-Tienda | Tomas completas |
| D1 | WhatsApp | Estado E1 (desde el 966 y celulares voluntarios) | 07:30 | AJI-WA | Respuestas AJI-WA |
| D1 | Facebook + Instagram | **P1 estrella** + comentario fijado (4.11) | 12:30 | Izumi | Alcance, clics, AJI-FB / AJI-IG |
| D1 | Computrabajo, Bumeran, Indeed | **4 avisos** (4.8) | 13:00 | Izumi | Postulaciones en portal + AJI-PORTAL |
| D1 | Puerta del local y almacén + Google | **Afiche A3** (4.9) + **Novedad de Google** (4.10) | Apertura del local | AJI-Tienda / Izumi | AJI-QR, AJI-GM |
| D1 | Grupos de Facebook (lote 1: 3–5 grupos) | P1-G | 19:30 | Izumi | AJI-FB |
| **D2 · jue 10/12** · ráfaga | Instagram + Facebook | **P2 carrusel «Abre la caja»** | 12:30 | Izumi | Guardados, compartidos, AJI-IG |
| D2 | WhatsApp (contactos de AJI) | **Difusión D1** + volante digital | 09:00 | AJI-WA | AJI-WA |
| D2 | TikTok + Reels (IG y FB) | **Reel 1 «Por cajón, por docena… y por talento»** | 19:00 | Izumi | Retención a 3 s, AJI-TT |
| D2 | Grupos (lote 2) | P1-G | 20:00 | Izumi | AJI-FB |
| **D3 · vie 11/12** · ráfaga | WhatsApp (trabajadores) | **Difusión D2 referidos** + volante digital | 08:00 (antes de iniciar labores) | Gerencia AJI / AJI-WA | REFERIDO |
| D3 | Zona comercial cercana | **Volanteo** con volante A5 | 10:00–13:00 | AJI-Tienda | AJI-QR |
| D3 | Facebook + Instagram | **P3 Almacén** | 12:30 | Izumi | AJI-FB / AJI-IG, calificados de almacén |
| D3 | WhatsApp | Estado E2 | 18:00 | AJI-WA | AJI-WA |
| D3 | Meta Ads (opcional) | Activar **A1 y A2** | 09:00 | Izumi | CPP, costo por calificado |
| **D4 · sáb 12/12** | TikTok + Reels | **Reel 2 «¿Qué llegó hoy?»** | 19:00 | Izumi | Retención, AJI-TT |
| D4 | WhatsApp | Estado E3 | 12:00 | AJI-WA | AJI-WA |
| D4 | Interno | Control: ¿todos los mensajes respondidos en 24 h o menos? | 17:00 | AJI-WA + Teru | Tiempo de respuesta |
| **D5 · dom 13/12** | — | Sin publicaciones. Mensaje de ausencia activo | — | — | — |
| **D6 · lun 14/12** | Facebook + Instagram | **P4 Ventas y Mostrador** | 12:30 | Izumi | Calificados de ventas |
| D6 | Grupos (lote 3: grupos nuevos) | P1-G | 19:30 | Izumi | AJI-FB |
| D6 | WhatsApp | Estado E4 | 07:30 | AJI-WA | AJI-WA |
| **D7 · mar 15/12** · corte | Interno | **Corte de medio camino** con el registro: calificados por canal y por puesto, tasa de calificados, tiempo de respuesta, motivos de descarte. Decidir: qué puesto reforzar, qué canal apagar, si se activa o se sube la pauta, qué gancho de reel repetir | 10:00 | Kuro + Teru + Izumi | Todos (fijar metas de CPP y tasa) |
| **D8 · mié 16/12** | TikTok + Reels | **Reel 3 «Lo que más nos preguntan»** | 19:00 | Izumi | Comentarios, AJI-TT |
| D8 | Facebook + Instagram | **P5 Preguntas frecuentes** | 12:30 | Izumi | AJI-FB / AJI-IG |
| D8 | Meta Ads | Ajuste según corte: pasar presupuesto al anuncio con menor costo por calificado; activar **A3** si el puesto rezagado es Almacén | 09:00 | Izumi | Costo por calificado |
| **D9 · jue 17/12** · repost | Portales | Renovar o republicar los avisos del puesto con menos postulantes (según lo que permita la cuenta gratuita de cada portal) | 09:00 | Izumi | AJI-PORTAL |
| D9 | Grupos (lote 4: **repost** en los grupos del lote 1, si las reglas lo permiten) | P1-G con imagen del carrusel | 19:30 | Izumi | AJI-FB |
| D9 | WhatsApp | Estado E5 | 18:00 | AJI-WA | AJI-WA |
| **D10 · vie 18/12** | Zona comercial | **Segunda ronda de volanteo** (otra calle o galería) | 10:00–13:00 | AJI-Tienda | AJI-QR |
| D10 | Instagram + Facebook (historias) | **Repost** del reel con mejor retención como historia + sticker de enlace (H3 del brief) | 12:30 | Izumi | Clics al enlace |
| **D11 · sáb 19/12** | TikTok + Reels | **Repost**: el reel con mejor retención, con el gancho alternativo que no se usó (brief v2, 3.5) | 19:00 | Izumi | Retención a 3 s (comparar con D2) |
| **D12 · dom 20/12** | — | Sin publicaciones | — | — | — |
| **D13 · lun 21/12** · recordatorio de cierre | Facebook + Instagram | **P6 «Cerramos mañana»** (solo si la fecha límite es real) | 12:30 | Izumi | Pico de respuestas |
| D13 | WhatsApp | **Estado E6** + reenviar D1 abreviada a contactos | 07:30 | AJI-WA | AJI-WA |
| D13 | Grupos (lote 5) | P6 adaptado | 19:30 | Izumi | AJI-FB |
| **D14 · mar 22/12** · cierre | Todas | 18:00: pausar pauta; cerrar avisos en portales; editar el comentario fijado a «Convocatoria cerrada»; retirar afiche (o cambiarlo por «Gracias, convocatoria cerrada») | 18:00 | Izumi + AJI-Tienda | — |
| D14 | Interno | Informe de cierre: embudo por canal y puesto, costo, aprendizajes, piezas que mejor funcionaron | Después del cierre | Kuro + Izumi + Neko | Todos |

> **En paralelo todos los días (Teru, proceso v2):** responder en 24 h o menos (M1–M2), citar a los que pasan (M3), recordatorio (M4), y **mensaje final a todos** (M6–M9). Un WhatsApp sin respuesta daña la marca en los mismos grupos donde se difunde el aviso.

---

## 4. Piezas listas para copiar

> **Antes de copiar:** reemplazar `S/ ___`, `[hora]`, `[distrito]`, `[dirección]` y `[fecha límite]`. **Si alguno sigue vacío, la pieza no sale.** «Largo» = caracteres con espacios del bloque tal como está (con marcadores; al reemplazarlos cambia un poco). Algunas redes cuentan cada emoji como 2 caracteres. Emojis: máximo 3 por pieza (guía de tono del brief v2).
>
> **Hashtags:** máximo 5 por post, en español y locales. `#Empleo[Distrito]` y `#Trabajo[Distrito]` se escriben sin espacios ni tildes con el distrito real (p. ej., si fuera La Victoria: `#EmpleoLaVictoria`) `[VALIDAR distrito]`.

### 4.1 Seis posts para Facebook e Instagram (imagen 4:5, 1080 × 1350 px)

**P1 · Lanzamiento — post estrella «Etiqueta de despacho»** (imagen: pieza estrella del brief v2, 3.2). Código: AJI-FB en Facebook, AJI-IG en Instagram.
```text
📦 Vendemos por cajón y por docena… y contratamos por talento.

En Importaciones China AJI buscamos:
• ALMACÉN (por cajón): auxiliar de almacén y encargado(a) de almacén
• VENTAS (por docena): asesor(a) de ventas mayorista
• MOSTRADOR (por unidad): vendedor(a) de mostrador

💰 Sueldo por encima del mercado: S/ ___
Lunes a sábado, de [hora] a [hora] · Local en [distrito]

👉 Haz tu pedido… de trabajo: escribe AJI-FB al WhatsApp 966 378 988
¿Conoces a alguien que busca chamba? Etiquétalo.

#EmpleoLima #TrabajoLima #Empleo[Distrito] #ChambaLima #ImportacionesChinaAJI
```
*Largo: 567 caracteres con espacios.* En Instagram cambiar «AJI-FB» por «AJI-IG» y «escribe… al WhatsApp» por «toca el enlace de la bio o escribe AJI-IG al WhatsApp 966 378 988».

**P1-G · Versión para grupos de empleo** (más corta; los grupos premian lo directo). Imagen: la misma de P1.
```text
SE BUSCA PERSONAL – Importaciones China AJI ([distrito])
• Auxiliar de almacén
• Encargado(a) de almacén
• Asesor(a) de ventas mayorista
• Vendedor(a) de mostrador
Sueldo por encima del mercado: S/ ___
Lunes a sábado, de [hora] a [hora]
Postula por WhatsApp: 966 378 988 (escribe AJI-FB)
https://wa.me/51966378988?text=AJI-FB
```
*Largo: 325 caracteres con espacios.*

**P2 · Carrusel «Abre la caja» (5 láminas del brief v2, 3.3)**
```text
¿Qué llegó en esta caja? 📦 Desliza y ábrela.

Adentro hay 4 puestos en Importaciones China AJI:
1) Auxiliar de almacén: recibes, cuentas, ubicas y despachas mercadería.
2) Encargado(a) de almacén: lideras al equipo y controlas el inventario.
3) Asesor(a) de ventas mayorista: atiendes a negocios que compran por cajón y docena.
4) Vendedor(a) de mostrador: atiendes a quien compra por unidad.

Sueldo por encima del mercado: S/ ___ · Lunes a sábado · [distrito]
👉 Escribe AJI-IG al WhatsApp 966 378 988

#EmpleoLima #TrabajoLima #Empleo[Distrito] #TrabajoAlmacen #TrabajoVentas
```
*Largo: 577 caracteres con espacios.*

**P3 · Almacén «Por cajón → Almacén»** (imagen: foto real del pasillo de almacén con estantería, persona con EPP revisando una etiqueta; sello «POR TALENTO»).
```text
POR CAJÓN → ALMACÉN 📦

Si eres de los que cuentan dos veces antes de despachar, te buscamos.

Auxiliar de almacén: recibes mercadería, cuentas, ubicas, armas pedidos por cajón, docena o unidad y despachas.
Encargado(a) de almacén: lideras al equipo, controlas el inventario y coordinas los despachos con Ventas.

Con EPP y capacitación en seguridad [VALIDAR].
Sueldo por encima del mercado: S/ ___ · Lunes a sábado · [distrito]

👉 Escribe AJI-FB y el puesto al WhatsApp 966 378 988

#EmpleoLima #TrabajoAlmacen #Empleo[Distrito] #TrabajoLima
```
*Largo: 541 caracteres con espacios.*

**P4 · Ventas y Mostrador «Aquí contamos por docena… y contamos contigo»** (imagen: mostrador con un pedido por docenas atado y una bolsa por unidad).
```text
Aquí contamos por docena… y contamos contigo.

¿Lo tuyo es vender? En Importaciones China AJI tenemos dos caminos:
• Por docena → Asesor(a) de ventas mayorista: atiendes a bodegas, bazares y negocios que compran por cajón y docena.
• Por unidad → Vendedor(a) de mostrador: atiendes en tienda, orientas y cobras.

Sueldo por encima del mercado: S/ ___ [+ comisión: VALIDAR]
Lunes a sábado, de [hora] a [hora] · [distrito]
¿Sabes chino? Suma. ¿No sabes? No es requisito. [VALIDAR]

👉 Escribe AJI-FB y el puesto al WhatsApp 966 378 988

#EmpleoLima #TrabajoVentas #Empleo[Distrito] #ChambaLima
```
*Largo: 590 caracteres con espacios.*

**P5 · Preguntas frecuentes** (imagen: ticket térmico largo con las 4 preguntas y respuestas en monoespaciada).
```text
Lo que más nos preguntan sobre la convocatoria 👇

¿Cuánto pagan? Sueldo por encima del mercado: S/ ___ según el puesto.
¿Qué días? De lunes a sábado, de [hora] a [hora].
¿Dónde? En [distrito], [referencia].
¿Hay que saber chino? Suma, pero no es requisito. [VALIDAR]
¿Piden CV? No es obligatorio. Si tienes, tráelo a la evaluación.
¿Cobran por postular? No. Postular y la evaluación son gratis. [VALIDAR]

¿Más dudas? Escríbenos AJI-FB al WhatsApp 966 378 988 y te respondemos de lunes a sábado.

#EmpleoLima #TrabajoLima #Empleo[Distrito]
```
*Largo: 539 caracteres con espacios.*

**P6 · Recordatorio de cierre** (solo si la fecha límite es real; imagen: post estrella con sello rojo «ÚLTIMO DESPACHO: [fecha]»).
```text
ÚLTIMO DESPACHO 📦 La convocatoria cierra el [fecha límite].

Todavía puedes postular en Importaciones China AJI:
• Almacén: auxiliar y encargado(a)
• Ventas: asesor(a) mayorista y vendedor(a) de mostrador

Sueldo por encima del mercado: S/ ___ · Lunes a sábado · [distrito]
👉 Escribe AJI-FB al WhatsApp 966 378 988 antes del cierre.

#EmpleoLima #TrabajoLima #Empleo[Distrito]
```
*Largo: 376 caracteres con espacios.*

### 4.2 Tres guiones de reel / TikTok (30 s, 9:16, 1080 × 1920 px)

**Reglas comunes de grabación con celular (las tres piezas):**
- **Celular en vertical**, cámara trasera, **1080p a 30 fps** (no 4K: pesa más y no se nota en redes). Limpiar el lente con un paño antes de cada toma.
- **Luz:** grabar de día, con la puerta del almacén abierta o bajo los fluorescentes encendidos; **nunca contra la puerta** (contraluz). Si la luz es pobre, acercar la acción a la puerta o usar la linterna de un segundo celular rebotada en una cartulina blanca.
- **Estabilidad:** apoyar el celular sobre una caja o usar un trípode con pinza para celular `[VALIDAR si hay; si no, apoyar en cajas]`. Para el **cenital** (vista desde arriba): celular en un palo de selfi sujeto con cinta a un estante bajo, mirando a la mesa. **Nadie se sube a estantes ni escaleras para grabar.**
- **Encuadre:** dejar libre el 15 % de arriba y el 15 % de abajo (ahí van la interfaz de la red y los subtítulos). Lo importante, al centro.
- **Voz:** se graba **aparte**, en un lugar silencioso (oficina o auto), celular a un palmo de la boca, con la app de grabadora. El sonido ambiente del almacén se deja bajo.
- **Edición:** CapCut o el editor nativo de Instagram/TikTok `[VALIDAR herramienta]`; subtítulos siempre activos; firma sonora del brief v2 (cinta «rrrip» + sello «tac») de bibliotecas libres de derechos o del catálogo comercial de la red.
- **Permisos (Ley N.° 29733):** solo aparecen trabajadores que **firmaron la autorización de uso de imagen** `[VALIDAR formato con Hisaki]`; si alguien no quiere salir, se graban solo sus manos o se le deja fuera de cuadro. **No grabar clientes** reconocibles (grabar antes de abrir o de espaldas), ni pantallas, facturas, guías con precios o nombres de proveedores, ni etiquetas de marcas de terceros en primer plano. En almacén, **todos con EPP** y en postura segura de carga (R. M. N.° 375-2008-TR). Nada de cargar cajas pesadas «para la cámara».
- **Subir de forma nativa** en cada red (no compartir el link de TikTok en Instagram). En TikTok y Reels, la descripción lleva el código de esa red.

#### Reel 1 · «Por cajón, por docena… y por talento» (concepto C, campaña principal) — código AJI-TT

| Tiempo | Plano | Acción | Texto en pantalla | Voz | Audio |
|---|---|---|---|---|---|
| 0–3 s | Cenital fijo sobre la mesa de despacho | Una mano deja caer una caja kraft con cinta roja AJI | **POR CAJÓN…** | «Por cajón…» | Golpe seco de caja |
| 3–6 s | Mismo cenital | Al lado cae un paquete de doce unidades atado | **…POR DOCENA…** | «…por docena…» | Segundo golpe |
| 6–9 s | Mismo cenital, el celular se acerca con la mano | Un sello de goma estampa en rojo «POR TALENTO» sobre la caja | **…Y POR TALENTO.** | «…y por talento. Así contratamos en Importaciones China AJI.» | «Tac» del sello + entra la base rítmica |
| 9–15 s | Plano general del pasillo, cámara en mano a la altura del pecho, caminando detrás de la transpaleta | Equipo con EPP recibe, cuenta y ubica cajas en estantería | **POR CAJÓN → ALMACÉN** · Auxiliar · Encargado(a) | «¿Lo tuyo es el orden? Te esperamos en almacén.» | Base rítmica |
| 15–21 s | Plano medio del mostrador (sin clientes reconocibles) + detalle de un pedido | Asesor(a) revisa un pedido por docenas; en mostrador se entrega una bolsa | **POR DOCENA → VENTAS MAYORISTA · POR UNIDAD → MOSTRADOR** | «¿Lo tuyo es vender? Mayorista o mostrador.» | Base rítmica |
| 21–25 s | Detalle: ticket impreso o etiqueta en la mano | Se muestra el ticket con los datos | **S/ ___ · LUNES A SÁBADO · [DISTRITO]** | «Sueldo por encima del mercado, de lunes a sábado.» | Impresión del ticket |
| 25–30 s | Cenital, vuelve la mesa del inicio | Una mano pega la etiqueta «DESTINO: TÚ» y deja el celular con el chat de WhatsApp abierto | **ESCRIBE AJI-TT AL 966 378 988** | «Haz tu pedido… de trabajo. Escríbenos hoy.» | «Rrrip» + «tac» (firma sonora) |

**Cómo grabarlo:** tomas 0–9 s y 25–30 s en una sola sesión de cenital (no mover la mesa ni el celular entre tomas; así el regreso al inicio calza). Si no hay ticketera, imprimir el «ticket» en una tira de papel blanco (Shiro lo entrega en PDF) o usar la etiqueta de despacho impresa. Duración de rodaje estimada: 60–90 min.

Descripción para TikTok / Reels:
```text
Por cajón, por docena… y por talento 📦 Buscamos Almacén y Ventas en Importaciones China AJI. Sueldo por encima del mercado: S/ ___. Lunes a sábado, en [distrito]. Escribe AJI-TT al WhatsApp 966 378 988. #trabajoenlima #empleolima #chamba #almacen #ventas
```
*Largo: 254 caracteres con espacios.*

#### Reel 2 · «¿Qué llegó hoy?» (unboxing, foco Almacén) — código AJI-TT

| Tiempo | Plano | Acción | Texto en pantalla | Voz | Audio |
|---|---|---|---|---|---|
| 0–3 s | Primerísimo plano, celular apoyado en una caja al lado | Un cúter corta la cinta roja de una caja kraft (filo hacia afuera, mano con guante) | **¿QUÉ LLEGÓ HOY AL ALMACÉN?** | «¿Qué llegó hoy al almacén?» | «Rrrip» de corte |
| 3–7 s | Cenital | Se abren las solapas: adentro, una etiqueta impresa «1 PUESTO DE TRABAJO» | **LLEGÓ… UN PUESTO DE TRABAJO** | «Llegó… un puesto de trabajo.» | Golpe suave + entra base |
| 7–13 s | Plano medio, cámara fija sobre caja a la altura de la cintura | Auxiliar con EPP recibe cajas y las cuenta contra una hoja (hoja sin precios ni proveedores visibles) | **AUXILIAR DE ALMACÉN: RECIBES, CUENTAS, UBICAS, DESPACHAS** | «Si eres de los que cuentan dos veces antes de despachar…» | Base |
| 13–19 s | Plano general del pasillo, desde el fondo hacia la puerta (luz de frente a las personas, no detrás) | Encargado(a) revisa estantería y da una indicación al equipo | **ENCARGADO(A): LIDERAS AL EQUIPO Y EL INVENTARIO** | «…o si sabes ordenar un almacén entero, te buscamos.» | Base |
| 19–24 s | Detalle de manos | Manos arman un pedido: un cajón, una docena, una unidad; pegan la etiqueta | **CON EPP Y CAPACITACIÓN EN SEGURIDAD [VALIDAR]** | «Sueldo por encima del mercado, de lunes a sábado.» | Base |
| 24–30 s | Cenital | La caja se cierra con cinta roja; sobre ella, la etiqueta «DESTINO: TÚ» y el número | **S/ ___ · [DISTRITO] · ESCRIBE AJI-TT AL 966 378 988** | «Este pedido es para ti. Escríbenos.» | «Rrrip» + «tac» |

**Cómo grabarlo:** el corte de cinta se graba 2–3 veces con cajas vacías preparadas (no cortar mercadería real). Guante en la mano del cúter y filo siempre hacia afuera del cuerpo. Las tomas 7–19 s se graban mientras el equipo trabaja de verdad, sin forzar carga. Rodaje estimado: 45–60 min.

Descripción:
```text
¿Qué llegó hoy al almacén? Un puesto de trabajo 📦 Auxiliar y encargado(a) de almacén en Importaciones China AJI. Sueldo por encima del mercado: S/ ___. Lunes a sábado, en [distrito]. Escribe AJI-TT al WhatsApp 966 378 988. #trabajoenlima #almacen #empleolima #chamba
```
*Largo: 266 caracteres con espacios.*

#### Reel 3 · «Lo que más nos preguntan» (respuestas con datos, foco Ventas y Mostrador) — código AJI-TT

| Tiempo | Plano | Acción | Texto en pantalla | Voz | Audio |
|---|---|---|---|---|---|
| 0–3 s | Plano detalle de un celular sobre el mostrador; llegan notificaciones de WhatsApp | Una mano toma el celular | **LO QUE MÁS NOS PREGUNTAN 👇** | «Esto es lo que más nos preguntan por la convocatoria.» | Sonido de notificación × 3 |
| 3–9 s | Plano medio del mostrador | Una mano pone sobre el mostrador una tarjeta (cartulina blanca) con la pregunta 1 y la da vuelta: respuesta | **¿CUÁNTO PAGAN? → S/ ___, POR ENCIMA DEL MERCADO** | «¿Cuánto pagan? Sueldo por encima del mercado: ___ soles.» | Base + «tac» al voltear |
| 9–15 s | Mismo plano | Tarjeta 2 | **¿QUÉ DÍAS? → LUNES A SÁBADO, [HORA] A [HORA]** | «¿Qué días? De lunes a sábado.» | «Tac» |
| 15–21 s | Mismo plano | Tarjeta 3 | **¿HAY QUE SABER CHINO? → SUMA, PERO NO ES REQUISITO [VALIDAR]** | «¿Hay que saber chino? Suma, pero no es requisito.» | «Tac» |
| 21–25 s | Mismo plano | Tarjeta 4 | **¿DÓNDE? → [DISTRITO], [REFERENCIA]** | «¿Dónde? Aquí, en [distrito].» | «Tac» |
| 25–30 s | Plano de la puerta del local con el afiche pegado | Una mano señala el QR del afiche | **VENTAS · MOSTRADOR · ALMACÉN · ESCRIBE AJI-TT AL 966 378 988** | «¿Otra pregunta? Escríbenos al WhatsApp.» | «Rrrip» + «tac» |

**Cómo grabarlo:** es el más fácil: celular fijo en trípode o apoyado en cajas frente al mostrador, **antes de abrir al público**. Las tarjetas se escriben con plumón grueso negro en cartulina blanca (o se imprimen; Shiro puede entregar las 4 tarjetas en A5). El texto de pantalla repite lo de la tarjeta por si la tarjeta no se lee bien. Rodaje estimado: 30 min. **Si la gerencia no confirma «no es requisito» para el chino, se cambia la tarjeta 3 por «¿PIDEN CV? → NO ES OBLIGATORIO».**

Descripción:
```text
Lo que más nos preguntan 👇 Sueldo por encima del mercado (S/ ___), lunes a sábado, en [distrito]. Buscamos asesor(a) de ventas mayorista, vendedor(a) de mostrador y personal de almacén. Escribe AJI-TT al WhatsApp 966 378 988. #trabajoenlima #empleolima #ventas #chamba
```
*Largo: 268 caracteres con espacios.*

### 4.3 Seis estados de WhatsApp (imagen o video 9:16, texto corto encima)

> Se publican desde el 966 378 988 y, si aceptan, desde los celulares de trabajadores y familiares de la gerencia. El estado dura 24 horas. Texto grande, centrado, con fondo de la pieza de Shiro. Los enlaces de los estados se pueden tocar.

**E1 · Lanzamiento** (imagen: post estrella)
```text
📦 ¡Estamos contratando!
Almacén y Ventas en Importaciones China AJI
Sueldo por encima del mercado
Escríbeme AJI-WA 👉 wa.me/51966378988?text=AJI-WA
```
*Largo: 146 caracteres con espacios.*

**E2 · Almacén** (imagen: foto del pasillo de almacén)
```text
POR CAJÓN → ALMACÉN
Auxiliar y encargado(a) de almacén
Lunes a sábado · [distrito]
Escribe AJI-WA al 966 378 988
```
*Largo: 112 caracteres con espacios.*

**E3 · Ventas** (imagen: mostrador)
```text
POR DOCENA → VENTAS
Asesor(a) mayorista y vendedor(a) de mostrador
Sueldo por encima del mercado: S/ ___
Escribe AJI-WA al 966 378 988
```
*Largo: 134 caracteres con espacios.*

**E4 · Dato duro** (imagen: ticket térmico)
```text
S/ ___ · Lunes a sábado · [hora] a [hora] · [distrito]
4 puestos en Importaciones China AJI
¿Te animas? Escribe AJI-WA al 966 378 988
```
*Largo: 133 caracteres con espacios.*

**E5 · Pásalo** (imagen: volante digital A5)
```text
¿Conoces a alguien que busca chamba?
Reenvíale este estado 🙌
Importaciones China AJI contrata: Almacén y Ventas
WhatsApp 966 378 988
```
*Largo: 132 caracteres con espacios.*

**E6 · Cierre** (imagen: sello «ÚLTIMO DESPACHO»)
```text
ÚLTIMO DESPACHO: cerramos el [fecha límite]
Almacén y Ventas · Sueldo por encima del mercado
Escribe AJI-WA al 966 378 988 hoy
```
*Largo: 126 caracteres con espacios.*

### 4.4 Dos mensajes de difusión de WhatsApp

**D1 · A la red de contactos de AJI** (clientes, proveedores, conocidos; enviar con el volante digital A5). Por lista de difusión: solo llega a quien tiene guardado el 966 378 988.
```text
Hola, te saluda Importaciones China AJI 📦
Estamos contratando y queremos pedirte un favor: si conoces a alguien que busca trabajo, compártele este mensaje.

Buscamos:
• Almacén: auxiliar y encargado(a) de almacén
• Ventas: asesor(a) de ventas mayorista y vendedor(a) de mostrador

Sueldo por encima del mercado: S/ ___
Lunes a sábado, de [hora] a [hora] · [distrito]

Para postular, que escriba AJI-WA y el puesto al WhatsApp 966 378 988.
¡Gracias por ayudarnos a encontrar talento!
```
*Largo: 482 caracteres con espacios.*

**D2 · Referidos (a los trabajadores actuales)** — lo envía la gerencia o el jefe directo, por el grupo interno o uno por uno.
```text
Hola, equipo 👋
Estamos buscando nuevos compañeros para Almacén (auxiliar y encargado/a) y Ventas (asesor/a mayorista y mostrador).

Ustedes conocen mejor que nadie cómo es el trabajo aquí. Si tienen un familiar, amigo o vecino que sea responsable y busque trabajo, compártanle el volante.

Que escriba REFERIDO, el puesto y el nombre de quien lo recomienda al WhatsApp 966 378 988.
Todos pasan por la misma evaluación. [Si AJI aprueba un reconocimiento por referido, se agrega aquí: VALIDAR]
¡Gracias!
```
*Largo: 501 caracteres con espacios.*

> **Referidos sin bono:** no se ofrece dinero, regalo ni día libre mientras la gerencia no lo apruebe por escrito y defina la regla (por ejemplo, si se paga cuando el referido cumple un tiempo en el puesto) `[VALIDAR]`. «Todos pasan por la misma evaluación» protege la igualdad del proceso de Teru. El nombre de quien recomienda se usa solo para el registro y no se publica (Ley N.° 29733).

### 4.5 a 4.8 Avisos para portales (Computrabajo, Bumeran, Indeed)

**Verificación en la web (07/12/2026):**
- **Computrabajo Perú** (pe.computrabajo.com) existe y en sus páginas invita a las empresas a «publica ofertas gratis». Fuente: [pe.computrabajo.com](https://pe.computrabajo.com/trabajo-de-rr-hh-en-huanuco). El alcance del plan gratuito y sus límites no se pudieron confirmar en la página oficial de empresas `[verificar al crear la cuenta]`.
- **Bumeran Perú** (bumeran.com.pe) existe; su ficha oficial indica que la publicación para empresas tiene «opciones gratuitas y planes destacados». Fuente: [bumeran.com.pe/llms.txt](https://www.bumeran.com.pe/llms.txt). Los límites del aviso gratuito en Perú no están publicados en esa ficha `[verificar al publicar]`.
- **Indeed Perú** (pe.indeed.com) permite empezar con una **publicación de empleo gratuita**; el registro de la cuenta es gratuito, la mayoría de las publicaciones se revisan y se activan en 24 a 48 horas, y hay ofertas patrocinadas de pago opcional. Fuente: [pe.indeed.com/hire](https://pe.indeed.com/hire?co=PE&hl=es) y [pe.indeed.com/reclutamiento](https://pe.indeed.com/reclutamiento/cs?hl=es&co=PE). Por la revisión previa, **Indeed se publica en el D0 o D1 temprano**.
- Nota: las páginas para empresas de los tres portales no se pudieron abrir directamente desde esta sesión (restricción de red); la verificación se hizo con los resultados de búsqueda. Precios y límites se confirman al crear la cuenta.

**Cómo publicar (los tres, mismo procedimiento):**
1. Crear la cuenta de empresa con el nombre **Importaciones China AJI** y, si el portal lo pide, la razón social y el RUC `[VALIDAR]`. Subir el logo (formato en sección 7.1).
2. Un aviso **por puesto** (4 avisos por portal). Título con el distrito: los portales filtran por ubicación.
3. **Campos estructurados:** ubicación = distrito del local; jornada = tiempo completo, lunes a sábado; salario = el monto confirmado (si el portal permite mostrarlo, **mostrarlo**: es el gancho). **Tipo de contrato:** elegir la opción que coincida con la modalidad que defina Legal; **nunca** «planilla», «plazo indeterminado» ni «con beneficios de ley» `[REVISIÓN LEGAL]`.
4. Si el portal permite **preguntas de filtro**, usar C1 y C2 de Teru (horario y llegada al local) `[verificar si la cuenta gratuita lo permite]`.
5. Quien postula por el portal no tiene que escribir al WhatsApp, pero se le invita (código AJI-PORTAL) para entrar al mismo filtro de Teru. Las postulaciones del portal se pasan al registro con canal AJI-PORTAL.

**Títulos:**
- Auxiliar de almacén – Importadora – [Distrito]
- Encargado(a) de almacén – Importadora – [Distrito]
- Asesor(a) de ventas mayorista – Importadora – [Distrito]
- Vendedor(a) de mostrador – Importadora – [Distrito]

#### 4.5 Aviso: Auxiliar de almacén
```text
En Importaciones China AJI vendemos por cajón, por docena y por unidad… y contratamos por talento.

Somos una importadora de productos con venta mayorista y minorista en [distrito]. Buscamos AUXILIAR DE ALMACÉN.

¿Qué harás?
• Recibir y descargar mercadería, verificando cantidades contra la guía.
• Ubicar los productos en su lugar asignado.
• Armar pedidos por cajón, docena o unidad y verificar el conteo.
• Embalar, rotular y cargar pedidos para despacho.
• Participar en inventarios y mantener el almacén ordenado y seguro.

¿Qué buscamos?
• Secundaria completa [VALIDAR].
• Exactitud para contar, sumar y multiplicar (docenas, cajones).
• Compromiso con las normas de seguridad y el uso de EPP.
• Deseable: experiencia en almacén o despacho; manejo de transpaleta.
La aptitud para tareas de manipulación de carga se confirma con el examen médico ocupacional.

¿Qué ofrecemos?
• Sueldo por encima del mercado: S/ ___.
• Horario: lunes a sábado, de [hora] a [hora].
• EPP y capacitación en seguridad [VALIDAR].
• Lugar de trabajo: [distrito].

Postula por este portal o escribe AJI-PORTAL y el puesto al WhatsApp 966 378 988.
Fecha límite: [fecha límite].

Todas las personas que cumplan el perfil pueden postular, sin distinción de edad, sexo, origen, estado civil, discapacidad u otra condición.
```
*Largo: 1301 caracteres con espacios.*

#### 4.6 Aviso: Encargado(a) de almacén
```text
En Importaciones China AJI vendemos por cajón, por docena y por unidad… y contratamos por talento.

Somos una importadora de productos con venta mayorista y minorista en [distrito]. Buscamos ENCARGADO(A) DE ALMACÉN para liderar al equipo de auxiliares.

¿Qué harás?
• Planificar y supervisar la recepción de contenedores y mercadería, validando cantidades contra los documentos.
• Mantener el sistema de ubicaciones y el rotulado por código.
• Controlar el inventario (kárdex o sistema) y programar conteos cíclicos.
• Priorizar y supervisar el armado y despacho de pedidos en coordinación con Ventas.
• Organizar y capacitar al equipo de auxiliares.
• Velar por la seguridad del almacén: EPP, orden, apilamiento seguro y reporte de incidentes.

¿Qué buscamos?
• Secundaria completa [VALIDAR].
• Experiencia en almacén de [___] años, de los cuales [___] en coordinación o supervisión [VALIDAR].
• Manejo de control de inventarios (kárdex, conteos, ingresos y salidas).
• Excel básico-intermedio (tablas, filtros, sumas).
• Deseable: estudios en logística o administración; experiencia con mercadería importada y recepción de contenedores; idioma chino (suma, no es requisito) [VALIDAR].
La aptitud para el puesto se confirma con el examen médico ocupacional.

¿Qué ofrecemos?
• Sueldo por encima del mercado: S/ ___.
• Horario: lunes a sábado, de [hora] a [hora].
• Lugar de trabajo: [distrito].

Postula por este portal o escribe AJI-PORTAL y el puesto al WhatsApp 966 378 988.
Fecha límite: [fecha límite].

Todas las personas que cumplan el perfil pueden postular, sin distinción de edad, sexo, origen, estado civil, discapacidad u otra condición.
```
*Largo: 1650 caracteres con espacios.*

#### 4.7 Aviso: Asesor(a) de ventas mayorista
```text
En Importaciones China AJI vendemos por cajón, por docena y por unidad… y contratamos por talento.

Somos una importadora de productos con venta mayorista y minorista en [distrito]. Buscamos ASESOR(A) DE VENTAS MAYORISTA.

¿Qué harás?
• Atender a negocios que compran por cajón y por docena, en tienda, por teléfono o por WhatsApp.
• Informar precios por volumen, presentaciones y stock disponible.
• Registrar pedidos con exactitud (código, cantidad, presentación y precio).
• Coordinar con almacén la disponibilidad y el despacho, y hacer seguimiento hasta la entrega.
• Mantener y ampliar la cartera de clientes e informarles de los productos nuevos de cada importación.

¿Qué buscamos?
• Secundaria completa [VALIDAR].
• Experiencia en ventas de [___] [VALIDAR] (mayorista, distribución, comercio o atención a negocios).
• Cálculo por docenas, cajones y descuentos.
• Manejo de celular y WhatsApp para atención comercial.
• Deseable: experiencia en venta mayorista de productos importados, cartera de clientes, Excel básico; idioma chino (suma, no es requisito) [VALIDAR].

¿Qué ofrecemos?
• Sueldo por encima del mercado: S/ ___ [+ comisión según ventas: VALIDAR regla].
• Horario: lunes a sábado, de [hora] a [hora].
• Lugar de trabajo: [distrito].

Postula por este portal o escribe AJI-PORTAL y el puesto al WhatsApp 966 378 988.
Fecha límite: [fecha límite].

Todas las personas que cumplan el perfil pueden postular, sin distinción de edad, sexo, origen, estado civil, discapacidad u otra condición.
```
*Largo: 1509 caracteres con espacios.*

#### 4.8 Aviso: Vendedor(a) de mostrador
```text
En Importaciones China AJI vendemos por cajón, por docena y por unidad… y contratamos por talento.

Somos una importadora de productos con venta mayorista y minorista en [distrito]. Buscamos VENDEDOR(A) DE MOSTRADOR.

¿Qué harás?
• Recibir y orientar a los clientes que compran por unidad: ubicar productos y explicar su uso y precio.
• Ofrecer alternativas y productos complementarios; derivar a ventas mayorista a quien compra por volumen.
• Registrar ventas y cobrar en efectivo o medios electrónicos [VALIDAR si maneja caja].
• Mantener la exhibición ordenada y con precios rotulados.
• Participar en el arqueo de caja y en los inventarios de tienda.

¿Qué buscamos?
• Secundaria completa [VALIDAR].
• Experiencia en atención al cliente o ventas en tienda de [___] [VALIDAR].
• Manejo de dinero y vuelto con exactitud.
• Deseable: experiencia en bazar o tienda de productos importados; manejo de caja o POS; idioma chino (suma, no es requisito) [VALIDAR].

¿Qué ofrecemos?
• Sueldo por encima del mercado: S/ ___.
• Horario: lunes a sábado, de [hora] a [hora].
• Lugar de trabajo: [distrito].

Postula por este portal o escribe AJI-PORTAL y el puesto al WhatsApp 966 378 988.
Fecha límite: [fecha límite].

Todas las personas que cumplan el perfil pueden postular, sin distinción de edad, sexo, origen, estado civil, discapacidad u otra condición.
```
*Largo: 1351 caracteres con espacios.*

### 4.9 Afiche de puerta (A3 vertical, 297 × 420 mm; versión A4 para vitrinas pequeñas)

Diseño: concepto A «¡Chamba YA!» si se elige para calle (cartulina amarilla con cinta roja en X) o la etiqueta de despacho de C. Texto **legible a 3 metros**: el titular ocupa al menos un cuarto de la altura. QR de **8 × 8 cm como mínimo** en A3 (regla práctica para escanear desde la vereda; probarlo con 3 celulares distintos antes de imprimir).
```text
SE BUSCA PERSONAL
ALMACÉN · VENTAS · MOSTRADOR
Sueldo por encima del mercado: S/ ___
Lunes a sábado, de [hora] a [hora]
Pregunta aquí o escribe al WhatsApp
966 378 988
[QR → wa.me/51966378988?text=AJI-QR]
Escanea y escribe AJI-QR
```
*Largo: 229 caracteres con espacios.*

> **Dónde se pega:** solo en la puerta, vitrina o cortina del **propio** local y del almacén, o en negocios vecinos que den permiso. **No** en postes, paredes ni mobiliario público: la mayoría de municipalidades de Lima regula o sanciona la publicidad exterior sin autorización `[VALIDAR ordenanza del distrito con Hisaki]`. Laminar o enmicar para que dure las 2 semanas. **Quien atiende en la puerta** debe saber responder lo básico (sueldo, horario, cómo postular) y anotar el código AJI-QR si alguien postula en persona.

### 4.10 Perfil de empresa en Google (Maps) — publicación «Novedad»

`[VALIDAR si AJI tiene perfil verificado y quién lo administra]`. Se publica desde el perfil de empresa (en Google Maps o en la búsqueda) con la foto del afiche de puerta. Botón: «Más información» o «Llamar», según lo que ofrezca el perfil `[verificar opciones disponibles]`.
```text
¡Estamos contratando! Importaciones China AJI busca auxiliar de almacén, encargado(a) de almacén, asesor(a) de ventas mayorista y vendedor(a) de mostrador. Sueldo por encima del mercado: S/ ___. Lunes a sábado, de [hora] a [hora]. Postula por WhatsApp al 966 378 988 (escribe AJI-GM) o acércate a nuestro local.
```
*Largo: 311 caracteres con espacios.*

> Revisar en el mismo paso que el perfil tenga **dirección, horario de atención y teléfono correctos**: el postulante que busca «Importaciones China AJI» llegará por ahí a la evaluación.

### 4.11 Comentario fijado (Facebook, Instagram y TikTok)

Se publica como primer comentario de cada post y reel y se fija («Fijar comentario»). En Facebook, el post P1 también se fija arriba en la página.
```text
📌 Para postular: escribe el código de este aviso y el puesto al WhatsApp 966 378 988 (lunes a sábado). Te respondemos en 24 horas o menos.
Sueldo por encima del mercado: S/ ___ · Lunes a sábado, de [hora] a [hora] · [distrito].
No cobramos nada por postular. [VALIDAR]
```
*Largo: 268 caracteres con espacios.*

### 4.12 Respuestas tipo a comentarios y objeciones frecuentes

> **Reglas:** responder en público **en las primeras horas** (un comentario sin respuesta se lee como «no contestan»), de «tú», corto, y llevar el detalle al WhatsApp. **Nunca** escribir datos personales de nadie en comentarios. **Nunca** mencionar beneficios de ley, CTS, gratificación, EsSalud ni planilla como algo que se ofrece. No borrar críticas: solo insultos, spam o datos personales. Estos textos son **consistentes con el proceso v2 de Teru**; si cambia la modalidad, se actualizan los dos documentos. «Largo» = caracteres con espacios de la respuesta, sin la nota interna entre paréntesis.

| # | Comentario o pregunta | Respuesta tipo (copiar) | Largo |
|---|---|---|---|
| R1 | «¿Cuánto pagan?» | ¡Hola! El sueldo es de S/ ___ para [puesto], por encima del mercado. Escríbenos al WhatsApp 966 378 988 y te contamos el detalle de cada puesto. | 144 |
| R2 | «¿Es planilla?» / «¿Tiene beneficios?» | Buena pregunta. Este puesto no es en planilla. En la entrevista te explicamos con detalle cómo es el pago y la forma de trabajo, para que decidas con toda la información. Escríbenos al 966 378 988. [VALIDAR texto con Izumi y Legal] | 231 |
| R3 | «¿Qué horario es?» / «¿Trabajan domingos?» | Es de lunes a sábado, de [hora] a [hora]. Los domingos no se trabaja [VALIDAR]. Si te acomoda, escríbenos al 966 378 988. | 121 |
| R4 | «¿Dónde queda?» | Estamos en [distrito], [referencia]. Te enviamos la ubicación exacta por WhatsApp: 966 378 988. | 95 |
| R5 | «¿Hay que saber chino?» | No es requisito. Si sabes, suma. [VALIDAR con la gerencia] | 58 |
| R6 | «¿Aceptan sin experiencia?» | Depende del puesto. Escríbenos al 966 378 988 con el puesto que te interesa y te enviamos unas preguntas cortas para ver si encaja contigo. | 139 |
| R7 | «¿Pueden postular mujeres a almacén?» / «¿Hay límite de edad?» | ¡Claro! Pueden postular todas las personas mayores de edad que cumplan el perfil, sin distinción de sexo ni edad. Escríbenos al 966 378 988. | 140 |
| R8 | «¿Piden CV?» | No es obligatorio. Si tienes CV, puedes traerlo el día de la evaluación. Para empezar, escríbenos al 966 378 988. | 113 |
| R9 | «Info por inbox» / «Info» | ¡Hola! Para darte toda la información, escríbenos al WhatsApp 966 378 988 con el código [AJI-FB / AJI-IG / AJI-TT] y el puesto. Te respondemos en 24 horas o menos. | 163 |
| R10 | «¿Es estafa?» / «¿Cobran?» | Somos Importaciones China AJI, una importadora con local en [distrito], [referencia]. No cobramos nada por postular ni por la evaluación, y la evaluación es en nuestro local. [VALIDAR] | 184 |
| R11 | Crítica o mala experiencia («allí tratan mal», «no pagan») | Hola, [nombre de usuario]. Lamentamos lo que cuentas. Queremos entender qué pasó: escríbenos al 966 378 988 para revisarlo. (Avisar a Izumi y a la gerencia ese mismo día; no discutir en público ni negar sin revisar.) | 123 |
| R12 | «¿Pagan puntual?» / «¿Cuándo pagan?» | La forma y la fecha de pago se explican en la entrevista, junto con todas las condiciones. Escríbenos al 966 378 988. (No responder «puntual» salvo que la gerencia lo confirme y lo pueda sostener.) | 117 |

---

## 5. Pauta pagada en Meta (opcional)

### 5.1 ¿Aplica la categoría especial «Empleo»?

- Según la documentación de Meta para desarrolladores, la declaración de **categoría especial de anuncios** (empleo, vivienda, crédito/servicios financieros) es **obligatoria** para anunciantes de EE. UU. o que segmentan a **EE. UU., Canadá o ciertas partes de Europa**. Fuente: [Meta for Developers — Special Ad Category](https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category) y [Normas de publicidad de Meta (Transparency Center)](https://transparency.meta.com/es-la/policies/ad-standards/unacceptable-content/discriminatory-practices/).
- Para anunciantes fuera de EE. UU. que segmentan fuera de esas zonas, Meta indicó que pueden elegir «Ninguna» u optar por las restricciones. Fuente: [Meta for Developers (blog, 2020)](https://developers.facebook.com/blog/post/2020/02/03/deadlines-approaching-special-ad-category/).
- **Conclusión para AJI (Lima):** la categoría **no es obligatoria**, pero la **política de prácticas discriminatorias de Meta aplica a todos los anuncios** (fuente: Transparency Center, enlace arriba) y la Ley N.° 26772 prohíbe la discriminación en ofertas de empleo. Por eso se aplican **de forma voluntaria** los mismos criterios: sin segmentar por sexo, sin franjas de edad (solo 18+), sin públicos similares basados en características personales.
- `[VALIDAR al crear la campaña]`: las reglas de Meta cambian; revisar en el Administrador de anuncios si al marcar el anuncio como empleo aparece alguna restricción nueva para Perú. Estas páginas se verificaron con resultados de búsqueda (no se pudieron abrir directamente desde esta sesión).

### 5.2 Configuración

| Elemento | Propuesta |
|---|---|
| **Objetivo** | Interacción → **Mensajes** → destino **WhatsApp** (anuncio de clic a WhatsApp). Requiere vincular el 966 378 988 a la página de Facebook `[VALIDAR que sea WhatsApp Business]` |
| **Mensaje prellenado** | «Hola, quiero postular. AJI-AD» (para que el registro lo cuente como pauta) |
| **Ubicación** | Radio alrededor de la dirección del local: **empezar con 5 km** `[VALIDAR distrito; es un supuesto de trabajo, se amplía si el alcance es bajo]`. Opción «personas que viven en esta ubicación o estuvieron recientemente». **Prohibido** excluir distritos por su nivel socioeconómico. |
| **Edad** | **18 a 65+** (todo el rango adulto). Sin franjas por edad |
| **Sexo** | Todos |
| **Idioma** | Español (sin restringir más) |
| **Intereses** (segmentación detallada, si se usa) | Búsqueda de empleo, ventas, comercio minorista, logística, almacén, emprendimiento/comercio `[verificar qué intereses existen hoy en el Administrador de anuncios]`. Recomendación: **probar también un conjunto sin intereses** (público amplio) y quedarse con el de menor costo por calificado en el corte del D7 |
| **Ubicaciones** | Automáticas (Feed, Stories, Reels de Facebook e Instagram) |
| **Horario** | Lunes a sábado. Pausar los domingos si no hay respuesta automática activa |
| **Duración** | D3 a D14 |

### 5.3 Tres variantes de anuncio

**A1 · Etiqueta de despacho** (imagen 4:5 del post estrella)
Texto principal:
```text
Vendemos por cajón y por docena… y contratamos por talento 📦 Buscamos Almacén y Ventas en [distrito]. Sueldo por encima del mercado: S/ ___. Lunes a sábado, de [hora] a [hora]. Escríbenos por WhatsApp y postula hoy.
```
*Largo: 215 caracteres con espacios.*
Título:
```text
Haz tu pedido… de trabajo
```
*Largo: 25 caracteres con espacios.* · Botón: **Enviar mensaje de WhatsApp**.

**A2 · Reel 1 (video 9:16)**
Texto principal:
```text
¿Lo tuyo es el orden o lo tuyo es vender? Importaciones China AJI contrata auxiliar y encargado(a) de almacén, asesor(a) de ventas mayorista y vendedor(a) de mostrador. Sueldo por encima del mercado: S/ ___. Lunes a sábado.
```
*Largo: 223 caracteres con espacios.*
Título:
```text
4 puestos en [distrito]
```
*Largo: 23 caracteres con espacios.* · Botón: **Enviar mensaje de WhatsApp**.

**A3 · Refuerzo por puesto** (imagen 4:5 de P3 o P4; se usa con el puesto rezagado en el corte del D7). Ejemplo Almacén:
```text
POR CAJÓN → ALMACÉN. Si eres de los que cuentan dos veces antes de despachar, te buscamos como auxiliar o encargado(a) de almacén en [distrito]. Sueldo por encima del mercado: S/ ___. Lunes a sábado.
```
*Largo: 199 caracteres con espacios.*
Título:
```text
Almacén en [distrito]: postula hoy
```
*Largo: 34 caracteres con espacios.* · Botón: **Enviar mensaje de WhatsApp**.

> En el anuncio la primera línea debe poder entenderse sola: Meta corta el texto largo con «Ver más» (verificar la vista previa de cada ubicación antes de publicar).

### 5.4 Presupuesto (propuesta, no dato de mercado) `[VALIDAR con Izumi y AJI]`

| Escenario | Presupuesto diario | Días | Total | Reparto |
|---|---|---|---|---|
| **Bajo** | S/ 15 `[VALIDAR]` | 10 (D3–D14, sin domingos) | **S/ 150** `[VALIDAR]` | A1 y A2 al 50 % hasta el D7; desde el D8, 100 % al de menor costo por calificado |
| **Medio** | S/ 35 `[VALIDAR]` | 10 | **S/ 350** `[VALIDAR]` | A1 y A2 al 40 % cada uno + A3 al 20 % desde el D8 |

*Control: 15 × 10 = 150; 35 × 10 = 350.* Los montos son la propuesta de Neko para empezar a medir; **no** son promedios del mercado. El costo por postulante y por calificado real se conoce recién en el corte del D7, con el registro de Teru. Medios de pago y comprobante de Meta `[VALIDAR con AJI]`.

---

## 6. Checklist de lanzamiento y kit de fotos/video

### 6.1 Bloqueantes: sin esto no se publica nada

| ✔ | Dato o recurso | Quién | Dónde impacta |
|---|---|---|---|
| ☐ | **Monto del sueldo por puesto** (y regla de comisión en ventas) | Gerencia AJI | Todas las piezas, R1, portales |
| ☐ | **Hora de entrada y salida** (coherente con el límite de 48 horas semanales que advierte Legal) | AJI + Izumi + Hisaki | Todas las piezas, C1 de Teru |
| ☐ | **Distrito, dirección y referencia** del local y del almacén | AJI | Todas las piezas, radio de Meta, portales |
| ☐ | **Quién atiende el WhatsApp** 966 378 988, en qué horario, y si es **WhatsApp Business** (saludo M1 + mensaje de ausencia) | AJI | Todo el embudo |

### 6.2 Antes de publicar (Día 0)

| ✔ | Tarea | Quién |
|---|---|---|
| ☐ | Número de **vacantes** por puesto y fecha de ingreso (define la meta de 1.1 y si se puede decir «YA») | Gerencia AJI |
| ☐ | **Fecha límite** real de la convocatoria (sin ella, no se publican P6 ni E6) | Gerencia AJI |
| ☐ | Modalidad y texto de R2 validados | Izumi + Hisaki `[REVISIÓN LEGAL]` |
| ☐ | Concepto elegido (C principal + A táctico, recomendado) | Izumi + AJI |
| ☐ | **Logo final**: archivo original o aprobación del refresco de Shiro | AJI / Shiro |
| ☐ | Piezas finales de Shiro en los formatos de la sección 7.1 | Shiro |
| ☐ | **Autorización de uso de imagen** firmada por cada trabajador que aparezca en fotos o video (Ley N.° 29733): finalidad (convocatoria en redes y portales), plazo, derecho a retirarla `[VALIDAR formato con Hisaki]` | AJI + Hisaki |
| ☐ | Permiso de la gerencia para grabar en local y almacén, y horario de grabación sin clientes | Gerencia AJI |
| ☐ | Cuentas activas: página de Facebook, Instagram, TikTok; accesos para Izumi `[VALIDAR]` | AJI + Izumi |
| ☐ | Cuentas de empresa en Computrabajo, Bumeran e Indeed (RUC y razón social si los piden) | Izumi + AJI |
| ☐ | Enlaces wa.me por código (1.3) probados desde un celular | Izumi |
| ☐ | QR del afiche y del volante probado con 3 celulares | Shiro + Izumi |
| ☐ | Lista de 10–15 grupos de Facebook con reglas revisadas (2.1) | Izumi |
| ☐ | Registro de postulantes listo (Excel de Kuro con listas desplegables, incluidos AJI-AD y AJI-GM) | Kuro + Teru |
| ☐ | Persona de AJI-WA leyó el proceso v2 de Teru y las respuestas R1–R12 | AJI + Teru |
| ☐ | Impresión: afiches A3 (2–4), volantes A5 (cantidad `[VALIDAR]`) | AJI |
| ☐ | Presupuesto de pauta aprobado (si aplica) y medio de pago en Meta | AJI + Izumi |
| ☐ | Perfil de Google verificado, con dirección y horario correctos (si aplica) | AJI |
| ☐ | «¿Sabes chino? Suma. ¿No sabes? No es requisito.»: confirmado o retirado | Gerencia AJI |
| ☐ | «EPP y capacitación en seguridad»: confirmado o retirado | Gerencia AJI |

### 6.3 Kit de fotos y video a grabar (una sola sesión de 2–3 horas, D1 por la mañana)

| # | Toma | Tipo | Encuadre y cómo | Se usa en |
|---|---|---|---|---|
| 1 | Caja kraft cerrada con cinta roja en cruz, sobre la mesa de despacho | Foto + video 5 s | Cenital, celular en palo de selfi sujeto al estante, luz pareja sin sombras duras | Post estrella, Reel 1, carrusel L1 |
| 2 | Mano deja caer la caja; luego el paquete de docena | Video 2 × 3 s | Mismo cenital, sin mover el celular | Reel 1 (0–6 s) |
| 3 | Sello «POR TALENTO» estampado sobre la caja | Video 3 s + foto | Mismo cenital; sello real (pedirlo hecho) o tarjeta impresa `[VALIDAR]` | Reel 1, post estrella |
| 4 | Cúter cortando cinta roja; solapas abriéndose; etiqueta «1 PUESTO DE TRABAJO» adentro | Video 3 × 3 s | Primer plano + cenital; caja vacía preparada; guante y filo hacia afuera | Reel 2, carrusel L2, historia H1 |
| 5 | Interior de caja con paquetes rotulados «CAJÓN», «DOCENA», «UNIDAD» | Foto | Cenital | Carrusel L3–L4 |
| 6 | Pasillo de almacén con estantería y cajas apiladas, transpaleta en primer plano | Foto + video 6 s caminando | Vertical, a la altura del pecho, de espaldas a la puerta (luz sobre las personas) | P3, Reel 1, Reel 2, E2 |
| 7 | Auxiliar con EPP recibe y cuenta cajas contra una hoja | Video 6 s | Plano medio, celular apoyado en caja a la cintura; hoja sin precios ni proveedores | Reel 2 |
| 8 | Encargado(a) revisa estantería y da una indicación | Video 6 s | Plano general desde el fondo | Reel 2 |
| 9 | Manos arman un pedido (cajón, docena, unidad) y pegan la etiqueta | Video 5 s + foto | Detalle | Reel 2, A3 |
| 10 | Mostrador con pedido por docenas atado y bolsa por unidad | Foto + video 6 s | Plano medio, **sin clientes**, antes de abrir | P4, Reel 1, E3 |
| 11 | Asesor(a) revisa un pedido por docenas con el celular (WhatsApp de pedidos sin datos de clientes visibles) | Video 5 s | Por encima del hombro, pantalla desenfocada | Reel 1 |
| 12 | Ticket o etiqueta impresa con los datos del puesto | Foto + video 4 s | Detalle, fondo kraft | Reel 1, E4, P5 |
| 13 | Celular con notificaciones de WhatsApp sobre el mostrador | Video 3 s | Detalle; notificaciones de prueba, sin nombres reales | Reel 3 |
| 14 | 4 tarjetas de preguntas frecuentes volteándose | Video 4 × 5 s | Plano medio fijo frente al mostrador | Reel 3 |
| 15 | Fachada del local y puerta con el afiche pegado | Foto + video 5 s | De frente, desde la vereda, de día; sin transeúntes reconocibles en primer plano | Reel 3, Google, R4 |
| 16 | Equipo (solo quienes autorizaron) junto a la mesa de despacho | Foto | Plano general, todos con EPP en almacén | Concepto B (si se usa), página de Facebook |

> **Regla de oro de la sesión:** foto y video de cada toma (la foto sirve a Shiro; el video, a los reels). Grabar cada toma **3 veces**. Revisar al final que ninguna toma muestre precios, proveedores, clientes, documentos, pantallas con datos ni personas sin autorización.

---

## 7. Notas para Shiro e Itachi

### 7.1 Para Shiro: formatos y tamaños por canal

> Los tamaños son las medidas de trabajo habituales de cada formato; **confirmar en la ayuda de cada red** al exportar `[verificar]`. Exportar en PNG (estáticos), MP4 H.264 (video), y PDF de imprenta con sangrado de 3 mm (impresos).

| Canal | Pieza | Formato | Tamaño de exportación | Notas |
|---|---|---|---|---|
| Facebook e Instagram (feed) | P1–P6, A1, A3 | 4:5 | 1080 × 1350 px | Pieza estrella; dato duro sobre papel liso |
| Instagram / Facebook | Carrusel P2 (5 láminas) | 4:5 | 5 × 1080 × 1350 px | Misma retícula en las 5 |
| Grupos de Facebook | P1-G | 4:5 | 1080 × 1350 px | Igual a P1; código AJI-FB en la etiqueta |
| Historias IG/FB, estados WhatsApp | H1–H3, E1–E6 | 9:16 | 1080 × 1920 px | Sin texto en el 15 % superior ni inferior |
| Reels, TikTok, A2 | Reels 1–3 | 9:16 | 1080 × 1920 px, MP4, 30 fps, 30 s | Subtítulos quemados; firma sonora; portada (cover) 1080 × 1920 con el texto del gancho al centro |
| Tarjetas del Reel 3 | 4 tarjetas | A5 vertical | 148 × 210 mm, PDF | Texto grande, plumón o Big Shoulders |
| Volante | Tiro y retiro (brief v2, 3.8) | A5 | 148 × 210 mm + 3 mm sangrado, PDF; PNG 1080 × 1528 px del tiro para WhatsApp | QR ≥ 2,5 × 2,5 cm con AJI-QR |
| Afiche de puerta | 4.9 | A3 y A4 vertical | 297 × 420 mm y 210 × 297 mm + 3 mm, PDF | QR ≥ 8 × 8 cm en A3; ≥ 5 × 5 cm en A4; legible a 3 m |
| Ticket / etiqueta para grabar | Tomas 4 y 12 | Tira de 80 mm de ancho (como papel de ticketera) y etiqueta 10 × 15 cm | PDF | Para imprimir y grabar en el almacén |
| Portales (Computrabajo, Bumeran, Indeed) | Logo de empresa | Cuadrado | 400 × 400 px PNG con fondo blanco `[verificar medida pedida por cada portal]` | Logo final o refresco aprobado |
| Perfil de Google | Foto de la Novedad | 4:3 o 1:1 | 1200 × 900 px o 1080 × 1080 px JPG `[verificar]` | Foto del afiche en la puerta |
| Portada de página de Facebook (opcional, durante la campaña) | «Estamos contratando» | Horizontal | 1640 × 624 px `[verificar]` | Texto al centro (se recorta distinto en celular y computadora) |

Una versión de cada estático **por código de canal** (AJI-FB, AJI-IG, AJI-WA, AJI-QR) solo cambia el texto del código de barras de la etiqueta: dejarlo en capa aparte.

### 7.2 Para Itachi: resumen de 10 líneas para la gerencia china

> Traducir al chino con la marca «【中文参考译文，不对外发布】» y entregar junto con este plan. Glosario: `clientes/corporacion-aji/trabajo/glosario_es-zh_corporacion-aji.md`.

1. La campaña de contratación de Ventas y Almacén dura 14 días: del 09/12 al 22/12 `[VALIDAR]`.
2. Para empezar necesitamos 4 datos de la gerencia: sueldo por puesto, horas de entrada y salida, dirección y quién responde el WhatsApp 966 378 988.
3. Todos los postulantes escriben al WhatsApp con un código que indica de dónde vienen (Facebook, Instagram, TikTok, portales, volantes); así sabremos qué canal funciona.
4. Publicaremos en Facebook, Instagram, TikTok, estados de WhatsApp, 3 portales de empleo (Computrabajo, Bumeran, Indeed), un afiche en la puerta y volantes en la zona comercial.
5. Necesitamos grabar 2 a 3 horas en el almacén y la tienda, sin clientes; solo aparecerán trabajadores que firmen su autorización.
6. El aviso dice «sueldo por encima del mercado»; la gerencia debe poder sostenerlo con el monto real.
7. El aviso no ofrece planilla ni beneficios de ley; si un postulante pregunta, se le responde con la verdad y se le explica en la entrevista.
8. Pedimos a los trabajadores actuales que recomienden personas; no se ofrece premio salvo que la gerencia lo apruebe.
9. Publicidad pagada en Facebook e Instagram es opcional: dos escenarios de S/ 150 o S/ 350 en total `[VALIDAR]`.
10. El día 7 revisamos resultados por canal y por puesto, y al cierre la gerencia recibe un informe con los candidatos recomendados por Teru.

---

## 8. Supuestos y pendientes

| N.º | Supuesto o pendiente | Estado |
|---|---|---|
| 1 | Día 1 = miércoles 09/12 y cierre = martes 22/12 | `[VALIDAR]` |
| 2 | Multiplicadores × 8 (calificados) y × 5 (asistentes) por vacante | Supuesto de trabajo; se recalibra en el D7 |
| 3 | Horas sugeridas de publicación | Hipótesis; se ajustan con las estadísticas de la página desde el D4 |
| 4 | Radio de 5 km y presupuestos de S/ 150 y S/ 350 | Propuesta, no dato de mercado `[VALIDAR]` |
| 5 | Códigos nuevos AJI-AD y AJI-GM | `[VALIDAR con Teru y Kuro]` |
| 6 | «No cobramos por postular», «EPP y capacitación», «chino no es requisito», domingos libres | `[VALIDAR con la gerencia]`; si no se confirman, se retiran de las piezas |
| 7 | Bono de referidos | No se ofrece `[VALIDAR si la gerencia aprueba uno]` |
| 8 | Modalidad (no es por planilla) y texto R2 | Confirmado por Izumi · `[REVISIÓN LEGAL]` (riesgo de desnaturalización advertido por Hisaki) |
| 9 | Ordenanza municipal sobre afiches y volanteo en el distrito | `[VALIDAR con Hisaki]` |
| 10 | Límites de los planes gratuitos de los portales y reglas vigentes de Meta | Verificar al crear las cuentas (fuentes en 4.5 y 5.1) |
| 11 | La respuesta automática de la v1 del brief (sección 5.3) pedía el distrito del postulante: **queda reemplazada** por el mensaje M1 de Teru, que no pregunta dónde vive | Aplicado |

> **Advertencia normativa:** verificar la vigencia de la Ley N.° 26772 (modificada por la Ley N.° 27270) y el D. S. N.° 002-98-TR (no discriminación en ofertas de empleo), la Ley N.° 29733 y su reglamento (datos personales e imagen), la Ley N.° 29783 y la R. M. N.° 375-2008-TR (seguridad y carga). Este plan no reemplaza la revisión de Legal sobre la modalidad de contratación.

---

## Fuentes consultadas en la web (07/12/2026)

- Computrabajo Perú: [pe.computrabajo.com](https://pe.computrabajo.com/trabajo-de-rr-hh-en-huanuco)
- Bumeran Perú: [bumeran.com.pe/llms.txt](https://www.bumeran.com.pe/llms.txt)
- Indeed Perú para empresas: [pe.indeed.com/hire](https://pe.indeed.com/hire?co=PE&hl=es) · [pe.indeed.com/reclutamiento](https://pe.indeed.com/reclutamiento/cs?hl=es&co=PE)
- Meta, categorías especiales de anuncios: [developers.facebook.com — Special Ad Category](https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category) · [developers.facebook.com — blog 2020](https://developers.facebook.com/blog/post/2020/02/03/deadlines-approaching-special-ad-category/)
- Meta, política de prácticas discriminatorias: [transparency.meta.com](https://transparency.meta.com/es-la/policies/ad-standards/unacceptable-content/discriminatory-practices/)

---

*Elaborado por Neko — Sala Marketing y Contenido. No publicar ninguna pieza con «S/ ___», «[hora]», «[distrito]» o `[VALIDAR]` sin completar. La decisión final de concepto, presupuesto y modalidad es de Izumi y del cliente.*
