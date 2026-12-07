# Notas de Kira: tareo de diciembre de 2026 (01–07/12) — corporacion-aji

> Archivo interno. Solo incluye IDs del huellero y conteos; no contiene nombres ni datos personales.
> Script: `clientes/corporacion-aji/trabajo/kira_tareo_diciembre.py` (reproducible; solo lee los insumos).

## Resumen ejecutivo
- Mi tareo **cuadra al 100 % con el biométrico** en tardanzas (53 / 636 min), salidas tempranas con horario 19:30 (39 / 3 048 min) y días asistidos (131), en los 26 ID con marcas.
- Frente al TAREO_2026 de Izumi coinciden: días asistidos (131), total de días (133), faltas (1), SING (1) y exceso de refrigerio (41 min). Las diferencias en tardanzas (53 frente a 13) y en horas se deben a **datos que solo están en su libro de RR. HH.** (tolerancias por la huelga, una corrección y una salida por defecto) y a **dos criterios distintos** (horas brutas frente a netas y el tratamiento del 07/12).
- 07/12: jornada en curso. 3 ID con marca (19, 24 y 26) figuran con su entrada y «en curso», sin horas; 23 ID sin marca figuran como **PEND** (no es falta).
- Alertas para RR. HH.: 6 días con una sola marca (INC: ID 18 los 5 días y ID 9 el 01/12), 1 falta (ID 8, 01/12), 3 ID del biométrico sin ficha (17, 25 y 27) y fichas incompletas (ID 1 sin DNI; ID 14 y el trabajador NC, ambos en planilla y sin empresa).

## 1. Cómo interpreté el sistema de Izumi (PROCESAR_TAREO)
- **Hoja del mes (DICIEMBRE):** cabecera en las filas 4–6. Las columnas A–J son la ficha (N, EMPRESA, NOMBRES, ID, DNI, CONDICIÓN, PUESTO, FECHA INGRESO, FECHA CESE, HORARIO). Cada día ocupa 2 columnas, I (ingreso) y S (salida), con el día de la semana y la fecha combinados. Los totales van de BU a CR (24 columnas: ASIST … TOTAL DIAS). La leyenda está debajo de la tabla. Paneles inmovilizados en D7.
- **Celdas:** hora `HH:MM` o código del día. El `*` indica que la celda tiene una nota (comentario). Hora roja sobre fondo amarillo = tardanza injustificada; hora azul = tardanza justificada o dentro de la tolerancia; celda lila = asistencia registrada por RR. HH.
- **ASIST** = días a tiempo; **TARD.** = días con tardanza; **DIAS ASISTIDOS** = días con presencia; **TOTAL DIAS** = días evaluados (no cuenta DSO, PEND ni NC; sí cuenta SING).
- El libro de RR. HH. (CONTROL_ASISTENCIA_2026, que no tengo) aporta la ficha, las tolerancias especiales, las correcciones, las justificaciones y la «salida por defecto».
- **Tardanza:** sin tolerancia general y en minutos enteros desde las 09:30. Con tolerancia especial, los minutos se cuentan desde que esta termina.
- **Refrigerio:** se toma de la 2.ª a la 3.ª marca cuando hay 4. El exceso se cuenta sobre 30 min y los minutos son enteros.
- **Hallazgo:** la columna HORAS de la hoja del mes y RESUMEN_JEFES suman **horas brutas** (no descuentan el refrigerio marcado), aunque su BASE_DIARIA sí calcula HORAS_NETAS.
- **Día en curso:** Izumi asume la salida a las 19:30, suma las horas como provisionales y deja en blanco a quien no marcó.
- **Reporte para jefes:** PERSONAL tiene a todos y PLANILLA/RXH filtran por la columna CONDICIÓN de la ficha. Cada día se muestra en una celda «entrada↵salida». Al final van los totales (Asist., faltas y minutos de tardanza por quincena, Just.) y las «NOTAS DEL MES». Ahí, «Tard.» cuenta solo las tardanzas injustificadas.

## 2. Horario usado
- **Biométrico (confirmado en el .xls):** 09:30–19:30 todos los días laborables de martes a lunes. El domingo no tiene turno. La jornada es de 60:00 h en 6 días. En «Reporte de Excepciones», hora − retardo = 09:30 en los 53 casos y hora + salida temprana = 19:30 en los 39 casos.
- **Tareo de Kira:** entrada a las 09:30 sin tolerancia. La salida sale de la ficha: L-V 19:30 y sábado 18:00 (el ID 14: L-V 18:00 y sábado 13:00). El biométrico exige 19:30 también el sábado y al ID 14, por eso marca unas 90 «salidas tempranas» falsas cada sábado.
- **Domingo 06/12:** DSO. No hay feriados entre el 01 y el 07/12; el 08/12 y el 25/12 son feriados (D. Leg. 713; verificar el calendario oficial).
- **Normativa:** jornada máxima de 8 h diarias / 48 h semanales (Constitución, art. 25; D.S. 007-2002-TR). El horario de la ficha suma 58,5 h de permanencia semanal (≈ 55,5 h sin refrigerio). El exceso sería sobretiempo (+25 % / +35 %, D.S. 007-2002-TR, art. 10). Verificar la vigencia.

## 3. Códigos
Uso los mismos de Izumi: ASIST, TARD., FALTA, FJ, SING, CESADO (CES), DSO, FER, FERL, DSC, DNL, VAC, DM, LCG, LSG, LPM, LPP, DC, SUSP, OTRO, INC, REV, NC y PEND. En este periodo solo aparecen ASIST, TARD., FALTA, SING, DSO, INC, NC, PEND y «en curso».
- **«en curso» (07/12):** el ID marcó la entrada y la jornada no ha terminado. Cuenta como día asistido, pero sin horas ni salida hasta la siguiente descarga.
- **PEND (07/12):** todavía no hay marca. No es falta.
- **INC:** una sola marca en un día cerrado (antes de la mitad del horario se toma como entrada; después, como salida). Cuenta como día asistido con 0 horas y genera una alerta.

## 4. Cuadre contra el «Reporte Estadístico» del biométrico
| Concepto | Kira | Biométrico | Resultado |
|---|---|---|---|
| Tardanzas (cantidad / min) | 53 / 636 | 53 / 636 | OK en los 26 ID |
| Salidas tempranas con horario 19:30 (cant. / min) | 39 / 3 048 | 39 / 3 048 | OK en los 26 ID |
| Días asistidos (real) | 131 | 131 | OK en los 26 ID |
| Faltas | 1 | 43 | Diferencia explicada |

- **Faltas (43 frente a 1):** 23 corresponden a ID sin marca el 07/12, que el equipo cuenta como falta y yo dejo en PEND. Otras 18 son de los ID 17, 25 y 27 (6 días cada uno): están en el equipo, no están en la ficha y no tienen marcas, así que quedan fuera del tareo y en ALERTAS. Una es del ID 10 el 01/12, que fue antes de su ingreso (SING). La restante es la del ID 8 el 01/12, la única que coincide.
- **Salidas tempranas con el horario de la ficha:** son 11 / 187 min (ID 19: 2 / 164; ID 26: 2 / 16; ID 24: 5 / 5; ID 4 y 23: 1 / 1). Las 28 restantes del equipo son sábados a las 18:00 y salidas del ID 14 según su propio horario.
- **Horas:** el equipo solo cuenta las horas dentro de la ventana de 09:30 a 19:30 y da 0 h en los días con una sola marca (ID 18 = 0:00). No es comparable con las horas de presencia, así que solo lo dejo como referencia.

## 5. Diferencias con el método de Izumi (hoja CUADRE_IZUMI, por persona y por día)
| Causa | Días | ID | Efecto en Kira − Izumi |
|---|---|---|---|
| Tolerancias especiales de RR. HH. (01/12: 30 min; 02–04/12: 15 min; motivo: huelga) que no están en el .dat ni en el .xls | 48 | 21 ID | +40 días TARD., +485 min de tardanza |
| Tardanzas justificadas por RR. HH. | 3 | 28 | +82 min injustificados |
| Corrección manual (entrada olvidada) | 1 | 9 | ASIST → INC, −9,92 h |
| «Salida por defecto» (el ID solo marca la entrada) | 5 | 18 | ASIST → INC, −48,98 h |
| 07/12 provisional (Izumi asume la salida a las 19:30) | 3 | 19, 24, 26 | −31,99 h |
| HORAS de Izumi = brutas; Kira = netas (descuenta el refrigerio marcado) | — | 10 ID con 4 marcas | −22,68 h |
| Redondeo diario de Izumi frente al redondeo final de Kira | — | varios | ±0,01 h |

Totales: ASIST 72 frente a 118; TARD. 53 frente a 13; minutos de tardanza 636 frente a 151 (69 injustificados en Izumi); horas netas 1 148,85 frente a las 1 262,43 de Izumi (brutas). Mis horas brutas suman 1 171,53 h; la diferencia de −90,9 h se explica por la corrección, la salida por defecto y el 07/12.

## 6. Dudas para Izumi
1. ¿Aplico las tolerancias especiales del 01/12 (30 min) y del 02 al 04/12 (15 min)? Si me pasa el libro CONTROL_ASISTENCIA (o las fechas y minutos), se cargan en `TOLERANCIAS_ESPECIALES` y el tareo replica sus tardanzas.
2. ¿El ID 18 está autorizado a marcar solo la entrada? ¿Asumo la salida a las 19:30, como su sistema, o la dejo en INC hasta que haya corrección?
3. ¿HORAS debe ser bruta o neta? El refrigerio no forma parte de la jornada salvo pacto (D.S. 007-2002-TR, art. 7). Recomiendo netas.
4. El sábado, ¿es hasta las 18:00 (ficha) o hasta las 19:30 (biométrico)? Conviene alinear el equipo para que deje de reportar salidas tempranas falsas.
5. Los ID 17, 25 y 27 siguen activos en el huellero sin marcas: ¿cesaron? Si es así, dar de baja (y revisar la baja en T-Registro si estaban en planilla).
6. Completar fichas: DNI del ID 1; empresa empleadora del ID 14 y del trabajador NC (ambos en planilla).
7. El horario supera las 48 h semanales y 15 personas son RXH con horario y control de asistencia, lo que es un indicio de subordinación. Sugiero que Legal (Hisaki) lo revise.
8. Al ID 10 se le aplicaron 3 marcas el 02/12 (sin refrigerio descontado). ¿Se registra la marca faltante?
