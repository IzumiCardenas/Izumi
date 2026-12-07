# Acta de junta de mejora continua: Analítica, Legal y Talento

**Cliente:** corporacion-aji · **Fecha:** 2026-12-07 · **Convoca:** Izumi Cárdenas · **Modera y consolida:** Maki
**Participan:** Kuro (Analítica y BI), Hisaki (Atención al Cliente y Legal), Teru (Talento y Cultura)
**Notas de cada área:** `trabajo/junta-mejora_2026-12-07_kuro.md`, `..._hisaki.md`, `..._teru.md`

## Resumen ejecutivo
1. **El tema que manda en la junta es la modalidad de contratación.** La decisión de reclutar sin planilla para puestos de lunes a sábado con control de asistencia hace que la ley presuma un contrato de trabajo. Mientras no se defina la modalidad, Teru no implementa ni el onboarding ni la evaluación de desempeño, porque aplicados a personas por RXH refuerzan la subordinación. Hisaki tampoco redactará contratos de locación para estos puestos.
2. **La jornada real ya está medida con datos.** Según el tablero de Kuro, 25 de las 26 personas con marcas superan las 48 h semanales (promedio proyectado de 54,7 h). Esto confirma la cifra base del reporte legal v2: 54 h netas y 6,25 h de sobretiempo semanal.
3. **Cada área dejó hecha una mejora concreta:**
   - Hisaki: reporte legal de jornada v2.
   - Teru: proceso de selección v2 por WhatsApp.
   - Kuro: tablero de jornada v1 y lista de rótulos fijos del cuadre para Itachi.
4. **Decisiones que necesitamos de Izumi:** la modalidad por puesto, y los datos del aviso (monto del sueldo, horas, distrito, vacantes y quién atiende el WhatsApp).

## Lo que cada área dejó hecho hoy
| Área | Entrega | Ruta |
|---|---|---|
| Legal (Hisaki) | Reporte legal de jornada v2: una sola cifra base (58,5 h brutas → 54 h netas → 6,25 h de sobretiempo), sección 6 sobre reclutar sin planilla, riesgos R11–R13 y respuestas a Itachi (Anexo A) | `entregables/2026-12-07_corporacion-aji_reporte-legal-jornada_v2.md` |
| Talento (Teru) | Proceso de selección v2: 9 mensajes de WhatsApp, preguntas filtro por puesto, jornada de prueba práctica, scorecard, tiempos objetivo y registro de postulantes de 26 columnas | `entregables/2026-12-07_corporacion-aji_proceso-seleccion_v2.md` |
| Analítica (Kuro) | Tablero de jornada frente a 48 h, con semáforo, alertas RXH y contingencia con fórmulas sin montos (Excel gitignorado); lista de unos 85 rótulos para traducir | `entregables/..._tablero-asistencia-jornada-kuro_v1.xlsx`, `trabajo/kuro_rotulos-cuadre_es.md`, `trabajo/kuro_tablero_jornada.py` |

## Top de mejoras priorizadas
| # | Mejora | Área | Depende de | Fecha objetivo |
|---|---|---|---|---|
| 1 | Memo de decisión de modalidad por puesto, antes de publicar avisos | Hisaki | Izumi / cliente | `[VALIDAR]` |
| 2 | Aviso de privacidad para postulantes por WhatsApp (Ley 29733) | Hisaki → Teru | — | `[VALIDAR]` |
| 3 | Registro de postulantes en Excel con embudo y alertas (> 2 días hábiles sin respuesta) | Kuro + Teru | Quién llena el registro y desde qué equipo | 09/12 |
| 4 | Validar y completar el tablero de jornada; comparador de costo por modalidad | Kuro + Kira | Sueldos reales (Kira, archivo interno), criterios de Hisaki | 11/12 |
| 5 | Marcar «[PENDIENTE DECISIÓN DE MODALIDAD]» en perfiles, onboarding y legajo, evaluación e índice | Teru | Mejora 1 | Tras la mejora 1 |
| 6 | Contratos v2 con variante MYPE y pacto de sobretiempo | Hisaki | Régimen de la empresa (REMYPE) | Tras la mejora 1 |
| 7 | Registro de verificación normativa: normas y montos citados de memoria | Hisaki | Revisión de abogado | Antes de cualquier envío |
| 8 | Plan de regularización de las 15 personas RXH y cotización COT-corporacion-aji-2026-001 | Hisaki | Mejora 1 | `[VALIDAR]` |
| 9 | Un solo comando semanal que corra tareo, cuadre y tablero, con log de controles | Kuro | Que Kira termine el modo bilingüe (hecho) | `[VALIDAR]` |
| 10 | Perfiles de puesto v2 con horas, distrito, sueldo y vacantes reales; evaluación con 3 KPIs por puesto | Teru | Datos del aviso | Tras recibir los datos |

## Acuerdos entre áreas
- **Legal → Analítica:** antes de cerrar la contingencia, Hisaki define tres criterios: cálculo diario o semanal, factor de sobretasa (1,25/1,35) y refrigerio supuesto cuando no hay marca.
- **Analítica → Legal:** Kuro incluye indicadores legales en su tablero (exceso sobre 48 h, RXH que marcan en el huellero, refrigerio menor a 45 min).
- **Legal → Talento:** Hisaki entrega el texto que se le dice al postulante sobre la modalidad, qué herramientas de Talento se pueden usar con un locador, el legajo por modalidad y el plazo de conservación de datos.
- **Talento → Analítica:** Teru define quién llena el registro de postulantes y desde qué dispositivo; Kuro arma la plantilla con listas desplegables.
- **Itachi:** traduce el reporte legal v2 a un archivo nuevo (`..._v2.zh-CN.md`, en reserva) y la lista de rótulos de Kuro. Los códigos de asistencia se toman de `kira_rotulos_es-zh.md`, para no tener dos traducciones del mismo código.

## Hallazgos de datos (solo agregados, sin nombres)
- Semana del 01 al 06/12: las 24 personas con 5 días marcados promedian 45,5 h reales. Proyectado a 6 días, el promedio de las 26 personas con marcas es 54,7 h (estimado).
- 25 de 26 superan las 48 h, incluidas las 15 personas por RXH; el resultado no cambia con un refrigerio supuesto de 30 o de 45 min.
- Los 45 días con refrigerio marcado duraron menos de 45 min (mínimo legal). En los otros 76 días con solo dos marcas, el refrigerio no queda registrado.
- 4 de las 15 personas por RXH tienen tardanzas registradas, lo que es un indicio de subordinación.

## Pendientes de Izumi
1. **Modalidad por puesto:** ventas y almacén. Hisaki propone alternativas formales: régimen MYPE si AJI califica, plazo indeterminado con periodo de prueba, contrato por campaña o de temporada, y tiempo parcial solo para refuerzos. La decisión es de Izumi y del cliente.
2. **Datos del aviso:** monto del sueldo, horas de entrada y salida, distrito, vacantes por puesto, fecha límite y quién atiende el WhatsApp.
3. **Envío del reporte legal:** sigue en reserva hasta la revisión del abogado.

`[REVISIÓN LEGAL]` Todo lo referido a modalidad, presunción de laboralidad y regularización debe revisarlo un abogado colegiado antes de comunicarse al cliente.
