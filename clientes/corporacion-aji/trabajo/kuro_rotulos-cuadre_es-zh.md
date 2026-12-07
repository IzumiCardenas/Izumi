# Rótulos fijos del Excel de cuadre de tareo (ES / 中文) — 考勤汇总表核对 Excel 固定标签（西中对照）

> **Idioma 语言：** español + 简体中文（zh-CN） · **Documento fuente 源文件：** `trabajo/kuro_rotulos-cuadre_es.md` (Kuro, 2026-12-07) · **Fecha 翻译日期：** 2026-12-07 · **Traductor 译者：** Itachi（语言与协调部）
> **重要说明：** 西班牙语版本是在秘鲁具有法律效力的唯一版本；本译文仅供参考。
> *La versión en español es la única válida para efectos legales en el Perú; esta traducción es referencial.*
> **[N. del T. 译注]**
> 1. Se completó la columna «中文» de las tablas 1 a 8 y del anexo J (107 claves). El resto del texto queda en español porque es una nota de trabajo para Kuro; el chino solo se carga en su `ROTULOS_ZH`.
> 2. Las variables entre llaves (`{ref}`, `{cand}`, `{n}`, `{pct}`, `{desde}`, `{hasta}`, `{nivel}`, `{hoja}`, `{a}`, `{b}`) **no se traducen** y se mantienen idénticas. En R-05, el `\|` es el separador escapado de Markdown: en el Excel se escribe `|`.
> 3. Los términos siguen el glosario del cliente (bloque J, n.º 148-167) y la revisión de rótulos de Kira (`trabajo/itachi_revision-rotulos-kira.md`): 考勤号, 姓名, 用工类型, 上班打卡 / 下班打卡, 旷工天数, 毛工时 (C-08 ya usa la forma unificada de la v4 de Kira), 核对 = cuadre.
> 4. «Trabajador» se traduce como 人员 y no como 员工, porque el cuadre también incluye al personal RXH, que no está en planilla.
> 5. **REVISAR = 需复核** (no 待核查, que es el código REV de Kira). OK / REVISAR / MARCA / SIN BASE / SIN COLUMNA / PEND / EN CURSO / ID / NOMBRE / SIN-ID **se conservan en la celda**. El chino de T-23, T-24, T-31, S-13, S-14 y V-01 a V-05 es para la leyenda o las notas.
> 6. Nombres de hoja «ES 中文» (sin tildes, como en el script): «Resumen 汇总» (10), «Diferencias 差异明细» (16), «Totales 合计» (10), «Notas metodologicas 方法说明» (24). Todos están por debajo de 31 caracteres. Anexo J: el nombre más largo, «ALERTAS_RXH 劳务费人员预警», tiene 19.

**Elaborado por:** Kuro (Sala Analítica y BI) · **Fecha:** 2026-12-07 · **Para:** Itachi (Sala Idiomas y Coordinación)
**Origen:** acta `itachi_acta-coordinacion_2026-12-07.md`, sección 2.5 (`[CONSULTAR ANALÍTICA]`: «enviar la lista de textos fijos, sin datos»).
**Excel al que se aplica:** `entregables/AAAA-MM-DD_corporacion-aji_cuadre-tareo-kuro_vN.xlsx`, que genera `trabajo/kuro_comparar_tareos.py`.

> Este archivo **no contiene datos**: no hay nombres, DNI, horas, IDs ni resultados. Solo hay textos fijos y variables entre llaves (`{ref}`, `{n}`…), que el script rellena y que **no se traducen**.

## Resumen ejecutivo
1. El Excel de cuadre tiene **4 hojas** y **unos 85 textos fijos**: nombres de hoja, títulos, 5 líneas de resumen ejecutivo, encabezados de columna, conceptos de totales, estados del semáforo y 9 notas metodológicas.
2. **Propuesta de alcance:** traducir todo lo de las tablas 1 a 6. Para la gerencia basta con la hoja *Resumen*. Las demás hojas (Diferencias, Totales, Notas) las usan sobre todo Kira y RR. HH., pero sus encabezados son pocos y conviene que el libro sea bilingüe completo. `[VALIDAR con Izumi]`
3. **Formato propuesto (igual que Kira):** nombre de hoja «ES 中文»; encabezado de columna «ES↵中文»; líneas largas (resumen y notas) con la línea en chino **debajo** de la española. Los **códigos se conservan** en las celdas (ASIST, TARD., PEND, OK…) y se explican en la leyenda.
4. Hoy el script escribe los textos **sin tildes** (herencia del código). La columna «ES corregido» trae la versión con tildes que usaré como texto oficial. Itachi traduce desde esa columna.
5. Los códigos del día (ASIST, TARD., FALTA, DSO, PEND, INC…) **no se repiten aquí**: se usan los de `kira_rotulos_es-zh.md` (tabla 1), para que haya un solo término por código en toda la oficina.

**Cómo devolver la traducción:** completar la columna «中文» de cada tabla (o en un archivo `trabajo/itachi_rotulos-cuadre_zh.md` con la misma clave). Yo la cargo en un diccionario `ROTULOS_ZH` del comparador y regenero el cuadre como nueva versión. *Nota:* Kira está modificando hoy `kuro_comparar_tareos.py` para que lea los Excel bilingües. La carga de rótulos se hará **después**, coordinada con ella, sin tocar su cambio.

---

## 1. Nombres de hoja (máx. 31 caracteres en total, sumando ES + 中文)

| Clave | ES actual | ES corregido | Nota para traducir | 中文 |
|---|---|---|---|---|
| H-01 | Resumen | Resumen | Hoja principal para la gerencia | 汇总 |
| H-02 | Diferencias | Diferencias | Lista de días en los que los dos tareos no coinciden | 差异明细 |
| H-03 | Totales | Totales | Sumas de control | 合计 |
| H-04 | Notas metodologicas | Notas metodológicas | Cómo se hizo la comparación | 方法说明 |

## 2. Hoja *Resumen*: título y resumen ejecutivo

| Clave | ES corregido (con variables) | Nota para traducir | 中文 |
|---|---|---|---|
| R-01 | CUADRE DE TAREO - {ref} vs. {cand} ({desde} a {hasta}) | Título. {ref}/{cand} son nombres de las fuentes (p. ej. «Izumi», «Kira»): **no se traducen**. Fechas en DD/MM/AAAA. «Cuadre» = conciliación/verificación de que dos registros coinciden. | 考勤汇总表核对 - {ref} 对比 {cand}（{desde} 至 {hasta}） |
| R-02 | Resumen ejecutivo: | Encabezado del bloque | 执行摘要： |
| R-03 | 1. Coincidencia total (código + ingreso + salida): {pct} % de {n} celdas trabajador-día. | «Celda trabajador-día» = una persona en un día | 1. 完全一致（代码 + 上班打卡 + 下班打卡）：{pct} %（共 {n} 个“人员×日”单元格）。 |
| R-04 | 2. Coincidencia solo del código del día: {pct} % ({n} diferencias de código). | | 2. 仅当日代码一致：{pct} %（代码差异 {n} 处）。 |
| R-05 | 3. Trabajadores emparejados: {n} \| solo en {ref}: {n1} \| solo en {cand}: {n2}. | «Emparejado» = encontrado en los dos archivos | 3. 已匹配人员：{n} \| 仅在 {ref} 中：{n1} \| 仅在 {cand} 中：{n2}。 |
| R-06 | 4. Nivel de código comparado: {nivel}. | {nivel} es R-07 o R-08 | 4. 比对的代码层级：{nivel}。 |
| R-07 | CÓDIGO de BASE_DIARIA (ASIST / TARD. / FALTA ...) | Variante 1 de {nivel}. BASE_DIARIA = nombre de hoja (en Kira: 每日明细) | 每日明细（BASE_DIARIA）中的代码（ASIST / TARD. / FALTA ...） |
| R-08 | código de la cuadrícula (MARCA / DSO / FALTA / NC / PEND ...) | Variante 2 de {nivel}. «Cuadrícula» = tabla mensual de días | 月度表格中的代码（MARCA / DSO / FALTA / NC / PEND ...） |
| R-09 | 5. Acción: revisar la hoja Diferencias (rojo) y los Totales con diferencia distinta de 0. | Instrucción para el lector | 5. 处理：请查看 Diferencias（差异明细）表中的红色行，以及 Totales（合计）表中差异不为 0 的项目。 |

## 3. Hoja *Resumen*: tablas

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| T-01 | Dato | Encabezado | Tabla de metadatos | 项目 |
| T-02 | Valor | Encabezado | | 内容 |
| T-03 | Referencia ({ref}) | Fila de metadatos | Archivo que se toma como patrón | 参照文件（{ref}） |
| T-04 | Hoja referencia | Fila de metadatos | | 参照工作表 |
| T-05 | Candidato ({cand}) | Fila de metadatos | Archivo que se evalúa contra la referencia | 待核对文件（{cand}） |
| T-06 | Hoja candidato | Fila de metadatos | | 待核对工作表 |
| T-07 | Generado | Fila de metadatos | Fecha y hora de proceso | 生成时间 |
| T-08 | base diaria: {hoja} / no | Texto dentro de la celda | «no» = el archivo no tiene hoja BASE_DIARIA | 每日明细：{hoja} / 无 |
| T-09 | TAREO (I/S en 2 columnas) | Texto dentro de la celda | Formato detectado. I = ingreso, S = salida (ver Kira, convenciones) | 考勤汇总表（上班/下班打卡分 2 列） |
| T-10 | REPORTE (1 columna por día) | Texto dentro de la celda | Formato detectado | 报告（每日 1 列） |
| T-11 | Coincidencia por día | Título de tabla | | 按日一致情况 |
| T-12 | Fecha | Encabezado | | 日期 |
| T-13 | Trabajadores comparados | Encabezado | | 比对人数 |
| T-14 | Código igual | Encabezado | N.º de personas con el mismo código ese día | 代码一致人数 |
| T-15 | % código | Encabezado | | 代码一致率 % |
| T-16 | Celda completa igual | Encabezado | Coinciden código, ingreso y salida | 单元格完全一致数 |
| T-17 | % total | Encabezado | | 完全一致率 % |
| T-18 | Coincidencia por trabajador | Título de tabla | | 按人员一致情况 |
| T-19 | ID | Encabezado | ID del huellero (Kira propone 考勤号 `[REVISAR ITACHI]`) | 考勤号 |
| T-20 | Apellidos y nombres | Encabezado | Usar el mismo término que Kira (姓名) | 姓名 |
| T-21 | Condición | Encabezado | PLANILLA / RXH (Kira: 用工类型) | 用工类型 |
| T-22 | Emparejado por | Encabezado | Valores: ID o NOMBRE (T-23, T-24) | 匹配方式 |
| T-23 | ID | Valor en celda | Emparejado por ID del huellero | 按考勤号匹配 |
| T-24 | NOMBRE | Valor en celda | Emparejado por nombre (persona sin ID) | 按姓名匹配 |
| T-25 | Días | Encabezado | Días comparados | 比对天数 |
| T-26 | N.º de diferencias | Encabezado | | 差异数 |
| T-27 | Trabajadores que faltan en un lado | Título de tabla | Personas que están en un archivo y no en el otro | 仅出现在一方的人员 |
| T-28 | Situación | Encabezado | | 情况 |
| T-29 | Solo en {a} (falta en {b}) | Valor en celda | {a}/{b} = nombres de fuente, no se traducen | 仅在 {a} 中（{b} 中缺少） |
| T-30 | Ninguno: ambos tareos tienen el mismo personal | Valor en celda | | 无：两份考勤汇总表的人员相同 |
| T-31 | SIN-ID (fila {n}) | Valor en celda | Persona sin ID del huellero; {n} = fila del Excel | 无考勤号（第 {n} 行） |

## 4. Hoja *Diferencias*

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| D-01 | ID | Encabezado | Igual que T-19 | 考勤号 |
| D-02 | Fecha | Encabezado | | 日期 |
| D-03 | Código {ref} | Encabezado | Código del día según la referencia | 代码（{ref}） |
| D-04 | Código {cand} | Encabezado | | 代码（{cand}） |
| D-05 | Ingreso {ref} | Encabezado | Hora de la 1.ª marca (Kira: 上班打卡) | 上班打卡（{ref}） |
| D-06 | Ingreso {cand} | Encabezado | | 上班打卡（{cand}） |
| D-07 | Salida {ref} | Encabezado | Hora de la última marca (Kira: 下班打卡) | 下班打卡（{ref}） |
| D-08 | Salida {cand} | Encabezado | | 下班打卡（{cand}） |
| D-09 | Campos distintos | Encabezado | Valores: CÓDIGO, INGRESO, SALIDA (D-10 a D-12), separados por coma | 不一致字段 |
| D-10 | CÓDIGO | Valor en celda | | 代码 |
| D-11 | INGRESO | Valor en celda | | 上班打卡 |
| D-12 | SALIDA | Valor en celda | | 下班打卡 |
| D-13 | Sin diferencias | Valor en celda | Cuando todo coincide | 无差异 |

## 5. Hoja *Totales*

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| S-01 | Totales de las columnas de resumen de cada hoja (cubren lo cargado en el mes, no solo el rango). Diferencia = {cand} - {ref}. | Nota superior | Aclara que el total es mensual | 各工作表汇总列的合计（涵盖当月已导入的全部数据，而不仅是比对区间）。差异 = {cand} − {ref}。 |
| S-02 | Sumas de control (trabajadores emparejados) | Título de tabla | «Suma de control» = total que debe ser igual en los dos archivos | 核对合计（已匹配人员） |
| S-03 | Concepto | Encabezado | | 项目 |
| S-04 | Suma {ref} | Encabezado | | 合计（{ref}） |
| S-05 | Suma {cand} | Encabezado | | 合计（{cand}） |
| S-06 | Diferencia | Encabezado | | 差异 |
| S-07 | Conteo de códigos del día en el rango | Título de tabla | | 比对区间内各代码天数 |
| S-08 | Código | Encabezado | | 代码 |
| S-09 | N.º {ref} | Encabezado | Cantidad de días con ese código | 天数（{ref}） |
| S-10 | N.º {cand} | Encabezado | | 天数（{cand}） |
| S-11 | Detalle por trabajador | Título de tabla | | 按人员明细 |
| S-12 | Estado | Encabezado | Valores: OK / REVISAR (S-13, S-14) | 状态 |
| S-13 | OK | Valor en celda (verde) | **Se conserva «OK»**; el chino va en la leyenda | 一致（单元格保留 OK） |
| S-14 | REVISAR | Valor en celda (rojo) | **Se conserva**; el chino va en la leyenda | 需复核（单元格保留 REVISAR） |
| S-15 | (sin columnas de totales en común) | Valor en celda | Los dos archivos no comparten totales | （两份文件没有共同的合计列） |

**Conceptos de totales** (aparecen en la columna *Concepto*; son rótulos internos y se pueden traducir en la leyenda):

| Clave | ES corregido | Significado | Término de Kira para alinear | 中文 |
|---|---|---|---|---|
| C-01 | DÍAS ASISTIDOS | Días con presencia (a tiempo o con tardanza) | 出勤天数 | 出勤天数 |
| C-02 | ASIST. A TIEMPO | Días sin tardanza (= código ASIST) | 按时出勤 | 按时出勤天数 |
| C-03 | TARDANZAS | Días con tardanza (justificada o no) | 迟到次数 | 迟到次数 |
| C-04 | TARDANZAS INJUSTIFICADAS | Solo las no aprobadas (reporte para jefes) | 未获批迟到次数 | 未获批迟到次数 |
| C-05 | MIN. TARDANZA | Minutos de tardanza reales | 迟到分钟数 | 迟到分钟数 |
| C-06 | MIN. INJUSTIFICADOS | Minutos de tardanza no aprobados | 未获批迟到分钟 | 未获批迟到分钟 |
| C-07 | FALTAS | Faltas injustificadas | 旷工(天数) | 旷工天数 |
| C-08 | HORAS | Horas brutas | 工时（毛） | 毛工时 |

## 6. Valores técnicos que pueden aparecer en las celdas de código

Se **conservan** en la celda. Solo se explican en la leyenda o en las notas.

| Clave | Valor | Significado ES | 中文 (leyenda) |
|---|---|---|---|
| V-01 | MARCA | El día tiene horas marcadas (cuando se compara solo la cuadrícula) | 有打卡（当日有打卡时间） |
| V-02 | PEND | Pendiente de carga: no es falta (ver Kira) | 待导入（今日尚无打卡，非缺勤） |
| V-03 | EN CURSO | Jornada del día aún no termina (ver Kira, «en curso») | 当日上班中（下班时间和工时为暂定） |
| V-04 | SIN BASE | Ese día no está en la hoja BASE_DIARIA del archivo | 每日明细（BASE_DIARIA）中无该日 |
| V-05 | SIN COLUMNA | El archivo no tiene columna para esa fecha | 文件中无该日期列 |

## 7. Semáforo y colores

| Clave | ES corregido | Dónde | 中文 |
|---|---|---|---|
| F-01 | Verde = 100 % de coincidencia | % código y % total (Resumen) | 绿色 = 100 % 一致 |
| F-02 | Ámbar = 90 % o más | Igual | 琥珀色 = 90 % 及以上 |
| F-03 | Rojo = menos de 90 % | Igual | 红色 = 低于 90 % |
| F-04 | Rojo en la fila = diferencia de código | Hoja Diferencias | 整行红色 = 代码不一致 |

*Propuesta:* agregar una línea de leyenda de colores al pie de la hoja *Resumen* (hoy solo está en las Notas).

## 8. Hoja *Notas metodológicas* (9 líneas)

| Clave | ES corregido | 中文 |
|---|---|---|
| N-01 | Unidad de comparación: trabajador × día dentro del rango {desde} a {hasta}. | 比对单位：{desde} 至 {hasta} 区间内的“人员 × 日”。 |
| N-02 | Emparejamiento: por ID del huellero; sin ID, por nombre normalizado (sin tildes, en mayúsculas). | 匹配方式：按考勤号匹配；无考勤号者按标准化姓名匹配（去除重音符号、全部大写）。 |
| N-03 | Código del día: {nivel}. *(R-07 o R-08)* | 当日代码：{nivel}。 |
| N-04 | Ingreso/Salida: se comparan como HH:MM; el asterisco (*) significa «tiene nota» y no cuenta como diferencia. | 上班/下班打卡：按 HH:MM 比对；星号（*）表示“单元格有备注”，不计为差异。 |
| N-05 | Celda vacía en la cuadrícula = PEND (pendiente de carga). «EN CURSO» = día provisional. | 月度表格中的空白单元格 = PEND（待导入）。“EN CURSO” = 当日数据为暂定。 |
| N-06 | % total = celdas donde coinciden código, ingreso y salida / celdas comparadas. | 完全一致率 = 代码、上班打卡和下班打卡均一致的单元格数 / 比对单元格总数。 |
| N-07 | Semáforo: verde = 100 %, ámbar ≥ 90 %, rojo < 90 %. | 红绿灯标识：绿色 = 100 %，琥珀色 ≥ 90 %，红色 < 90 %。 |
| N-08 | Totales: se toman de las columnas de resumen de cada hoja; cubren todo lo cargado del mes. | 合计：取自各工作表的汇总列；涵盖当月已导入的全部数据。 |
| N-09 | Los archivos de entrada solo se leen; este Excel contiene datos personales (Ley N.° 29733): no publicar. | 输入文件仅供读取；本 Excel 含个人数据（Ley N.° 29733《个人数据保护法》），不得公开。 |

---

## Anexo. Rótulos del nuevo tablero de jornada (prototipo, 2026-12-07)

Prototipo `entregables/2026-12-07_corporacion-aji_tablero-asistencia-jornada-kuro_v1.xlsx` (script `trabajo/kuro_tablero_jornada.py`). **No es urgente**: lo traducimos solo si Hisaki lo usa con la gerencia. Lo dejo listado para que Itachi fije los términos desde ya.

| Clave | ES | Nota | 中文 |
|---|---|---|---|
| J-01 | SEMANAL / DIARIO / PARAMETROS / CONTINGENCIA / ALERTAS_RXH / CUADRE | Nombres de hoja | 每周 / 每日 / 参数 / 潜在劳动债务 / 劳务费人员预警 / 核对 |
| J-02 | Horas de jornada | Horas efectivas del día, sin refrigerio | 当日工作时间（小时，不含用餐） |
| J-03 | Horas semana equivalentes | Real o proyectada a 6 días | 折算周工时 |
| J-04 | Exceso sobre 48 h / Exceso diario sobre 8 h | Glosario: jornada máxima (n.º 26), sobretiempo (n.º 25) | 超出每周48小时部分 / 超出每日8小时部分 |
| J-05 | Horas tramo 25 % / Horas tramo 35 % | Sobretasa por tramo (D.S. 007-2002-TR, art. 10) | 25 % 加成时段工时 / 35 % 加成时段工时 |
| J-06 | PROYECTADA [ESTIMADO] / REAL | Base del cálculo semanal | 推算 [ESTIMADO 估算] / 实际 |
| J-07 | ROJO / ÁMBAR / VERDE | Semáforo: > 48 h / > 45 h / ≤ 45 h | 红色 / 琥珀色 / 绿色 |
| J-08 | Sueldo mensual S/ (dato real) · Valor hora S/ · Monto periodo S/ · Monto mensual estimado S/ | Contingencia (sin montos hasta que Kira cargue sueldos) | 月工资 S/（实际数据）· 正常小时工资 S/ · 期间金额 S/ · 估算月金额 S/ |
| J-09 | Indicio de subordinación · horario fijo · marca en biométrico · tardanzas controladas | Hoja ALERTAS_RXH; usar los términos del reporte legal de jornada (bloque H del glosario) | 从属关系迹象 · 固定上下班时间 · 考勤机打卡 · 迟到受到管控 |

*Kuro — Sala Analítica y BI. Archivo de trabajo interno, sin datos personales.*
