# Corporación AJI — Proceso de selección por WhatsApp: Ventas y Almacén

**Elaborado por:** Teru (Talento y Cultura) · **Fecha:** 12 de diciembre de 2026 · **Versión:** v3 (la v2 del 7/12 se conserva sin cambios) · **Aprobación:** Izumi Cárdenas · **Estado:** los mensajes públicos están listos; la jornada de evaluación espera los datos del guion interno (sección 4.2)

---

## Resumen ejecutivo

1. Se aplican las decisiones de Izumi del 12/12. Los mensajes de WhatsApp (M1 a M9) **solo dicen «Lunes a sábado» y «Sueldo por encima del mercado»** y luego invitan a la entrevista. No se publica el monto, el horario exacto, los beneficios, el distrito, las vacantes ni el tipo de contrato.
2. Todo eso se explica **en la entrevista**, con un **guion interno estandarizado** (sección 4.2) que se lee igual a cada postulante. Los datos que faltan quedan marcados `[VALIDAR]` **solo dentro de ese guion**.
3. **Ningún documento menciona a los dueños.** Se usa «la empresa» o «el área responsable». La aprobación de este proceso es de Izumi.
4. Se mantiene la **advertencia legal de Hisaki** (recuadro de la sección 4.1): un puesto de lunes a sábado con jefe y horario, sin planilla, corre riesgo de desnaturalización. En la entrevista no se puede ofrecer nada que contradiga eso. **No se realizan entrevistas hasta que Izumi y Legal aprueben el texto del contrato (G5).**
5. El registro de postulantes conserva sus **26 columnas**. Se ajustaron las reglas de 3 columnas para que respeten la nueva regla.

---

## Cambios v2 → v3

| N.º | Sección | En la v2 | En la v3 | Motivo |
|---|---|---|---|---|
| 1 | M1 (respuesta inicial) | «Horario: lunes a sábado, de [hora] a [hora]. Local en [distrito]» | «Lunes a sábado» + «Sueldo por encima del mercado» + invitación a la entrevista | Decisión de Izumi del 12/12 |
| 2 | M1 (privacidad) | Llevaba `[VALIDAR texto con Legal]` dentro del mensaje | El mensaje queda limpio. El pendiente pasa a la lista final (V-11) | No debe haber marcas internas en los mensajes públicos |
| 3 | M3 (citación) | «te explicaremos el sueldo, el horario y la modalidad» | «te explicaremos todo lo demás: sueldo, horario, lugar de trabajo y tipo de contrato» | Remitir todo a la entrevista |
| 4 | M7 (seleccionado) | Nota entre corchetes sobre Legal dentro del mensaje | La nota se saca del mensaje y queda como instrucción interna | Igual que el cambio 2 |
| 5 | Respuesta a «¿es en planilla?» | «Este puesto no es en planilla…» | «El tipo de contrato, el pago y los beneficios te los explicamos en la entrevista…». Por WhatsApp no se afirma ni se niega la modalidad | Regla: el contrato se explica en la entrevista. Tampoco se promete algo que Legal no apruebe |
| 6 | Filtro C1 y C2 | C1 preguntaba «de [hora] a [hora]». C2 preguntaba si podía llegar al local en [distrito] | C1: «¿Puedes trabajar de lunes a sábado?». C2 sale del WhatsApp y pasa a la entrevista (pregunta G10), después de decir el lugar y la hora | No se publica horario ni distrito |
| 7 | Sección 0 | Mezclaba datos públicos con montos, horas y distrito | Solo datos públicos y operativos. Las condiciones pasan al guion interno (sección 4.2) | Separar lo público de lo interno |
| 8 | Sección 4 | Bloque de condiciones de un párrafo | **Guion interno estandarizado** con 9 datos (G1 a G9), texto para leer y frases prohibidas | Pedido de Izumi |
| 9 | Sección 4 | Nota sobre entrevista de la gerencia en chino | Eliminada. Entrevista el **entrevistador designado por la empresa** `[VALIDAR quién]` | Los dueños no figuran |
| 10 | Responsables (secciones 1, 6, 7 y 9) | «Gerencia AJI» | «Área responsable de la empresa». Las aprobaciones son de Izumi | Los dueños no figuran |
| 11 | Advertencia legal | Nota 2 en la sección 0 | Recuadro propio (sección 4.1) con D.S. 003-97-TR, art. 4, y Ley 29497, art. 23.2 | Pedido de Izumi |
| 12 | Registro (sección 8) | `motivo_no_pasa` incluía HORARIO y LLEGADA_AL_LOCAL. `acepto` no registraba si alguien desistía en la entrevista | `motivo_no_pasa`: DIAS_LUN_SAB (sin LLEGADA_AL_LOCAL). `acepto`: se añade DESISTIO_EN_ENTREVISTA. `condiciones_explicadas`: SI solo si se leyó el guion completo | Coherencia con la regla. Se mantienen 26 columnas |

---

## Regla de copy (la misma para Neko y Shiro)

| Tema | Qué se dice en lo público (avisos, piezas, WhatsApp) |
|---|---|
| Días | **Solo «Lunes a sábado».** Sin horas |
| Sueldo | **«Sueldo por encima del mercado».** Sin monto |
| Monto, horario exacto, beneficios, distrito, vacantes, contrato | **No se publican.** Se explican en la entrevista (guion de la sección 4.2) |
| Dueños | **No figuran** en ningún documento, ni como entrevistadores, ni como aprobadores, ni como firmantes. Se usa «la empresa» o «el área responsable». Aprueba Izumi |
| Beneficios de ley | No se mencionan, ni para ofrecerlos ni para negarlos |

---

## 0. Datos públicos y operativos de la convocatoria

| Dato | Valor | Estado |
|---|---|---|
| Canal de postulación | WhatsApp 966 378 988 (wa.me/51966378988) | Confirmado por Izumi |
| Días de trabajo (único dato de jornada que se publica) | Lunes a sábado | Confirmado por Izumi (12/12) |
| Sueldo (único texto que se publica) | «Sueldo por encima del mercado» | Confirmado por Izumi |
| Puestos | Asesor(a) de ventas mayorista · Vendedor(a) de mostrador · Auxiliar de almacén · Encargado(a) de almacén | Según perfiles de puesto v1 |
| ¿Es WhatsApp Business? (permite respuesta automática y etiquetas) | — | `[VALIDAR]` |
| Persona del área responsable que contesta el WhatsApp y cita a los postulantes | — | `[VALIDAR]` |
| Lugar, días y horas de las jornadas de evaluación (solo para M3 y M4, que se envían en privado a cada citado) | — | `[VALIDAR]` |
| Fecha límite de la convocatoria (uso interno; no se publica) | — | `[VALIDAR]` |

> Monto del sueldo, horario exacto, beneficios, lugar de trabajo, vacantes, fecha de ingreso y tipo de contrato **no están en esta tabla a propósito**. Están en el guion interno (sección 4.2) y solo se dicen en la entrevista.

---

## 1. Flujo del proceso y tiempos objetivo

| Paso | Qué pasa | Responsable | Tiempo objetivo |
|---|---|---|---|
| 1. Primer contacto | El postulante escribe con el código del aviso. Se envían la respuesta inicial (M1) y las preguntas filtro de su puesto (M2) | Persona del área responsable que maneja el WhatsApp `[VALIDAR]` | Responder en **24 horas o menos** (lunes a sábado) |
| 2. Filtro | Se revisan las respuestas con la sección 3. Si cumple, se le cita (M3). Si no, se le avisa con respeto (M6) | Persona del área responsable + Teru (apoyo) | **48 horas o menos** desde que el postulante responde |
| 3. Jornada de evaluación | El mismo día: prueba práctica (sección 5) y entrevista (sección 4), **con lectura completa del guion de condiciones** (4.2) | Entrevistador designado por la empresa `[VALIDAR]` | Citar dentro de **3 a 5 días hábiles** desde el filtro |
| 4. Recomendación | Se llena el scorecard (sección 6) y Teru recomienda una terna con evidencia | Teru | **2 días hábiles** después de la jornada |
| 5. Decisión y aviso | El área responsable de la empresa decide. Izumi aprueba el cierre del proceso. Se avisa a todos los evaluados (M7, M8, M9) | Área responsable de la empresa · aprueba Izumi | **2 días hábiles** después de la recomendación |

**Meta de cobertura:** **10 días hábiles** o menos desde el primer mensaje hasta la decisión `[VALIDAR: Izumi]`. Kuro medirá el tiempo real con el registro de la sección 8.

**Reglas fijas**
- Mismas preguntas filtro, misma prueba, mismas preguntas de entrevista y **mismo guion de condiciones** para todos los postulantes de un mismo puesto.
- **Todo postulante recibe respuesta**, también si no continúa.
- No se pregunta edad, estado civil, hijos, embarazo, religión, origen, afiliación política o sindical, ni salud no relacionada con el puesto (Ley N.° 26772, modificada por Ley N.° 27270; D. S. N.° 002-98-TR). Tampoco se pide foto.
- El lugar donde vive el postulante **no** es motivo de descarte. En la entrevista solo se pregunta si puede llegar al local a la hora de entrada (G10).
- Los chats y datos de postulantes se usan solo para esta convocatoria (Ley N.° 29733).

---

## 2. Mensajes de WhatsApp listos para copiar

> **Tono:** cercano y claro, de «tú», como en las piezas de Neko. Lo que está entre `[ ]` son **campos para llenar** (nombre, puesto, fecha); no son pendientes ni se envían así.
> **Regla:** ningún mensaje dice horas, monto, beneficios, distrito del local de trabajo, vacantes ni tipo de contrato. Solo «lunes a sábado» y «sueldo por encima del mercado».

**M1. Respuesta inicial (respuesta automática, si es WhatsApp Business)**
```text
¡Hola! Gracias por escribir a Importaciones China AJI 📦
Estamos buscando:
1) Asesor(a) de ventas mayorista
2) Vendedor(a) de mostrador
3) Auxiliar de almacén
4) Encargado(a) de almacén
✅ Lunes a sábado
✅ Sueldo por encima del mercado
Todos los detalles del puesto te los explicamos en una entrevista.
Responde con el NÚMERO del puesto que te interesa y te enviamos unas preguntas cortas.
Te responderemos en menos de 24 horas (lunes a sábado).
Privacidad: usaremos tus respuestas solo para esta convocatoria. No te pediremos DNI ni foto por este medio.
```

**M2. Preguntas filtro (enviar el bloque del puesto elegido; ver sección 3)**
```text
¡Perfecto! Para el puesto de [puesto], respóndenos estas preguntas (puedes contestar con el número y tu respuesta):
[pegar las preguntas del puesto]
Al final, dinos cómo te gustaría que te llamemos (nombre o apellido).
Si pasas a la siguiente etapa, te invitamos a una entrevista donde te contamos todo sobre el puesto.
```

**M3. Citación a la jornada de evaluación (mensaje privado al citado)**
```text
¡Hola, [nombre]! Gracias por tus respuestas. Te invitamos a la entrevista y evaluación para el puesto de [puesto]:
📅 [día y fecha] · 🕘 [hora]
📍 [lugar de la evaluación] ([referencia])
⏱ Duración aproximada: [60 / 90] minutos
Trae tu DNI para registrar tu ingreso.
Ese día harás una prueba práctica corta y una entrevista. Ahí te explicaremos todo lo demás: sueldo, horario, lugar de trabajo y tipo de contrato.
Por favor, confírmanos respondiendo SÍ. Si no puedes ese día, avísanos y buscamos otra fecha.
```
> Nota interna: el lugar de la **evaluación** se da solo a quien está citado, porque necesita llegar. Si coincide con el local de trabajo, no se agrega ningún otro dato del puesto.

**M4. Recordatorio (el día anterior)**
```text
¡Hola, [nombre]! Te recordamos tu entrevista y evaluación de mañana [fecha] a las [hora] en [lugar de la evaluación]. Trae tu DNI. ¡Te esperamos! Si no puedes asistir, avísanos por aquí.
```

**M5. No se presentó (una sola vez)**
```text
Hola, [nombre]. Hoy te esperábamos para la entrevista del puesto de [puesto]. Si todavía te interesa, respóndenos y vemos si hay otra fecha disponible.
```

**M6. No continúa después del filtro**
```text
Hola, [nombre]. Gracias por tu interés en Importaciones China AJI. Por ahora buscamos personas con [requisito no cumplido, dicho de forma objetiva: p. ej., «disponibilidad de lunes a sábado» o «experiencia de al menos ___ en ventas»], así que no continuaremos con tu postulación en esta convocatoria. Guardaremos tus respuestas solo hasta el cierre del proceso. ¡Te deseamos muchos éxitos!
```

**M7. Seleccionado(a) (se envía después de la decisión)**
```text
¡Hola, [nombre]! Nos alegra contarte que fuiste seleccionado(a) para el puesto de [puesto]. Queremos coordinar contigo la fecha de inicio y los documentos de ingreso. ¿Podemos llamarte hoy o mañana?
```
> Nota interna: las condiciones se confirman **por escrito** en el documento que apruebe Legal (sección 7), con lo mismo que se leyó en la entrevista. Por WhatsApp no se agregan ni se cambian condiciones.

**M8. En reserva**
```text
Hola, [nombre]. Gracias por participar en la entrevista. Tu resultado fue bueno y quedaste en nuestra lista de reserva para [puesto]. Si se abre una vacante en los próximos [número] días, te escribiremos por aquí.
```

**M9. No seleccionado(a) después de la evaluación**
```text
Hola, [nombre]. Gracias por tu tiempo y por venir a la entrevista del puesto de [puesto]. En esta ocasión elegimos a otra persona cuyo resultado se ajustaba más a lo que necesita el puesto. Valoramos mucho tu participación y te deseamos éxitos.
```

**Respuesta estándar si el postulante pregunta por monto, horario, distrito, planilla, beneficios o contrato**
```text
¡Buena pregunta! El sueldo es por encima del mercado y se trabaja de lunes a sábado. El monto, el horario, el lugar, el tipo de contrato y los beneficios te los explicamos con detalle en la entrevista, para que decidas con toda la información antes de aceptar.
```
> Por WhatsApp **no se afirma ni se niega** la modalidad («sí es planilla» / «no es planilla»), **no se mencionan beneficios** y **no se dan horas ni montos**. Tampoco se responde con evasivas engañosas: se dice con claridad que la información completa se da en la entrevista, y en la entrevista se da con la verdad.

**Control de los 9 mensajes (segunda pasada)**

| Mensaje | ¿Solo «lunes a sábado»? | ¿Solo «por encima del mercado»? | ¿Sin monto, horas, beneficios, distrito, vacantes ni contrato? | ¿Sin marcas `[VALIDAR]`? | ¿Sin dueños? |
|---|---|---|---|---|---|
| M1 | Sí | Sí | Sí | Sí | Sí |
| M2 | No menciona días | No menciona sueldo | Sí | Sí | Sí |
| M3 | No menciona días | No menciona sueldo | Sí (solo lugar de la **evaluación**) | Sí | Sí |
| M4 a M9 | No mencionan días | No mencionan sueldo | Sí | Sí | Sí |
| Respuesta estándar | Sí | Sí | Sí | Sí | Sí |

---

## 3. Preguntas filtro por WhatsApp

**Cómo se usan:** las preguntas marcadas **(E)** son **excluyentes**: si la respuesta no cumple, se envía M6 con el motivo objetivo. Las demás dan puntaje (0 = no, 1 = parcial, 2 = sí) y ordenan a quién se cita primero. Ninguna pregunta menciona horas, monto ni distrito.

### 3.1 Comunes a los cuatro puestos
| N.º | Pregunta | Tipo | Cumple si… |
|---|---|---|---|
| C1 | ¿Puedes trabajar de lunes a sábado? | (E) | Sí |
| C2 | *(Sale del WhatsApp en la v3. Pasa a la entrevista como G10, después de decir el lugar y la hora de entrada)* | — | — |
| C3 | ¿Desde qué fecha podrías empezar? | Informativa | Se compara internamente con la fecha de ingreso (guion, G8) |
| C4 | ¿Cómo te enteraste de la convocatoria? (si no escribió un código AJI-…) | Informativa | Se registra el canal |

### 3.2 Asesor(a) de ventas mayorista
| N.º | Pregunta | Tipo | Cumple si… |
|---|---|---|---|
| V1 | ¿Cuánto tiempo has trabajado en ventas? ¿Dónde y qué vendías? | (E) | Experiencia mínima de ___ `[VALIDAR; la v1 sugiere 1 año]` |
| V2 | ¿Has vendido por mayor a bodegas, bazares u otros negocios? Cuéntanos en 2 líneas | Puntaje | Describe clientes negocio, volumen o cartera |
| V3 | Ejercicio rápido (no son precios reales): un cliente pide 3 cajones y cada cajón trae 12 docenas. ¿Cuántas unidades son en total? | (E) | 432 unidades (3 × 12 × 12) |
| V4 | ¿Has atendido pedidos o cotizado por WhatsApp? | Puntaje | Sí, con ejemplo |
| V5 | ¿Tienes secundaria completa? | (E) `[VALIDAR si se mantiene]` | Sí |

### 3.3 Vendedor(a) de mostrador
| N.º | Pregunta | Tipo | Cumple si… |
|---|---|---|---|
| M1 | ¿Has trabajado atendiendo público en una tienda, bodega o bazar? ¿Cuánto tiempo? | (E) | Experiencia mínima de ___ `[VALIDAR; la v1 sugiere 6 meses]` |
| M2 | ¿Has manejado caja o cobrado en efectivo y con Yape/Plin o POS? | Puntaje | Sí, con ejemplo |
| M3 | Ejercicio rápido (no son precios reales): un cliente compra por S/ 37.50 y paga con S/ 50. ¿Cuánto le das de vuelto? | (E) | S/ 12.50 |
| M4 | ¿Tienes secundaria completa? | (E) `[VALIDAR si se mantiene]` | Sí |

> Los códigos M1 a M4 de esta tabla son preguntas filtro, no los mensajes M1 a M4 de la sección 2.

### 3.4 Auxiliar de almacén
| N.º | Pregunta | Tipo | Cumple si… |
|---|---|---|---|
| A1 | El puesto incluye recibir mercadería, contar, ordenar, armar pedidos y cargar cajas. ¿Estás de acuerdo con ese tipo de trabajo? | (E) | Sí (la aptitud física se acredita después con examen médico, no por WhatsApp) |
| A2 | ¿Has trabajado en almacén, despacho, carga o descarga? ¿Cuánto tiempo? | Puntaje | 6 meses o más = 2 |
| A3 | Ejercicio rápido: si te piden 5 docenas y ya armaste 38 unidades, ¿cuántas unidades te faltan? | (E) | 22 unidades (60 − 38) |
| A4 | ¿Has usado transpaleta o hecho inventarios (conteos)? | Puntaje | Sí, con ejemplo |
| A5 | ¿Tienes secundaria completa? | `[VALIDAR si es excluyente; la v1 dejó abierta la opción de primaria completa]` | — |

### 3.5 Encargado(a) de almacén
| N.º | Pregunta | Tipo | Cumple si… |
|---|---|---|---|
| E1 | ¿Cuántos años has trabajado en almacén? ¿Cuántos de ellos coordinando o supervisando a otras personas? ¿Cuántas personas tenías a cargo? | (E) | Mínimo ___ años y ___ en coordinación `[VALIDAR; la v1 sugiere 2 y 1]` |
| E2 | ¿Cómo controlabas el inventario: kárdex, sistema o Excel? | (E) | Describe un método concreto |
| E3 | ¿Has recibido contenedores o mercadería importada? | Puntaje | Sí, con ejemplo |
| E4 | Del 1 al 5, ¿qué nivel de Excel tienes? ¿Qué haces con él? | Puntaje | Usa tablas, filtros y sumas |
| E5 | ¿Tienes secundaria completa? | (E) `[VALIDAR si se mantiene]` | Sí |

**Idioma chino:** no se pregunta en el filtro. Es **deseable**, no requisito, mientras la empresa no justifique por la función que sea necesario.

---

## 4. Entrevista (30–35 min) y guion interno de condiciones

**Estructura:** (1) bienvenida y presentación del puesto, 3 min · (2) tres preguntas STAR del puesto, 15 min · (3) **lectura del guion de condiciones (4.2)**, 7 min · (4) preguntas de cierre G10 y G11 y dudas del postulante, 5 min.

Las preguntas STAR se piden con hechos reales: situación, tarea, acción propia y resultado. Escala de 1 a 5 y repreguntas: ver v1, sección 4.

| Puesto | Preguntas STAR (de la v1) | Qué se busca |
|---|---|---|
| Ventas mayorista | (1) Un mes en que te costó llegar a tu meta: ¿qué hiciste? (2) Un cliente pidió un descuento que no podías dar. (3) Un error en un pedido (cantidad o precio): ¿qué hiciste? | Resultados, negociación con criterio, exactitud |
| Mostrador | (1) Un cliente molesto en tienda. (2) Un día en que tu caja no cuadró. (3) Un día de mucha gente: ¿cómo te organizaste? | Servicio, honestidad, manejo de presión |
| Auxiliar de almacén | (1) Lo que llegó no coincidía con la guía. (2) Viste algo peligroso en el trabajo. (3) Mucho trabajo cerca de la hora de salida. | Exactitud, seguridad, responsabilidad |
| Encargado(a) de almacén | (1) Un auxiliar no cumplía: ¿qué hiciste? (2) Una diferencia de inventario importante: ¿cómo la investigaste? (3) Recepción de un volumen grande de mercadería. | Liderazgo, control, planificación |

**Quién entrevista:** el entrevistador designado por la empresa `[VALIDAR quién]`, con apoyo de Teru en la primera jornada. Si un postulante necesita intérprete, se traducen las mismas preguntas y el mismo guion, sin cambios.

### 4.1 Advertencia legal (de Hisaki, reporte legal de jornada v2, secciones 3.5 y 6)

> **⚠ RIESGO DE DESNATURALIZACIÓN — LEER ANTES DE ENTREVISTAR**
>
> - **Qué dice la ley:** si hay prestación personal, remunerada y subordinada, se **presume** un contrato de trabajo a plazo indeterminado (**D.S. 003-97-TR, art. 4**). En un juicio, basta acreditar la prestación personal de servicios para presumir la relación laboral, salvo prueba en contrario (**Ley 29497, art. 23.2**).
> - **Por qué aplica aquí:** estos puestos tienen horario de lunes a sábado, local de la empresa, jefe y control de asistencia. Pagarlos sin planilla (por RXH) **no elimina la relación laboral; solo la deja sin registrar**. Legal no puede preparar un contrato de locación de servicios para estos puestos. Las alternativas formales están en el reporte legal, sección 6.4.
> - **Qué NO se ofrece ni se dice en la entrevista:** que el puesto es «independiente», «sin horario» o «sin jefe» si en la práctica no lo es; que «más adelante» pasará a planilla, si no está decidido por escrito; beneficios que no se van a dar; pedir RXH como condición mientras Legal no apruebe la modalidad.
> - **Regla de bloqueo:** **no se realizan entrevistas** hasta que Izumi y Legal aprueben el texto de G5 (tipo de contrato) y G6 (beneficios). Lo que se lee en la entrevista debe ser **igual** a lo que después se firma.
> - Los documentos de selección (aviso, perfil, scorecard) también sirven como prueba de subordinación. Por eso el guion se lee tal cual, sin improvisar.

### 4.2 Guion interno de condiciones (uso exclusivo del entrevistador; no se envía por WhatsApp)

**Cómo se usa:** el entrevistador lee el texto de la derecha **tal como está escrito**, con los mismos datos para todos los postulantes de un puesto. Antes de la primera jornada se reemplazan todos los `[VALIDAR]` y se borran las marcas. Si un dato no está aprobado, **la jornada no se realiza**.

| N.º | Dato | Texto que lee el entrevistador | Estado |
|---|---|---|---|
| G1 | Puesto y funciones | «El puesto de [puesto] consiste en [3 funciones principales del perfil de puesto v1].» | Listo (perfiles de puesto v1) |
| G2 | Lugar de trabajo | «Trabajarías en nuestro local de [distrito], en [dirección y referencia].» | `[VALIDAR]` |
| G3 | Días y horario exacto | «Se trabaja de lunes a sábado, de [hora de entrada] a [hora de salida], con [__] minutos de refrigerio.» | Días: confirmado. Horas y refrigerio: `[VALIDAR]`. Deben respetar el máximo de 8 horas diarias o 48 semanales (Constitución, art. 25; TUO del D. Leg. 854, D. S. N.° 007-2002-TR). El reporte legal advierte que el horario observado hoy supera las 48 horas |
| G4 | Sueldo, comisiones y forma de pago | «El sueldo para este puesto es de S/ [monto] al mes. [Si hay comisiones: además, hay comisiones de (regla).] Se paga [quincenal / mensual] por [transferencia / otro medio].» | Monto por puesto `[VALIDAR]` · comisiones `[VALIDAR]` · forma y fecha de pago `[VALIDAR]`. Si hay relación laboral, el monto no puede ser menor que la RMV vigente (verificar el monto) |
| G5 | Tipo de contrato | «La contratación es mediante [texto aprobado por Izumi y Legal]. Lo vas a ver por escrito antes de empezar.» | `[REVISIÓN LEGAL]` · aprueba Izumi. Ver recuadro 4.1 |
| G6 | Beneficios | «Con este tipo de contrato te corresponden: [lista exacta según G5].» Si no hay beneficios adicionales, no se inventan ni se insinúan | `[VALIDAR después de G5]` |
| G7 | Periodo de prueba, inducción y seguridad | «Los primeros días tienes una inducción. [Almacén: recibes inducción de seguridad y equipos de protección antes de empezar.] [Si aplica: el periodo de prueba es de (plazo).]» | Inducción y EPP: se mantienen sea cual sea la modalidad (Ley N.° 29783). Periodo de prueba: `[REVISIÓN LEGAL]` (solo existe si hay contrato laboral) |
| G8 | Vacantes y fecha de ingreso | «Buscamos [número] persona(s) para este puesto y la fecha de ingreso es el [fecha].» | `[VALIDAR]` |
| G9 | A quién reporta | «Reportarías al [cargo del jefe directo].» Se dice el **cargo**, no el nombre de una persona | `[VALIDAR cargo]` |
| G10 | Llegada al local (reemplaza a C2) | «¿Puedes llegar al local de [distrito] a las [hora de entrada] de lunes a sábado?» | Excluyente. No se pregunta dónde vive |
| G11 | Confirmación | «¿Tienes alguna duda sobre lo que te expliqué? Con esta información, ¿sigues interesado(a) en el puesto?» | Se anota la respuesta en el scorecard y en el registro |

**Al terminar el guion:** en el scorecard se marca «Condiciones explicadas: sí» **solo si se leyeron G1 a G11 completos**. Si el postulante desiste tras escuchar las condiciones, se le agradece, se registra `acepto = DESISTIO_EN_ENTREVISTA` con su motivo y al cierre se le envía M9 como a los demás; no se le insiste.

---

## 5. Prueba práctica por puesto (misma jornada)

> El responsable del área designado por la empresa prepara los materiales con productos reales antes de la jornada. Los ejercicios con números de ejemplo se rotulan «ejemplo». Puntaje de 0 a 5 por criterio; el total sobre 25 se convierte a 0–100 (× 4).

| Puesto | Prueba (duración) | Criterios (0–5 cada uno) |
|---|---|---|
| Ventas mayorista | **Pedido por WhatsApp simulado (20 min).** El evaluador escribe como dueño de un bazar cliente: pide precios por cajón y docena de 5 productos de una lista `[VALIDAR lista y política de descuentos]`, pide un descuento adicional y pregunta por un producto sin stock. El postulante responde por chat y arma el pedido con el total. | Cálculo correcto · Indaga necesidades · Maneja el pedido de descuento · Ofrece alternativa ante falta de stock · Redacción clara y cierre |
| Mostrador | **Atención en mostrador (15 min).** Cliente que no sabe qué producto necesita; paga y requiere vuelto; pregunta si hay precio por docena. | Saludo y actitud · Recomienda bien · Cobro y vuelto exactos · Deriva a mayorista · Deja ordenado |
| Auxiliar de almacén | **Conteo y armado (25 min).** Contar un lote contra una guía con 2 errores puestos a propósito; armar 2 pedidos mixtos (cajón, docena, unidad) y rotularlos. **Solo cajas de peso moderado**; se explica la técnica correcta de levantar carga (R. M. N.° 375-2008-TR). | Exactitud del conteo · Detecta las diferencias · Pedido armado exacto · Tiempo frente a la referencia del responsable · Orden y seguridad |
| Encargado(a) de almacén | **Caso de gestión (30 min) + Excel (15 min).** Llega un contenedor el mismo día que hay 3 pedidos urgentes y falta 1 auxiliar. Debe presentar el plan del día y cómo investigaría una diferencia de inventario. En Excel: calcular el saldo por producto con una tabla de ingresos y salidas de ejemplo. | Prioriza · Considera la seguridad · Método de control · Claridad del reporte · Excel |

> «Dueño de un bazar» se refiere al **cliente simulado** de la prueba, no a los dueños de la empresa.

---

## 6. Scorecard

### 6.1 Pesos por etapa `[VALIDAR: Izumi]`
| Etapa | Ventas mayorista | Mostrador | Aux. almacén | Enc. almacén |
|---|---|---|---|---|
| Filtro WhatsApp (puntaje de preguntas no excluyentes, convertido a 0–100) | 10 % | 10 % | 10 % | 15 % |
| Prueba práctica | 40 % | 40 % | 50 % | 35 % |
| Entrevista STAR (promedio 1–5 convertido a 0–100: (promedio − 1) × 25) | 40 % | 40 % | 30 % | 40 % |
| Referencias laborales (con autorización del postulante) | 10 % | 10 % | 10 % | 10 % |
| **Total** | **100 %** | **100 %** | **100 %** | **100 %** |

*Control: 10 + 40 + 40 + 10 = 100; 10 + 40 + 40 + 10 = 100; 10 + 50 + 30 + 10 = 100; 15 + 35 + 40 + 10 = 100.* El CV no es etapa obligatoria. Si el postulante lo trae, sirve como evidencia de la experiencia declarada.

### 6.2 Ficha por postulante (una por persona, se guarda en `clientes/corporacion-aji/trabajo/` o donde indique la empresa)
| Campo | Dato |
|---|---|
| Código del postulante | P-____ |
| Puesto | |
| Excluyentes del filtro cumplidos (C1 y los del puesto) | Sí / No |
| Llegada al local (G10) | Sí / No |
| Filtro WhatsApp (0–100) | |
| Prueba práctica (0–100) y 2 líneas de evidencia | |
| Entrevista (0–100) y 2 líneas de evidencia | |
| Referencias (0–100) | |
| Condiciones explicadas (G1 a G11 leídos completos) | Sí / No |
| Sigue interesado(a) después de las condiciones (G11) | Sí / No (motivo) |
| **Puntaje ponderado** | |
| Recomendación | Recomendado (≥ 75) · Reserva (60–74) · No recomendado (< 60) `[VALIDAR umbrales: Izumi]` |
| Fortalezas y riesgos observados | |

En los reportes solo se usa el **código**, no el nombre. **La decisión de contratar es del área responsable de la empresa**; Teru recomienda con evidencia; Izumi aprueba el cierre del proceso.

---

## 7. Después de la decisión

| Paso | Responsable | Nota |
|---|---|---|
| Mensajes M7, M8 y M9 a todos los evaluados | Persona del área responsable que maneja el WhatsApp | Dentro de los 2 días hábiles de la decisión |
| Documento de vinculación según la modalidad aprobada | Hisaki (Legal) lo prepara · aprueba Izumi · lo firma el representante que designe la empresa | `[REVISIÓN LEGAL]`. Debe coincidir con lo leído en G3 a G7. Talento no prepara oferta escrita hasta que Legal defina la modalidad |
| Inducción de seguridad y entrega de EPP (almacén) antes del primer día de trabajo operativo | Área responsable + responsable de SST | Se mantiene sea cual sea la modalidad (Ley N.° 29783) |
| Cerrar el proceso en el registro y eliminar los chats y datos de los no seleccionados al vencer el plazo | Área responsable + Teru | Plazo `[VALIDAR con Legal]` |

---

## 8. Registro de postulantes (para el embudo de Kuro)

**Reglas:** una fila por postulante y por puesto. **Sin nombres, DNI ni número de celular**: el registro usa el código P-0001, P-0002… La correspondencia código ↔ contacto la guarda solo la persona que maneja el WhatsApp, en un archivo aparte de acceso restringido (Ley N.° 29733). Fechas en formato AAAA-MM-DD. El sufijo `_aji` en los nombres de columna se refiere a **la empresa**, no a ninguna persona.

**Revisión v3:** ninguna columna guarda monto, horario, beneficios, distrito ni contrato de un postulante, ni nombra a los dueños. Se mantienen las **26 columnas**; cambian las reglas de 3 (marcadas con ✱).

| N.º | Columna | Tipo | Valores permitidos / regla | Para qué la usa Kuro |
|---|---|---|---|---|
| 1 | `codigo_postulante` | Texto | P-0001, P-0002… (correlativo, no se reutiliza) | Clave única |
| 2 | `puesto` | Lista | VENTAS_MAYORISTA · MOSTRADOR · AUX_ALMACEN · ENC_ALMACEN | Embudo por puesto |
| 3 | `canal` | Lista | AJI-FB · AJI-IG · AJI-WA · AJI-TT · AJI-QR · AJI-PORTAL · REFERIDO · SIN_CODIGO | Conversión por canal |
| 4 | `fecha_primer_mensaje` | Fecha | Obligatoria | Inicio del embudo |
| 5 | `fecha_respuesta_aji` | Fecha | Fecha en que se envió M1/M2 | Tiempo de respuesta (meta ≤ 1 día) |
| 6 | `filtro_resultado` | Lista | PASA · NO_PASA · NO_RESPONDIO | Tasa de filtro |
| 7 ✱ | `motivo_no_pasa` | Lista | DIAS_LUN_SAB · EXPERIENCIA · EJERCICIO_CALCULO · ESTUDIOS · OTRO_OBJETIVO. (Sale LLEGADA_AL_LOCAL: ya no se pregunta por WhatsApp) | Qué requisito pierde más candidatos |
| 8 | `puntaje_filtro` | Número 0–100 | | Correlación filtro ↔ resultado final |
| 9 | `fecha_citacion` | Fecha | Fecha de envío de M3 | |
| 10 | `fecha_jornada` | Fecha | Fecha programada de la entrevista y evaluación | |
| 11 | `asistio_jornada` | Lista | SI · NO · REPROGRAMADO | Tasa de inasistencia |
| 12 | `puntaje_prueba` | Número 0–100 | | |
| 13 | `puntaje_entrevista` | Número 0–100 | | |
| 14 | `puntaje_referencias` | Número 0–100 | Vacío si no aplica | |
| 15 | `puntaje_ponderado` | Número 0–100 | Según pesos de la sección 6.1 | |
| 16 ✱ | `condiciones_explicadas` | Lista | SI · NO. **SI solo si se leyó el guion G1 a G11 completo** | Control de transparencia |
| 17 | `recomendacion_teru` | Lista | RECOMENDADO · RESERVA · NO_RECOMENDADO | |
| 18 | `fecha_recomendacion` | Fecha | | |
| 19 | `decision_aji` | Lista | SELECCIONADO · RESERVA · NO_SELECCIONADO · PENDIENTE | |
| 20 | `fecha_decision` | Fecha | | Tiempo de cobertura |
| 21 ✱ | `acepto` | Lista | SI · NO · DESISTIO_EN_ENTREVISTA · PENDIENTE. DESISTIO_EN_ENTREVISTA = dejó el proceso después de escuchar las condiciones (G11) | Tasa de aceptación y de desistimiento en la entrevista |
| 22 | `motivo_no_acepto` | Lista | SUELDO · HORARIO · MODALIDAD · OTRA_OFERTA · DISTANCIA · OTRO. Se llena si `acepto` = NO o DESISTIO_EN_ENTREVISTA | Qué condición explicada en la entrevista hace perder candidatos |
| 23 | `fecha_ingreso` | Fecha | | Tiempo hasta ingreso |
| 24 | `sigue_a_90_dias` | Lista | SI · NO · PENDIENTE | Calidad del canal (retención temprana) |
| 25 | `mensaje_final_enviado` | Lista | SI · NO | Control: nadie queda sin respuesta |
| 26 | `fecha_eliminacion_datos` | Fecha | Según el plazo que fije Legal | Cumplimiento de la Ley N.° 29733 |

*Control: 26 columnas (1 a 26), las mismas de la v2 y en el mismo orden.*

**Indicadores que puede calcular Kuro:** postulantes por canal y puesto; % que pasa el filtro; % de asistencia a la jornada; **% que desiste al conocer las condiciones** (nuevo en v3: mide el efecto de no publicar monto ni horario); % recomendado; % aceptación; tiempo de respuesta, de cobertura y hasta ingreso; retención a 90 días por canal; motivos de descarte y de rechazo.

---

## 9. Lista de `[VALIDAR]` que realmente quedan

**Ninguno está en los mensajes públicos.** Los de condiciones (V-1 a V-7) están solo en el guion interno 4.2.

| N.º | Pendiente | Dónde está | Quién lo completa | Bloquea |
|---|---|---|---|---|
| V-1 | Distrito, dirección y referencia del local de trabajo | Guion G2 y G10 | Área responsable de la empresa → aprueba Izumi | Entrevistas |
| V-2 | Hora de entrada, de salida y refrigerio (máx. 48 h semanales) | Guion G3 y G10 | Área responsable + Hisaki → aprueba Izumi | Entrevistas |
| V-3 | Monto del sueldo por puesto, comisiones, forma y fecha de pago | Guion G4 | Área responsable → aprueba Izumi | Entrevistas |
| V-4 | Tipo de contrato y texto que se lee | Guion G5 · `[REVISIÓN LEGAL]` | Hisaki → aprueba Izumi | **Entrevistas (bloqueo del recuadro 4.1)** |
| V-5 | Beneficios exactos según el contrato; periodo de prueba | Guion G6 y G7 · `[REVISIÓN LEGAL]` | Hisaki → aprueba Izumi | Entrevistas |
| V-6 | Número de vacantes por puesto y fecha de ingreso | Guion G8 | Área responsable → aprueba Izumi | Entrevistas |
| V-7 | Cargo al que reporta cada puesto | Guion G9 | Área responsable → aprueba Izumi | Entrevistas |
| V-8 | Si el número es WhatsApp Business | Sección 0 | Área responsable | No (solo la respuesta automática de M1) |
| V-9 | Persona que maneja el WhatsApp y entrevistador designado (por cargo) | Secciones 0, 1 y 4 | Área responsable → aprueba Izumi | Primer mensaje |
| V-10 | Lugar, días y horas de las jornadas de evaluación; fecha límite de la convocatoria | Sección 0 (para M3 y M4) | Área responsable | Citaciones |
| V-11 | Texto del aviso de privacidad de M1 y plazo de conservación de datos | M1 (texto ya puesto, pendiente de visto bueno) y secciones 7 y 8 | Hisaki | No bloquea el envío; sí el cierre |
| V-12 | Años mínimos de experiencia por puesto (V1, M1, E1) | Sección 3 | Área responsable → aprueba Izumi | Filtro |
| V-13 | Si «secundaria completa» es excluyente en cada puesto (V5, M4, A5, E5) | Sección 3 | Área responsable + Teru → aprueba Izumi | Filtro |
| V-14 | Lista de productos y política de descuentos para la prueba de ventas | Sección 5 | Área responsable | Jornada de ventas |
| V-15 | Pesos del scorecard, umbrales de recomendación y meta de 10 días hábiles | Secciones 1 y 6 | Izumi | Recomendación |

> **Advertencia normativa:** verificar la vigencia de la Ley N.° 26772, la Ley N.° 27270, el D. S. N.° 002-98-TR, el D. S. N.° 003-97-TR, la Ley N.° 29497, el TUO del D. Leg. 854 (D. S. N.° 007-2002-TR), la Ley N.° 29733 y su reglamento (D. S. N.° 016-2024-JUS), la Ley N.° 29783 y la R. M. N.° 375-2008-TR, así como el monto vigente de la RMV. Este documento no reemplaza la revisión del área Legal.

## Próximos pasos
1. **Neko y Shiro** pueden publicar ya con la regla de copy: solo «Lunes a sábado» y «Sueldo por encima del mercado». Los mensajes M1 a M9 ya la cumplen.
2. **Hisaki** define V-4, V-5 y V-11. Sin V-4 y V-5 no se hacen entrevistas (recuadro 4.1).
3. **Área responsable de la empresa** completa V-1 a V-3 y V-6 a V-10; **Izumi** aprueba el guion final.
4. **Kuro** arma el registro en Excel con listas desplegables a partir de la sección 8 (26 columnas, 3 reglas ajustadas).
5. **Teru** acompaña la primera semana de respuestas y la primera jornada, y revisa que el guion se lea completo.
