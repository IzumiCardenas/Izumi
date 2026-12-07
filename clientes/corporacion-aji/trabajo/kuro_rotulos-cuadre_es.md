# Rótulos fijos del Excel de cuadre de tareo (ES) — para traducción al chino (zh-CN)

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
| H-01 | Resumen | Resumen | Hoja principal para la gerencia | |
| H-02 | Diferencias | Diferencias | Lista de días en los que los dos tareos no coinciden | |
| H-03 | Totales | Totales | Sumas de control | |
| H-04 | Notas metodologicas | Notas metodológicas | Cómo se hizo la comparación | |

## 2. Hoja *Resumen*: título y resumen ejecutivo

| Clave | ES corregido (con variables) | Nota para traducir | 中文 |
|---|---|---|---|
| R-01 | CUADRE DE TAREO - {ref} vs. {cand} ({desde} a {hasta}) | Título. {ref}/{cand} son nombres de las fuentes (p. ej. «Izumi», «Kira»): **no se traducen**. Fechas en DD/MM/AAAA. «Cuadre» = conciliación/verificación de que dos registros coinciden. | |
| R-02 | Resumen ejecutivo: | Encabezado del bloque | |
| R-03 | 1. Coincidencia total (código + ingreso + salida): {pct} % de {n} celdas trabajador-día. | «Celda trabajador-día» = una persona en un día | |
| R-04 | 2. Coincidencia solo del código del día: {pct} % ({n} diferencias de código). | | |
| R-05 | 3. Trabajadores emparejados: {n} \| solo en {ref}: {n1} \| solo en {cand}: {n2}. | «Emparejado» = encontrado en los dos archivos | |
| R-06 | 4. Nivel de código comparado: {nivel}. | {nivel} es R-07 o R-08 | |
| R-07 | CÓDIGO de BASE_DIARIA (ASIST / TARD. / FALTA ...) | Variante 1 de {nivel}. BASE_DIARIA = nombre de hoja (en Kira: 每日明细) | |
| R-08 | código de la cuadrícula (MARCA / DSO / FALTA / NC / PEND ...) | Variante 2 de {nivel}. «Cuadrícula» = tabla mensual de días | |
| R-09 | 5. Acción: revisar la hoja Diferencias (rojo) y los Totales con diferencia distinta de 0. | Instrucción para el lector | |

## 3. Hoja *Resumen*: tablas

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| T-01 | Dato | Encabezado | Tabla de metadatos | |
| T-02 | Valor | Encabezado | | |
| T-03 | Referencia ({ref}) | Fila de metadatos | Archivo que se toma como patrón | |
| T-04 | Hoja referencia | Fila de metadatos | | |
| T-05 | Candidato ({cand}) | Fila de metadatos | Archivo que se evalúa contra la referencia | |
| T-06 | Hoja candidato | Fila de metadatos | | |
| T-07 | Generado | Fila de metadatos | Fecha y hora de proceso | |
| T-08 | base diaria: {hoja} / no | Texto dentro de la celda | «no» = el archivo no tiene hoja BASE_DIARIA | |
| T-09 | TAREO (I/S en 2 columnas) | Texto dentro de la celda | Formato detectado. I = ingreso, S = salida (ver Kira, convenciones) | |
| T-10 | REPORTE (1 columna por día) | Texto dentro de la celda | Formato detectado | |
| T-11 | Coincidencia por día | Título de tabla | | |
| T-12 | Fecha | Encabezado | | |
| T-13 | Trabajadores comparados | Encabezado | | |
| T-14 | Código igual | Encabezado | N.º de personas con el mismo código ese día | |
| T-15 | % código | Encabezado | | |
| T-16 | Celda completa igual | Encabezado | Coinciden código, ingreso y salida | |
| T-17 | % total | Encabezado | | |
| T-18 | Coincidencia por trabajador | Título de tabla | | |
| T-19 | ID | Encabezado | ID del huellero (Kira propone 考勤号 `[REVISAR ITACHI]`) | |
| T-20 | Apellidos y nombres | Encabezado | Usar el mismo término que Kira (姓名) | |
| T-21 | Condición | Encabezado | PLANILLA / RXH (Kira: 用工类型) | |
| T-22 | Emparejado por | Encabezado | Valores: ID o NOMBRE (T-23, T-24) | |
| T-23 | ID | Valor en celda | Emparejado por ID del huellero | |
| T-24 | NOMBRE | Valor en celda | Emparejado por nombre (persona sin ID) | |
| T-25 | Días | Encabezado | Días comparados | |
| T-26 | N.º de diferencias | Encabezado | | |
| T-27 | Trabajadores que faltan en un lado | Título de tabla | Personas que están en un archivo y no en el otro | |
| T-28 | Situación | Encabezado | | |
| T-29 | Solo en {a} (falta en {b}) | Valor en celda | {a}/{b} = nombres de fuente, no se traducen | |
| T-30 | Ninguno: ambos tareos tienen el mismo personal | Valor en celda | | |
| T-31 | SIN-ID (fila {n}) | Valor en celda | Persona sin ID del huellero; {n} = fila del Excel | |

## 4. Hoja *Diferencias*

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| D-01 | ID | Encabezado | Igual que T-19 | |
| D-02 | Fecha | Encabezado | | |
| D-03 | Código {ref} | Encabezado | Código del día según la referencia | |
| D-04 | Código {cand} | Encabezado | | |
| D-05 | Ingreso {ref} | Encabezado | Hora de la 1.ª marca (Kira: 上班打卡) | |
| D-06 | Ingreso {cand} | Encabezado | | |
| D-07 | Salida {ref} | Encabezado | Hora de la última marca (Kira: 下班打卡) | |
| D-08 | Salida {cand} | Encabezado | | |
| D-09 | Campos distintos | Encabezado | Valores: CÓDIGO, INGRESO, SALIDA (D-10 a D-12), separados por coma | |
| D-10 | CÓDIGO | Valor en celda | | |
| D-11 | INGRESO | Valor en celda | | |
| D-12 | SALIDA | Valor en celda | | |
| D-13 | Sin diferencias | Valor en celda | Cuando todo coincide | |

## 5. Hoja *Totales*

| Clave | ES corregido | Tipo | Nota para traducir | 中文 |
|---|---|---|---|---|
| S-01 | Totales de las columnas de resumen de cada hoja (cubren lo cargado en el mes, no solo el rango). Diferencia = {cand} - {ref}. | Nota superior | Aclara que el total es mensual | |
| S-02 | Sumas de control (trabajadores emparejados) | Título de tabla | «Suma de control» = total que debe ser igual en los dos archivos | |
| S-03 | Concepto | Encabezado | | |
| S-04 | Suma {ref} | Encabezado | | |
| S-05 | Suma {cand} | Encabezado | | |
| S-06 | Diferencia | Encabezado | | |
| S-07 | Conteo de códigos del día en el rango | Título de tabla | | |
| S-08 | Código | Encabezado | | |
| S-09 | N.º {ref} | Encabezado | Cantidad de días con ese código | |
| S-10 | N.º {cand} | Encabezado | | |
| S-11 | Detalle por trabajador | Título de tabla | | |
| S-12 | Estado | Encabezado | Valores: OK / REVISAR (S-13, S-14) | |
| S-13 | OK | Valor en celda (verde) | **Se conserva «OK»**; el chino va en la leyenda | |
| S-14 | REVISAR | Valor en celda (rojo) | **Se conserva**; el chino va en la leyenda | |
| S-15 | (sin columnas de totales en común) | Valor en celda | Los dos archivos no comparten totales | |

**Conceptos de totales** (aparecen en la columna *Concepto*; son rótulos internos y se pueden traducir en la leyenda):

| Clave | ES corregido | Significado | Término de Kira para alinear | 中文 |
|---|---|---|---|---|
| C-01 | DÍAS ASISTIDOS | Días con presencia (a tiempo o con tardanza) | 出勤天数 | |
| C-02 | ASIST. A TIEMPO | Días sin tardanza (= código ASIST) | 按时出勤 | |
| C-03 | TARDANZAS | Días con tardanza (justificada o no) | 迟到次数 | |
| C-04 | TARDANZAS INJUSTIFICADAS | Solo las no aprobadas (reporte para jefes) | 未获批迟到次数 | |
| C-05 | MIN. TARDANZA | Minutos de tardanza reales | 迟到分钟数 | |
| C-06 | MIN. INJUSTIFICADOS | Minutos de tardanza no aprobados | 未获批迟到分钟 | |
| C-07 | FALTAS | Faltas injustificadas | 旷工(天数) | |
| C-08 | HORAS | Horas brutas | 工时（毛） | |

## 6. Valores técnicos que pueden aparecer en las celdas de código

Se **conservan** en la celda. Solo se explican en la leyenda o en las notas.

| Clave | Valor | Significado ES | 中文 (leyenda) |
|---|---|---|---|
| V-01 | MARCA | El día tiene horas marcadas (cuando se compara solo la cuadrícula) | |
| V-02 | PEND | Pendiente de carga: no es falta (ver Kira) | (usar el de Kira) |
| V-03 | EN CURSO | Jornada del día aún no termina (ver Kira, «en curso») | (usar el de Kira) |
| V-04 | SIN BASE | Ese día no está en la hoja BASE_DIARIA del archivo | |
| V-05 | SIN COLUMNA | El archivo no tiene columna para esa fecha | |

## 7. Semáforo y colores

| Clave | ES corregido | Dónde | 中文 |
|---|---|---|---|
| F-01 | Verde = 100 % de coincidencia | % código y % total (Resumen) | |
| F-02 | Ámbar = 90 % o más | Igual | |
| F-03 | Rojo = menos de 90 % | Igual | |
| F-04 | Rojo en la fila = diferencia de código | Hoja Diferencias | |

*Propuesta:* agregar una línea de leyenda de colores al pie de la hoja *Resumen* (hoy solo está en las Notas).

## 8. Hoja *Notas metodológicas* (9 líneas)

| Clave | ES corregido | 中文 |
|---|---|---|
| N-01 | Unidad de comparación: trabajador × día dentro del rango {desde} a {hasta}. | |
| N-02 | Emparejamiento: por ID del huellero; sin ID, por nombre normalizado (sin tildes, en mayúsculas). | |
| N-03 | Código del día: {nivel}. *(R-07 o R-08)* | |
| N-04 | Ingreso/Salida: se comparan como HH:MM; el asterisco (*) significa «tiene nota» y no cuenta como diferencia. | |
| N-05 | Celda vacía en la cuadrícula = PEND (pendiente de carga). «EN CURSO» = día provisional. | |
| N-06 | % total = celdas donde coinciden código, ingreso y salida / celdas comparadas. | |
| N-07 | Semáforo: verde = 100 %, ámbar ≥ 90 %, rojo < 90 %. | |
| N-08 | Totales: se toman de las columnas de resumen de cada hoja; cubren todo lo cargado del mes. | |
| N-09 | Los archivos de entrada solo se leen; este Excel contiene datos personales (Ley N.° 29733): no publicar. | |

---

## Anexo. Rótulos del nuevo tablero de jornada (prototipo, 2026-12-07)

Prototipo `entregables/2026-12-07_corporacion-aji_tablero-asistencia-jornada-kuro_v1.xlsx` (script `trabajo/kuro_tablero_jornada.py`). **No es urgente**: lo traducimos solo si Hisaki lo usa con la gerencia. Lo dejo listado para que Itachi fije los términos desde ya.

| Clave | ES | Nota | 中文 |
|---|---|---|---|
| J-01 | SEMANAL / DIARIO / PARAMETROS / CONTINGENCIA / ALERTAS_RXH / CUADRE | Nombres de hoja | |
| J-02 | Horas de jornada | Horas efectivas del día, sin refrigerio | |
| J-03 | Horas semana equivalentes | Real o proyectada a 6 días | |
| J-04 | Exceso sobre 48 h / Exceso diario sobre 8 h | Glosario: jornada máxima (n.º 26), sobretiempo (n.º 25) | |
| J-05 | Horas tramo 25 % / Horas tramo 35 % | Sobretasa por tramo (D.S. 007-2002-TR, art. 10) | |
| J-06 | PROYECTADA [ESTIMADO] / REAL | Base del cálculo semanal | |
| J-07 | ROJO / ÁMBAR / VERDE | Semáforo: > 48 h / > 45 h / ≤ 45 h | |
| J-08 | Sueldo mensual S/ (dato real) · Valor hora S/ · Monto periodo S/ · Monto mensual estimado S/ | Contingencia (sin montos hasta que Kira cargue sueldos) | |
| J-09 | Indicio de subordinación · horario fijo · marca en biométrico · tardanzas controladas | Hoja ALERTAS_RXH; usar los términos del reporte legal de jornada (bloque H del glosario) | |

*Kuro — Sala Analítica y BI. Archivo de trabajo interno, sin datos personales.*
