# Rótulos bilingües ES / 中文 (zh-CN): tareo y reporte para jefes — corporacion-aji

**Elaborado por:** Kira (Sala Planillas y Nómina) · **Fecha:** 2026-12-07 · **Para revisión de:** Itachi (Sala Idiomas y Coordinación)
**Estado:** revisado por Itachi (`itachi_revision-rotulos-kira.md`, sección 4). Sus 8 cambios están aplicados en la **v4**; la v3 se conserva sin cambios.
**Origen:** respuesta a la sección 2.6 del acta `itachi_acta-coordinacion_2026-12-07.md` (dudas `[CONSULTAR PLANILLAS]`).
**Dónde se aplica:** `kira_tareo_diciembre.py --bilingue`, bloque `ROTULOS_ZH` / `CODIGOS_ZH` (un solo diccionario). Si Itachi corrige un término, se cambia **solo ahí** y en esta tabla, y se vuelve a generar el Excel.

> Archivo interno sin datos personales: no contiene nombres, DNI ni sueldos.

## Resumen ejecutivo
1. Confirmé los **24 códigos del día** con la hoja `LISTAS` de `CONTROL_ASISTENCIA_2026.xlsx`, que es la leyenda oficial del libro de RR. HH. Las dudas del acta quedan resueltas en la tabla 1.
2. **Correcciones a la propuesta preliminar:** FALTA es *injustificada* (旷工, no el genérico 缺勤); FER es feriado **no laborado** (节假日休息, no solo «feriado»); LCG/LSG son **licencias** (permisos) con o sin goce, distintas de las vacaciones (带薪事假 / 无薪事假); VAC se alinea con el glosario n.º 14 (带薪年假). DSO (每周休息日), SING (尚未入职) y FJ (有正当理由的缺勤) se confirman.
3. En las celdas **se conservan los códigos** (ASIST, TARD., F, en curso…). El chino va en encabezados, nombres de hoja, leyenda, la hoja nueva **CODIGOS 代码说明** y las notas fijas.
4. Pendientes para Itachi: revisar los términos marcados `[REVISAR ITACHI]` y confirmar si la gerencia ya tiene palabras propias para «planilla» y «tareo» (glosario n.º 1 y 18).

---

## 1. Códigos del día (confirmados con CONTROL_ASISTENCIA → LISTAS)

| Código | Significado ES (LISTAS) | Acta 2.6 (preliminar) | Propuesta 中文: encabezado / leyenda | Nota |
|---|---|---|---|---|
| ASIST | Asistió a tiempo | 按时出勤 | 按时出勤 / 按时出勤 | Confirmado. «Asist.» del reporte para jefes es otra cosa: días asistidos (出勤天数). |
| TARD. | Tardanza | 迟到 | 迟到 / 迟到 | Confirmado. El código se mantiene aunque la tardanza esté justificada. |
| FALTA | **Falta injustificada** | 缺勤 | **旷工** / 旷工（无正当理由缺勤） | **Corregido.** 缺勤 (glosario n.º 24) es cualquier inasistencia; FALTA es solo la injustificada. 旷工 es el término habitual en los registros de asistencia chinos. En el reporte para jefes se ve como «F». `[REVISAR ITACHI]` |
| FJ | Falta justificada | 有正当理由的缺勤 `[CONSULTAR]` | 有理由缺勤 / 有正当理由的缺勤（已获准） | **Confirmado.** Se registra en BASE_INCIDENCIAS. Hay un manejo interno: a veces RR. HH. la anula y se queda en FALTA. |
| SING | Sin ingreso (aún no entraba) | 尚未入职 `[CONSULTAR]` | 尚未入职 / 尚未入职（该日早于入职日期） | **Confirmado.** Días del mes anteriores a la fecha de ingreso del periodo. No es falta. |
| CESADO | Ya cesó (en la cuadrícula se ve como CES) | — | 已离职 / 已离职（表格中显示为 CES） | Días posteriores al cese. Nunca es falta. |
| DSO | **Descanso semanal (domingo)** | 每周休息日 `[CONSULTAR]` | 周休日 / 每周休息日（按排班；H1/H2 为周日） *(v4)* | **Confirmado** (glosario n.º 28). Es el día de descanso del horario: para H1 y H2, el domingo. El libro permite también sábado o lunes. |
| FER | **Feriado no laborado** | 法定节假日 | **节假日休息** / 节假日休息（未上班） | **Corregido.** El código indica que no se trabajó. Además, CALENDARIO_FERIADOS incluye feriados de empresa y regionales, que no son todos «法定». |
| FERL | Feriado laborado (sin canje) | — `[CONSULTAR]` | 节假日上班 / 节假日上班（未调换） | Se trabajó el feriado y no se canjeó. Puede generar descanso compensatorio (DC) o pago. |
| DSC | Descanso por canje de feriado | — `[CONSULTAR]` | 调换休息日 / 节假日调换后的休息日 | Fecha a la que se trasladó el descanso de un feriado canjeado (p. ej. 08/12 → 24/12). |
| DNL | Día no laborable adoptado por la empresa | — `[CONSULTAR]` | 公司非工作日 / 政府宣布、公司决定适用的非工作日 *(v4)* | Día no laborable que declara el Gobierno y la empresa decide acoger (decisión «SE ACOGE»). |
| VAC | Vacaciones | 年假 | 年假 / **带薪年假** | Se alinea con el glosario n.º 14 (D. Leg. 713). |
| DM | Descanso médico | 病假 | 病假 / 病假（医疗休假） | Confirmado (glosario n.º 30). |
| LCG | **Licencia con goce** | 带薪假 `[CONSULTAR]` | **带薪事假** / 带薪事假（经公司批准的带薪准假；非年假、非病假） *(v4)* | **Precisado.** Es un permiso de día completo con remuneración, distinto de las vacaciones y del descanso médico. 带薪假 a secas se confunde con 带薪年假. `[REVISAR ITACHI]` |
| LSG | **Licencia sin goce** | 无薪假 `[CONSULTAR]` | **无薪事假** / 无薪事假（经公司批准的无薪准假，当日不计工资） *(v4)* | **Precisado** (mismo criterio que LCG). `[REVISAR ITACHI]` |
| LPM | Licencia por maternidad | — `[CONSULTAR]` | 产假 / 产假 | — |
| LPP | Licencia por paternidad | — `[CONSULTAR]` | 陪产假 / 陪产假 | — |
| DC | Descanso compensatorio (por feriado trabajado) | — `[CONSULTAR]` | 补休 / 补休（节假日上班的补偿休息） | No confundir con DSC: DC compensa un feriado **trabajado**; DSC es el traslado de un feriado **canjeado**. |
| SUSP | Suspensión | — `[CONSULTAR]` | 停职 / 停职 | El libro no indica si es con o sin goce. En el glosario, n.º 43 = 无薪停职 (suspensión sin goce). Se deja el término general. |
| OTRO | Otra incidencia de día completo | — | 其他全天事项 / 其他全天事项 | — |
| INC | Marca incompleta (una sola marca) | 打卡不完整 | 打卡不完整 / 打卡不完整（仅一次打卡） | Confirmado. |
| REV | **Revisar (no vino en feriado canjeado)** | — `[CONSULTAR]` | 待核查 / 待核查（调换节假日当天未到岗） | **No es una revisión genérica:** se usa cuando el feriado se canjeó (era día laborable) y la persona no marcó. |
| NC | No controla asistencia (no marca) | — `[CONSULTAR]` | 免考勤 / 免考勤（不打卡） | `CONTROLA_ASISTENCIA = NO` en PERIODOS_LABORALES. |
| PEND | Pendiente de carga | 待导入 | 待导入 / 待导入（今日尚无打卡，非缺勤） | Confirmado. En el corte del 07/12, es quien aún no marca: **no es falta**. |

**Convenciones de la cuadrícula** (no son códigos del libro, pero aparecen en las celdas):

| Marca | Significado ES | 中文 |
|---|---|---|
| I / S | Ingreso (1.ª marca) / Salida (última marca) | 上班打卡 / 下班打卡 |
| HH:MM* | La celda tiene nota | 单元格有备注（鼠标悬停查看） |
| en curso / curso | Jornada de hoy aún no termina | 当日上班中（下班时间和工时为暂定） |
| F | Falta injustificada (reporte para jefes) | 旷工（主管报告中的写法） |
| CES | = CESADO | 已离职 |
| (vacía) | Día que aún no ocurre o PEND | 尚未到来的日期或 PEND |

Nota: en BASE_INCIDENCIAS también aparece el código **NOTA**, que es un registro informativo y no un código del día. No se muestra en el tareo, por eso no se traduce.

## 2. Nombres de hoja (formato «ES 中文», máx. 31 caracteres)

| Libro | Hoja ES | 中文 |
|---|---|---|
| Tareo | LEEME | 说明 |
| Tareo | DICIEMBRE | 12月 |
| Tareo | RESUMEN_JEFES | 主管汇总 |
| Tareo | ALERTAS | 预警 |
| Tareo | BASE_DIARIA | 每日明细 |
| Tareo | BASE_MARCACIONES | 打卡记录 |
| Tareo | CUADRE_BIOMETRICO | 考勤机核对 |
| Tareo | CUADRE_IZUMI | 与Izumi核对 |
| Tareo | SUPUESTOS | 计算假设 |
| Ambos | CODIGOS (nueva) | 代码说明 |
| Reporte | PLANILLA | 在册员工 |
| Reporte | RXH | 劳务费人员 |
| Reporte | PERSONAL | 全体人员 |

## 3. Encabezados de columna (formato «ES↵中文»)

**Ficha:** N 序号 · EMPRESA 公司 · APELLIDOS Y NOMBRES 姓名 · ID 考勤号 · DNI 身份证号 · CONDICION 用工类型 · PUESTO 岗位 · FECHA INGRESO 入职日期 · FECHA CESE 离职日期 · HORARIO 上下班时间 (glosario n.º 102).
**Días:** Lunes 周一 … Domingo 周日. En el reporte para jefes: «1↵M↵二» (día, inicial en ES, día de la semana en chino).
**Totales del tareo:** los códigos llevan el 中文 de encabezado de la tabla 1, más MIN TARD. 迟到分钟数 · MIN INJUST. 未获批迟到分钟 · HORAS 毛工时 *(v4)* · HORAS NETAS 净工时 · EXC. REF. (MIN) 用餐超时（分钟） · DIAS ASISTIDOS 出勤天数 · TOTAL DIAS 统计天数 *(v4)*.
**RESUMEN_JEFES:** Personal del mes 本月人员 · Días asistidos 出勤天数 · Faltas 旷工天数 *(v4)* · Tardanzas 迟到次数 · Horas totales / HORAS TOTALES 总毛工时 *(v4)* · Minutos de retardo 迟到分钟数 · OTRAS AUSENCIAS 其他缺勤 · OBSERVACIONES 备注 · SUBTOTAL PLANILLA 在册员工小计 · SUBTOTAL RXH 劳务费人员小计 · TOTAL 合计 · PARA ATENCION 需关注.
**Reporte para jefes (totales):** Asist. 出勤天数 · Faltas 1-15 / 16-fin / MES 旷工 1-15日 / 16日-月末 / 全月 · Tard. 未获批迟到次数 · Min. tard. 1-15 / 16-fin / MES 迟到分钟 1-15日 / 16日-月末 / 全月 · Just. 获批迟到次数 · NOTAS DEL MES 本月备注. En este reporte, «Tard.» y «Min. tard.» cuentan solo las tardanzas **injustificadas**; lo dice la nota fija.
**ALERTAS:** FECHA 日期 · TIPO 类型 · ID_PERIODO 任职期编号 · APELLIDOS_Y_NOMBRES 姓名 · ID_HUELLERO 考勤号 · DETALLE 详情 · QUE_HACER 处理建议. Tipos de alerta (en la celda, «ES / 中文»): UNA SOLA MARCA 仅一次打卡 · 3 MARCAS 三次打卡 · SALIDA ANTICIPADA 早退 · EXCESO DE REFRIGERIO 用餐超时 · CORRECCION APLICADA 已应用更正 · SALIDA POR DEFECTO 默认下班时间 · JORNADA EN CURSO 当日上班中 · DIAS SEGUIDOS SIN MARCAS 连续多日无打卡 · SIN ID DE HUELLERO 无考勤号 · FICHA INCOMPLETA 档案不完整 · DIA PENDIENTE 当日待导入 · ID SIN PERIODO VIGENTE 考勤号无有效任职期 · ID_PERIODO NO EXISTE 任职期编号不存在 · REGLA POR CONFIRMAR 规则待确认 · HORARIO > 48 H 排班超过每周48小时.
**BASE_DIARIA / BASE_MARCACIONES:** FECHA 日期 · MES 月份 · QUINCENA 半月 · DIA 星期 · CODIGO 代码 · ENTRADA 上班打卡 · SALIDA_REFRIGERIO 用餐开始 · RETORNO_REFRIGERIO 用餐结束 · SALIDA 下班打卡 · N_MARCAS 打卡次数 · HORAS_BRUTAS 毛工时 · REFRIGERIO_MIN 用餐分钟 · EXCESO_REFRIGERIO_MIN 用餐超时分钟 · HORAS_NETAS 净工时 · MIN_TARDANZA_REAL 实际迟到分钟 · MIN_JUSTIFICADOS 获批迟到分钟 · MIN_INJUSTIFICADOS 未获批迟到分钟 · SALIDA_ANTICIPADA_MIN 早退分钟 · SALIDA_ANTIC_MIN_HORARIO_BIOMETRICO 早退分钟（考勤机排班） · ORIGEN 来源 · OBSERVACION 说明 · NOTAS 备注 · PERMISO_MIN_CON_GOCE / SIN_GOCE 带薪 / 无薪请假分钟 · IMPORTE_REFERENCIAL 参考扣款（S/） · HORA 时间 · ARCHIVO 文件 · DESCARTADA 已剔除 · MOTIVO 原因 · VERIFICACION 验证方式 · ESTADO 状态 · OTRO 其他 · LINEA_DAT .dat行号.
**CUADRE_BIOMETRICO / CUADRE_IZUMI:** columnas «concepto + fuente», p. ej. TARD CANT KIRA 迟到次数（Kira）, TARD CANT BIO 迟到次数（考勤机）, FALTAS BIO 缺勤（考勤机）, ASIST IZ 按时出勤（Izumi）, … DIF 差异. Usan los mismos términos de arriba (lista completa en `ROTULOS_ZH`).

Revisión de Itachi (v4): TOTAL DIAS = 统计天数 (antes 计入天数); horas brutas = 毛工时 en todos los rótulos (antes 工时（毛）). Las columnas IZ/K/DIF de CUADRE_IZUMI usan los mismos valores. Kuro también los usa en su cuadre (C-07 旷工天数, C-08 毛工时).

## 4. Notas fijas traducidas
- Títulos de cada hoja: «ES  |  中文» en la misma línea (p. ej. «TAREO DICIEMBRE 2026  |  2026年12月考勤汇总表»).
- Estado de carga: «CARGA PARCIAL (hasta 07/12) - 07/12 jornada en curso» = 部分导入（截至 07/12）- 07/12 当日上班中.
- Leyenda bajo la hoja del mes: cada descripción en ES tiene debajo su línea en chino. Nota de colores: 红字黄底的时间 = 迟到（未获批）…
- Reporte para jefes: la fila 3 traduce la fila 2 (datos hasta, carga parcial, colores, «curso», *) y aclara que Tard./Min. tard. son solo tardanzas no aprobadas.
- RESUMEN_JEFES «PARA ATENCION 需关注»: cada línea en ES va seguida de su línea en chino. Los nombres no se traducen.
- **No se traducen** (son contenido, no rótulos): los valores largos de LEEME, los 16 criterios de SUPUESTOS, el DETALLE y el QUE_HACER de ALERTAS, las notas por persona (NOTAS DEL MES, comentarios de celda) y las causas de los cuadres. Una línea bilingüe lo explica en LEEME y en SUPUESTOS. Si la gerencia lo pide, se pueden pasar a Itachi como traducción aparte.

## 5. Fuente y formato
- Las celdas con chino usan **«Microsoft YaHei» (微软雅黑)**, que viene con Windows desde Vista y con Office. Si el equipo no la tiene (Mac o Linux), Excel/LibreOffice la reemplaza por otra fuente CJK (PingFang, WenQuanYi…), sin errores. Los datos (horas, IDs, nombres) siguen en Calibri. `[VALIDAR]` abrir el v3 en una PC de la gerencia.
- Anchos: el script calcula el ancho de la línea china (1 carácter chino ≈ 2 caracteres latinos) y el alto de fila por envoltura. Lo revisé con una vista en PDF (LibreOffice) del reporte para jefes, la hoja del mes, RESUMEN_JEFES y CODIGOS: el chino no se corta.

## 6. Preguntas para Itachi
1. ¿Aprueba 旷工 para FALTA (y «F»), o prefiere 无故缺勤 por ser más neutro?
2. LCG / LSG: ¿带薪事假 / 无薪事假, o 带薪假 / 无薪假 con una nota que diga «no es vacación»?
3. ¿La gerencia ya usa sus propios términos para «planilla» (在册), «tareo» (考勤汇总表) y «RXH» (劳务费人员)? Si es así, se adoptan los suyos y se regenera el v3.
4. ¿Se traduce también SUPUESTOS (16 criterios) o basta con la línea que explica que está en español?
