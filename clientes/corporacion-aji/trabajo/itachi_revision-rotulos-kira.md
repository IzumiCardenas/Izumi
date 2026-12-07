# Revisión de rótulos ES / 中文 de Kira (tareo y reporte para jefes) — corporacion-aji

**Revisa:** Itachi (Sala Idiomas y Coordinación) · **Fecha:** 2026-12-07 · **Para:** Kira (Sala Planillas y Nómina), copia a Kuro y Maki
**Documento revisado:** `trabajo/kira_rotulos_es-zh.md` y el bloque `CODIGOS_ZH` / `ROTULOS_ZH` de `trabajo/kira_tareo_diciembre.py` (líneas 161-282, solo diccionarios).
**Referencia:** `trabajo/glosario_es-zh_corporacion-aji.md` (actualizado hoy con el bloque J, n.º 148-167) y el acta `itachi_acta-coordinacion_2026-12-07.md`, sección 6.9.

> Archivo interno sin datos personales. No se abrieron `insumos/` ni archivos `.xlsx`.

## Resumen ejecutivo
1. **Se aprueban** las cuatro correcciones de Kira: FALTA = 旷工, FER = 节假日休息, LCG / LSG = 带薪事假 / 无薪事假, VAC = 带薪年假. También se aprueban los 11 códigos nuevos (CESADO, FERL, DSC, DNL, LPM, LPP, DC, SUSP, OTRO, REV y NC) y 考勤号 y 用工类型.
2. **Un cambio de sentido obliga a generar una v4:** TOTAL DIAS no debe ser 计入天数 (se lee como «días que se computan», por ejemplo para pagar). Debe ser **统计天数** («días evaluados»), porque esa columna también suma SING.
3. Se aprovecha la v4 para **4 ajustes de coherencia** (leyendas de LCG/LSG, DSO y DNL; «Faltas» = 旷工天数; HORAS = 毛工时). Todos se cambian en un solo lugar: el diccionario.
4. **Siguen pendientes, sin bloquear:** los términos propios de la gerencia para «planilla», «tareo» y «RXH» (se mantienen 在册员工 / 考勤汇总表 / 劳务费人员) y la decisión de Izumi sobre traducir SUPUESTOS.
5. Los términos quedaron fijados en el glosario (bloque J), y el cuadre de Kuro ya se tradujo con ellos (`trabajo/kuro_rotulos-cuadre_es-zh.md`).

---

## 1. Códigos del día (tabla 1 de Kira)

| Código | Propuesta Kira (encabezado / leyenda) | Decisión Itachi | Motivo |
|---|---|---|---|
| ASIST | 按时出勤 / 按时出勤 | **Aprobado** | Coincide con el acta 2.6. |
| TARD. | 迟到 / 迟到 | **Aprobado** | Glosario n.º 22. |
| FALTA | 旷工 / 旷工（无正当理由缺勤） | **Aprobado (pregunta 1: 旷工, no 无故缺勤)** | 旷工 es el término estándar de los registros de asistencia en China y la gerencia lo reconoce de inmediato. 无故缺勤 es correcto pero menos usado en un 考勤表. La leyenda ya aclara que es «sin causa justificada». 缺勤 (n.º 24) queda para la inasistencia en general, por ejemplo FALTAS BIO y OTRAS AUSENCIAS. [N. del T.] 旷工 no equivale por sí solo a falta grave (严重过失, n.º 40). |
| FJ | 有理由缺勤 / 有正当理由的缺勤（已获准） | **Aprobado** | Hace contraste con 旷工. «已获准» refleja que RR. HH. la registró en BASE_INCIDENCIAS. |
| SING | 尚未入职 / 尚未入职（该日早于入职日期） | **Aprobado** | Significado confirmado por Kira con LISTAS. |
| CESADO | 已离职 / 已离职（表格中显示为 CES） | **Aprobado** | — |
| DSO | 周休日 / 每周休息日（周日） | **Aprobado con ajuste en la leyenda** | El encabezado está bien. La leyenda dice «（周日）», pero Kira indica que el libro también permite sábado o lunes como día de descanso. Leyenda propuesta: **每周休息日（按排班；H1/H2 为周日）**. La 法定 del n.º 28 se reserva para el reporte legal. |
| FER | 节假日休息 / 节假日休息（未上班） | **Aprobado** | Mejor que 法定节假日, porque CALENDARIO_FERIADOS también incluye feriados de empresa y regionales. El n.º 29 (法定节假日) queda para el feriado legal en textos jurídicos. |
| FERL | 节假日上班 / 节假日上班（未调换） | **Aprobado** | — |
| DSC | 调换休息日 / 节假日调换后的休息日 | **Aprobado** | No se usa 调休 para que no se confunda con el n.º 106 (以调休补偿加班). |
| DNL | 公司非工作日 / 公司采纳的非工作日 | **Aprobado con ajuste en la leyenda** | «采纳» suena forzado y no dice que el día lo declara el Gobierno. Leyenda propuesta: **政府宣布、公司决定适用的非工作日**. |
| VAC | 年假 / 带薪年假 | **Aprobado** | El encabezado es corto y la leyenda coincide con el glosario n.º 14. |
| DM | 病假 / 病假（医疗休假） | **Aprobado** | Glosario n.º 30. |
| LCG | 带薪事假 / 带薪事假（带薪准假） | **Aprobado el encabezado (pregunta 2); ajuste en la leyenda** | Con 带薪事假 no hay confusión con 带薪年假, algo que sí pasaría con 带薪假 a secas. Pero 事假 se entiende como «permiso por asuntos personales», y la licencia con goce peruana puede tener otras causas. Por eso la leyenda debe abrir el alcance. Leyenda propuesta: **带薪事假（经公司批准的带薪准假；非年假、非病假）**. |
| LSG | 无薪事假 / 无薪事假（无薪准假） | **Aprobado el encabezado; ajuste en la leyenda** | Mismo criterio. Leyenda propuesta: **无薪事假（经公司批准的无薪准假，当日不计工资）**. |
| LPM | 产假 / 产假 | **Aprobado** | — |
| LPP | 陪产假 / 陪产假 | **Aprobado** | — |
| DC | 补休 / 补休（节假日上班的补偿休息） | **Aprobado** | Va con el n.º 107 (补休日, descanso sustitutorio) y queda bien distinguido de DSC. |
| SUSP | 停职 / 停职 | **Aprobado** | Es el término general porque el libro no dice si es con o sin goce. El n.º 43 (无薪停职) se usa solo cuando conste «sin goce». |
| OTRO | 其他全天事项 / 其他全天事项 | **Aprobado** | — |
| INC | 打卡不完整 / 打卡不完整（仅一次打卡） | **Aprobado** | — |
| REV | 待核查 / 待核查（调换节假日当天未到岗） | **Aprobado** | La leyenda explica el uso específico. En el cuadre de Kuro, «REVISAR» se tradujo como 需复核 para que no se confunda con este código. |
| NC | 免考勤 / 免考勤（不打卡） | **Aprobado** | — |
| PEND | 待导入 / 待导入（今日尚无打卡，非缺勤） | **Aprobado** | «非缺勤» es correcto: PEND no es ninguna inasistencia, ni siquiera justificada. |

**Convenciones de la cuadrícula** (I / S, HH:MM*, en curso, F, CES, vacía): **todas aprobadas**. Se fijan en el glosario. F = 旷工（主管报告中的写法） es coherente con FALTA.

## 2. Términos de las secciones 2 y 3 marcados `[REVISAR ITACHI]` y otros revisados

| Rótulo | Propuesta Kira | Decisión Itachi | Motivo |
|---|---|---|---|
| ID / ID_HUELLERO | 考勤号 | **Aprobado** | 工号 es el número de empleado de RR. HH. y no sirve aquí. 考勤号 es el número del huellero. Kuro lo usa igual (T-19, D-01). |
| TOTAL DIAS | 计入天数 | **Cambiar → 统计天数** | Según `kira_notas_tareo.md`, son los «días evaluados»: no cuenta DSO, PEND ni NC, pero **sí cuenta SING**. 计入天数 da a entender días «computables» (para pago o asistencia), y eso es engañoso si incluye SING. 统计天数 = días incluidos en la estadística. |
| HORAS (totales del tareo) | 工时（毛） | **Cambiar → 毛工时** (coherencia) | El mismo concepto aparece como 毛工时 en HORAS_BRUTAS y en HORAS BRUTAS IZ/K. Conviene una sola forma. 毛工时 / 净工时 se entiende bien (como 毛利 / 净利). Horas totales / HORAS TOTALES = **总毛工时**. |
| HORAS NETAS / HORAS_NETAS | 净工时 | **Aprobado** | — |
| CONDICION | 用工类型 | **Aprobado** | Valores: PLANILLA 在册员工 / RXH 劳务费人员. |
| Faltas (RESUMEN_JEFES, minúsculas) | 旷工 | **Cambiar → 旷工天数** | La misma columna en mayúsculas (FALTAS) ya es 旷工天数. Kira (tabla 3) y Kuro (C-07) escribían «旷工(天数)», con paréntesis de ancho medio. Se unifica en **旷工天数**. |
| FALTAS BIO | 缺勤（考勤机） | **Aprobado** | El biométrico no distingue entre faltas justificadas e injustificadas, así que corresponde el término genérico 缺勤 (n.º 24). |
| OTRAS AUSENCIAS | 其他缺勤 | **Aprobado** | Término genérico, correcto. |
| IMPORTE_REFERENCIAL | 参考扣款（S/） | **Aprobado** | Según las notas de Kira, es el monto referencial de S/ 1 por minuto injustificado, o sea un descuento. `S/` se conserva. |
| PERMISO_MIN_CON_GOCE / SIN_GOCE | 带薪 / 无薪请假分钟 | **Aprobado** | 请假 (permiso por horas) se distingue bien de 事假 (día completo). |
| Hojas PLANILLA / RXH / PERSONAL | 在册员工 / 劳务费人员 / 全体人员 | **Aprobado provisionalmente** | Coinciden con los n.º 1 y 6. Si la gerencia ya usa palabras propias, se adoptan (pregunta 3, pendiente). *Observación menor:* en la línea 2038 del script, `sub_zh` usa «劳务费（RXH）人员» y el diccionario usa «劳务费人员». Las dos se aceptan, porque la primera solo añade la sigla en un subtítulo. |
| Título «2026年12月考勤汇总表» | — | **Aprobado** | Glosario n.º 18. |
| Resto de la sección 3 (ALERTAS, BASE_DIARIA, BASE_MARCACIONES, CUADRE) | Varios | **Aprobado** | Coinciden con el glosario (上下班时间 n.º 102, 用餐 n.º 27, 打卡 n.º 19). Hay dos rótulos con 备注 (OBSERVACIONES y NOTAS), pero están en hojas distintas y no generan ambigüedad. |
| Fuente Microsoft YaHei, anchos y alto de fila | — | **Aprobado** | Sigue pendiente el `[VALIDAR]` de Kira: abrir el archivo en una PC de la gerencia. |

## 3. Respuestas a las preguntas de Kira (sección 6)
1. **FALTA:** 旷工 (aprobado). No se usa 无故缺勤.
2. **LCG / LSG:** 带薪事假 / 无薪事假 en el encabezado. En la leyenda se agrega «经公司批准…；非年假、非病假» (ver cambios 2 y 3).
3. **Términos propios de la gerencia para «planilla», «tareo» y «RXH»:** sin respuesta todavía. `[CONSULTAR IZUMI]` Se mantienen 在册员工 / 考勤汇总表 / 劳务费人员. **No bloquea la v4.** Si la gerencia responde, se cambian en el diccionario en una versión siguiente.
4. **SUPUESTOS:** recomiendo **no traducirlo en la v4** y dejar la línea bilingüe que ya lo explica. Son 16 criterios técnicos que usa sobre todo RR. HH. Si la gerencia lo pide, Kira me pasa el texto **sin datos personales** y lo traduzco aparte. `[CONSULTAR IZUMI]`

## 4. Lista final de cambios para el diccionario (v4)

**Kira sí debe generar una v4** del tareo y del reporte para jefes. El cambio 1 corrige un sentido; los demás son de coherencia y se hacen en la misma pasada.

| # | Dónde (script) | Clave | Valor actual | Valor nuevo | Tipo |
|---|---|---|---|---|---|
| 1 | `ROTULOS_ZH` (l. 215) y bucle IZ/K/DIF (l. 279) | `"TOTAL DIAS"` | 计入天数 | **统计天数** | Obligatorio (sentido) |
| 2 | `CODIGOS_ZH["LCG"]`, 3.er elemento (leyenda) | LCG | 带薪事假（带薪准假） | **带薪事假（经公司批准的带薪准假；非年假、非病假）** | Obligatorio (claridad) |
| 3 | `CODIGOS_ZH["LSG"]`, 3.er elemento (leyenda) | LSG | 无薪事假（无薪准假） | **无薪事假（经公司批准的无薪准假，当日不计工资）** | Obligatorio (claridad) |
| 4 | `ROTULOS_ZH` (l. 217) | `"Faltas"` | 旷工 | **旷工天数** | Coherencia |
| 5 | `CODIGOS_ZH["DSO"]`, 3.er elemento (leyenda) | DSO | 每周休息日（周日） | **每周休息日（按排班；H1/H2 为周日）** | Coherencia |
| 6 | `CODIGOS_ZH["DNL"]`, 3.er elemento (leyenda) | DNL | 公司采纳的非工作日 | **政府宣布、公司决定适用的非工作日** | Estilo |
| 7 | `ROTULOS_ZH` (l. 213) y bucle IZ/K/DIF (l. 278) | `"HORAS"` | 工时（毛） | **毛工时** | Coherencia |
| 8 | `ROTULOS_ZH` (l. 218-219) | `"Horas totales"` / `"HORAS TOTALES"` | 总工时（毛） | **总毛工时** | Coherencia |

- Después de cambiar el diccionario, Kira debe buscar en el script los textos fijos en chino que repitan esos valores (por ejemplo la leyenda de colores o las notas de LEEME) y actualizarlos para que coincidan. **No se cambia** nada que esté fuera de los rótulos.
- Hay que actualizar también la tabla de `kira_rotulos_es-zh.md` (tablas 1 y 3) con estos valores.
- Control de la v4: (a) en CODIGOS 代码说明 tienen que aparecer los 24 códigos; (b) ningún rótulo debe seguir con 计入天数, 工时（毛） ni «旷工(»; (c) hay que revisar el ancho de columna de las leyendas de LCG y LSG, que ahora son más largas.
- Kuro usa los mismos valores en su cuadre (C-07 = 旷工天数, C-08 = 毛工时).

## 5. Devolución a Kira (resumen)
- Se aprueban 24/24 códigos y las 7 convenciones de la cuadrícula. 3 leyendas tienen ajustes (LCG, LSG y DSO) y hay 1 de estilo (DNL).
- Se aprueban 考勤号 y 用工类型. 计入天数 se cambia por 统计天数. 毛工时 queda como forma única.
- Glosario: nuevos n.º 148-167 (bloque J, «Rótulos Excel de tareo y cuadre»).

*Itachi — Sala Idiomas y Coordinación. Archivo de trabajo interno, sin datos personales.*
