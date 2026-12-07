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

---

# v2: tareo con el libro CONTROL_ASISTENCIA de RR. HH. (07/12/2026)

> Script: `kira_tareo_diciembre.py --modo v2` (por defecto). `--modo v1` vuelve a generar la v1 sin cambios; la verifiqué hoja por hoja y solo cambian la fecha y hora de proceso.
> Salidas: `entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v2.xlsx` y `..._reporte-asistencia-jefes-kira_v2.xlsx` (misma estructura que la v1). Cuadre de Kuro: `..._cuadre-tareo-kuro_v2.xlsx`.

## Resumen ejecutivo
- **Coincidencia con el TAREO_2026 de Izumi: 75,7 % (v1) → 100 % (v2)** en código y en celdas I/S (189 celdas, 27 trabajadores, del 01 al 07/12). No queda ninguna diferencia.
- Las sumas de control cuadran al 100 %: días asistidos 131, ASIST 118, TARD. 13, minutos de tardanza 151 (69 injustificados), faltas 1, SING 1, exceso de refrigerio 41 min, total de días 133 y HORAS 1 262,43 h. También cuadra por trabajador.
- El reporte para jefes v2 coincide al 100 % con el reporte de Izumi en PERSONAL, PLANILLA y RXH (Asist. 131, Tard. injustificadas 10, Min. tard. 69, Just. 3).
- BASE_DIARIA campo por campo (entrada, refrigerio, salida, n.º de marcas, horas brutas y netas, tardanza real, justificada e injustificada, salida anticipada, permisos, importe, origen): coincide en las 189 filas. Solo cambian las OBSERVACIONES, porque Kira agrega textos informativos (PEND, 3 marcas, salida por defecto, provisional).
- Al cuadre con el biométrico ya no le quedan diferencias sin explicar: la entrada corregida del ID 9 y la salida por defecto del ID 18 se identifican como datos de RR. HH. que el equipo no tiene.

## Reglas tomadas del CONTROL_ASISTENCIA
| Hoja | Regla aplicada |
|---|---|
| PERIODOS_LABORALES | Una fila por periodo que se cruza con el mes (27), ordenadas por nombre como en Izumi. Antes del ingreso: SING (ID 10, 01/12, que tiene un periodo nuevo desde el 02/12). Después del cese: CESADO, nunca FALTA. `CONTROLA_ASISTENCIA = NO`: NC. `SIN_MARCA_SALIDA = SI`: salida por defecto al fin del horario del día (ID 18: 19:30 de L-V y 18:00 el sábado). |
| CONFIGURACION_HORARIOS | Horario según el COD_HORARIO de cada persona. H1: L-V 09:30-19:30 y sábado 09:30-18:00. H2: L-V 09:30-18:00 y sábado 09:30-13:00. Descanso el domingo. Refrigerio máximo de 30 min. |
| CONFIGURACION_TARDANZAS | Se aplica la fila con la VIGENTE_DESDE más reciente. 01/12: 30 min, DESDE_ENTRADA (dentro de la tolerancia no hay tardanza). 02 al 04/12: 15 min, SOLO_EXCESO (solo cuentan los minutos que pasan de 15). Desde el 05/12: 0 min. Aplica a planilla y RxH. El importe referencial es de S/ 1 por minuto injustificado. |
| CONFIGURACION_GENERAL | Marcas repetidas: menos de 3 min (la v1 usaba 2). Alerta si hay 6 días laborables seguidos sin marcar. |
| BASE_JUSTIFICANTES | Si los minutos están vacíos, se justifican todos. El código sigue siendo TARD. aunque la tardanza esté justificada (ID 28: 82 min reales, 0 injustificados). |
| BASE_CORRECCIONES | Reemplaza solo la marca corregida, con ORIGEN = CORRECCION (ID 9, entrada del 01/12). La marca original se conserva en BASE_MARCACIONES. |
| BASE_INCIDENCIAS / BASE_PERMISOS | Las incidencias ANULADAS no se aplican; las vigentes ponen el código de día completo. Los permisos se informan en minutos con o sin goce y no anulan la tardanza. No hubo ninguna vigente del 01 al 07/12. |
| CALENDARIO_FERIADOS | NO SE LABORA = FER (si trabajó, FERL). SE CANJEA = día normal (sin marcas, REV) y en la fecha de canje, DSC. SE ACOGE = DNL. El 08 y el 09/12 se canjean por el 24 y el 26/12; el 25/12 es FER. |
| Día de corte (07/12) | Quien marcó entrada queda PROVISIONAL, con salida asumida al fin del horario, «en curso» en la cuadrícula y horas provisionales (como Izumi). Quien no marcó queda PEND, con la celda vacía. |
| HORAS | Igual que la columna HORAS de Izumi: horas **brutas** (salida − entrada), redondeadas por día y sumadas. Las **HORAS NETAS** (sin el refrigerio marcado) van en una columna aparte en la hoja del mes, en RESUMEN_JEFES y en BASE_DIARIA. Con 1 262,43 h brutas, las netas suman 1 239,74 h. |

## Diferencias que quedan
- **Frente al TAREO de Izumi: ninguna.** Las seis causas de la v1 quedaron resueltas con datos del CONTROL: tolerancias del 01 al 04/12, justificantes del ID 28, corrección del ID 9, salida por defecto del ID 18, día provisional del 07/12 y HORAS brutas.
- **Frente al biométrico (solo informativo, no es un error):** el equipo cuenta como falta el 07/12, que aquí es PEND, y el día SING del ID 10. Además, exige salida a las 19:30 también el sábado y al ID 14 (H2). Las tardanzas del equipo son brutas (sin tolerancia) y cuadran con la tardanza real de las marcas.

## Preguntas abiertas para Izumi
1. **Tolerancia del 02 al 04/12:** CONFIGURACION_TARDANZAS la aplica a todos, pero BASE_JUSTIFICANTES registra 4 tolerancias individuales del 02/12 «solo para quienes la solicitaron». Apliqué la regla general, como su TAREO. ¿Es general o individual?
2. **ID 19:** sale entre las 18:04 y las 18:12 (86 y 78 min de salida anticipada) y la ficha dice «con permiso del jefe», pero no hay ningún registro en BASE_PERMISOS. ¿Se registra el permiso?
3. **HORAS brutas o netas** para el pago por horas (RxH): ahora se informan las dos. El refrigerio no forma parte de la jornada salvo pacto (D.S. 007-2002-TR, art. 7).
4. **ID 17, 25 y 27:** tienen periodos cesados (18/11, 09/11 y 31/08) y siguen activos en el huellero. Hay que darlos de baja (y verificar la baja en T-Registro si eran de planilla).
5. **Fichas:** falta el DNI del periodo P036 (ID 1) y la empresa empleadora de P015 (ID 14) y P026 (NC), ambos en planilla.
6. **ID 10, 02/12:** tiene 3 marcas y se toman la primera y la última, sin descontar refrigerio. ¿Se registra la marca que falta?
7. Siguen vigentes las preguntas de la v1 sobre el sábado del biométrico (19:30 frente a 18:00 del horario), el horario de más de 48 h y los 15 RxH con control de asistencia (que revise Legal).

---

# v3: rótulos bilingües ES / zh-CN (07/12/2026)

> Script: `kira_tareo_diciembre.py --bilingue` (requiere `--modo v2`, que es el predeterminado). Sin `--bilingue` la salida sigue siendo la v2.
> Salidas: `entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v3.xlsx` y `..._reporte-asistencia-jefes-kira_v3.xlsx`. Cuadre de Kuro: `..._cuadre-tareo-kuro_v3.xlsx`.
> Tabla de rótulos para revisión de Itachi: `trabajo/kira_rotulos_es-zh.md`.

## Resumen ejecutivo
- La v3 tiene **los mismos datos que la v2**. Solo cambian los títulos, los nombres de hoja («DICIEMBRE 12月», «PERSONAL 全体人员»…), los encabezados «ES↵中文», la leyenda y las notas fijas. Además, cada libro trae la hoja nueva **CODIGOS 代码说明**. Los códigos de las celdas, los nombres, los ID y las horas no se traducen.
- **Cuadre de Kuro (TAREO_2026 vs. tareo v3): 100 % en código y 100 % en total** (189 celdas, 27 trabajadores, 0 diferencias). Sumas de control sin diferencias: días asistidos 131, ASIST 118, TARD. 13, minutos de tardanza 151, injustificados 69, faltas 1, SING 1, exceso de refrigerio 41, total de días 133 y HORAS 1 262,43.
- Reporte para jefes v3 contra el de Izumi (prueba fuera de entregables): 100 % en PERSONAL (189), PLANILLA (84) y RXH (105). Asist. 131, Tard. 10, Min. tard. 69, Just. 3.
- **Regresión:** generé el modo sin `--bilingue` en una carpeta temporal y lo comparé celda por celda (valor, estilo, anchos, altos, combinadas y comentarios) con la v2 entregada: **0 diferencias**, sin contar la fecha y hora de proceso.

## Códigos confirmados con CONTROL_ASISTENCIA (hoja LISTAS)
Respondí las dudas `[CONSULTAR PLANILLAS]` del acta (sección 2.6) en `kira_rotulos_es-zh.md`. Cambios frente a la propuesta preliminar:
- FALTA = falta **injustificada**, con 旷工 en lugar de 缺勤.
- FER = feriado **no laborado**, con 节假日休息.
- LCG / LSG = **licencias** (permisos) con o sin goce, con 带薪事假 / 无薪事假, para no confundirlas con las vacaciones.
- VAC = 带薪年假, igual que el glosario n.º 14.
- Se confirman: DSO = descanso semanal (domingo en H1/H2); SING = día anterior al ingreso; FJ = falta justificada. REV no es una revisión genérica: se usa cuando no vino en un feriado canjeado. DC (feriado trabajado) es distinto de DSC (canje).

## Cómo funciona el modo bilingüe
- **Diccionario único:** `ROTULOS_ZH`, `CODIGOS_ZH`, `CONVENCIONES_ZH` y `LEEME_HOJAS_ZH`, en el bloque «RÓTULOS BILINGÜES» del script. `B()` arma «ES↵中文» y `HOJA()` arma «ES 中文». Si falta una traducción, la consola lo indica en «Rotulos sin traduccion» (hoy no falta ninguna).
- **Fuente:** las celdas con chino usan «Microsoft YaHei». Si el equipo no la tiene, Excel la reemplaza por otra fuente CJK. Los datos siguen en Calibri. `[VALIDAR]` abrir el archivo en una PC de la gerencia.
- **Anchos:** `ajustar_bilingue()` ensancha la columna para la línea china (1 carácter chino ≈ 2 latinos, con tope; el resto envuelve) sin partir palabras de hasta 12 letras en español, y sube el alto de la fila. Lo revisé en una vista PDF con LibreOffice.
- No se tradujeron los textos largos de criterio (valores de LEEME, SUPUESTOS, detalle de ALERTAS, notas por persona). LEEME y SUPUESTOS lo indican en una línea bilingüe.

## Cambio en el comparador de Kuro (`kuro_comparar_tareos.py`, retrocompatible)
- El comparador original no reconocía la v3 (código 3: «No se encontro una hoja de tareo»), porque la hoja se llama «DICIEMBRE 12月» y los encabezados tienen chino.
- Agregué `norm_enc()`, que lee encabezados y nombres de hoja **sin la parte en chino**. Se usa en: elección de hoja (también con `--hoja-cand PERSONAL` → «PERSONAL 全体人员»), fila de encabezado, columnas de totales, fila I/S y BASE_DIARIA. Los datos (nombres, códigos, horas) se siguen normalizando igual que antes.
- **Prueba de retrocompatibilidad:** comparé el comparador original con el modificado sobre la v2 (tareo y reporte para jefes): salidas idénticas, 0 diferencias.
- Solo se generó un cuadre nuevo (`_cuadre-tareo-kuro_v3.xlsx`). Las pruebas se hicieron fuera de `entregables/`. Los cuadres v1 y v2 se conservan porque corresponden a versiones anteriores ya entregadas.

## Pendientes
- Itachi debe revisar los términos marcados `[REVISAR ITACHI]` en `kira_rotulos_es-zh.md` (旷工, 带薪事假 / 无薪事假, 考勤号, 计入天数, 毛工时 / 净工时, 用工类型) y confirmar si la gerencia ya usa sus propios términos para «planilla», «tareo» y «RXH». Si hay cambios, se editan en el diccionario y se genera un v4 (no se sobrescribe el v3 ya enviado).
- Siguen abiertas las preguntas de la v2 para Izumi (tolerancia general o individual del 02 al 04/12, permiso del ID 19, horas brutas o netas, baja de los ID 17, 25 y 27, fichas de P036, P015 y NC, ID 10 con 3 marcas).

---

# v4: rótulos corregidos por Itachi (07/12/2026)

> Script: `kira_tareo_diciembre.py --bilingue` (sufijo por defecto `--version-bilingue v4`). Si la salida ya existe, el script se detiene y no la sobrescribe; por eso un nuevo intento de generar la v3 se rechazó y la v3 quedó intacta (checksum verificado).
> Salidas: `entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v4.xlsx`, `..._reporte-asistencia-jefes-kira_v4.xlsx` y el cuadre de Kuro `..._cuadre-tareo-kuro_v4.xlsx`.

## Cambios aplicados (itachi_revision-rotulos-kira.md, sección 4)
1. TOTAL DIAS: 计入天数 → **统计天数** (también en las columnas IZ/K/DIF de CUADRE_IZUMI).
2. Leyenda LCG → 带薪事假（经公司批准的带薪准假；非年假、非病假）.
3. Leyenda LSG → 无薪事假（经公司批准的无薪准假，当日不计工资）.
4. «Faltas» (RESUMEN_JEFES) → 旷工天数.
5. Leyenda DSO → 每周休息日（按排班；H1/H2 为周日）.
6. Leyenda DNL → 政府宣布、公司决定适用的非工作日.
7. HORAS → 毛工时 (también IZ/K/DIF).
8. Horas totales / HORAS TOTALES → 总毛工时.

Busqué estos valores en los textos fijos del script (leyenda de colores, LEEME, notas): no aparecían en ningún otro lugar. Los datos no cambiaron.

## Control v4
- Entre la v3 y la v4 solo cambian los 8 rótulos, el número de versión en LEEME y la fecha y hora de proceso. Son 27 celdas en el tareo y 10 en el reporte para jefes.
- En ninguno de los dos libros aparecen 计入天数, 工时（毛） ni «旷工(». Quedan usos legítimos de 旷工 con paréntesis de ancho completo: leyenda de FALTA 旷工（无正当理由缺勤）, columnas «旷工（Kira）/（Izumi）/（差异）» y la nota «不记为旷工（PEND）».
- La hoja CODIGOS 代码说明 tiene los 24 códigos en ambos libros, más 7 convenciones.
- Las leyendas de LCG y LSG caben: la columna C de CODIGOS mide 40,8, y los textos ≈ 40,3 y 38,6. En la hoja del mes, el texto de LCG termina antes de la columna de LSG. Lo verifiqué en una vista PDF.
- **Cuadre de Kuro (TAREO_2026 vs. tareo v4): 100 % en código y 100 % en total** (189 celdas, 27 ID + NC, 0 diferencias, 0 «REVISAR»). Sumas: días asistidos 131, ASIST 118, TARD. 13, minutos de tardanza 151, injustificados 69, faltas 1, SING 1, exceso de refrigerio 41, total de días 133 y HORAS 1 262,43.
- Reporte para jefes v4 contra el de Izumi (prueba fuera de entregables): 100 % en PERSONAL, PLANILLA y RXH.
- Sin `--bilingue` la salida sigue idéntica a la v2: 0 diferencias.
- Solo se generó un cuadre nuevo, el v4. Las pruebas quedaron en una carpeta temporal.
