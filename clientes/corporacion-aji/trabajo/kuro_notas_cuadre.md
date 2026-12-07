# Notas de cuadre de tareo — corporacion-aji (Kuro, 2026-12-07)

**Resumen:** la hoja `DICIEMBRE` de `TAREO_2026.xlsx` (Izumi) tiene 27 trabajadores (12 en planilla / 15 RxH), con 2 columnas por día (I/S). Carga parcial hasta el 07/12; el 07/12 es provisional. `kuro_comparar_tareos.py` compara esta hoja con el tareo de Kira por trabajador y día. La autoprueba (Izumi contra Izumi) da 100 %. El archivo de Kira todavía no existe: hay que volver a ejecutar el script cuando esté listo.

> Este documento no contiene nombres ni datos personales. Solo usa IDs y conteos.

## 1. Estructura de la hoja DICIEMBRE (sistema de Izumi)
- Fila 1: título; fila 2: estado (`CARGA PARCIAL (hasta 07/12)`).
- **Fila 4 = encabezado:** A `N`, B `EMPRESA`, C `APELLIDOS Y NOMBRES`, D `ID` (ID del huellero), E `DNI`, F `CONDICION` (PLANILLA/RXH), G `PUESTO`, H `FECHA INGRESO`, I `FECHA CESE`, J `HORARIO`. Desde K (col. 11) aparece el nombre del día de la semana.
- **Fila 5 = fechas** (datetime) en K, M, O… hasta BS (col. 71) = 31/12. **Fila 6 = `I` / `S`**: cada día ocupa 2 columnas (ingreso y salida), de K:L (día 1) a BS:BT (día 31).
- **Filas 7–33 = 27 trabajadores.** Un trabajador no tiene ID (fila 29, condición `NC`, no marca): el script lo empareja por nombre normalizado.
- **Totales (fila 4, cols. BU–CR):** `ASIST` (días a tiempo), `TARD.`, `MIN TARD.`, `MIN INJUST.`, `FALTA`, `FJ`, `DM`, `VAC`, `LCG`, `LSG`, `LPM`, `LPP`, `DC`, `FER`, `FERL`, `DSC`, `REV`, `INC`, `SING`, `CESADO`, `HORAS`, `EXC. REF. (MIN)`, `DIAS ASISTIDOS`, `TOTAL DIAS`.
- Filas 36–44: leyenda de códigos.

### Contenido de cada celda diaria
- `HH:MM` = marca. `HH:MM*` = **tiene nota**. El asterisco no es tardanza: hay ingresos con `*` que quedan dentro de una tolerancia y no se cuentan como tardanza. El código real del día está en `BASE_DIARIA`.
- Un código de día completo se repite en I y S (p. ej. `DSO`/`DSO`).
- Una celda vacía significa `PEND` (pendiente de carga).
- `en curso` en S = día provisional (salida aún no marcada).

### Códigos (leyenda)
`ASIST`, `TARD.`, `FALTA`, `FJ`, `SING`, `CESADO` (`CES`), `DSO`, `FER`, `FERL`, `DSC`, `DNL`, `VAC`, `DM`, `LCG`, `LSG`, `LPM`, `LPP`, `DC`, `SUSP`, `OTRO`, `INC`, `REV`, `NC`, `PEND`.

**Conteo 01–07/12 en BASE_DIARIA (189 celdas):** ASIST 118, TARD. 13, FALTA 1, SING 1, DSO 27, NC 6, PEND 23.
- El 07/12 solo tiene 3 registros ASIST y 23 PEND, porque la descarga se hizo a las 08:51.

### Otras hojas
- `BASE_DIARIA` (encabezado en la fila 4, 31 columnas): una fila por trabajador y día. Contiene `FECHA`, `ID_HUELLERO`, `CODIGO`, `ENTRADA`, `SALIDA`, `HORAS_NETAS`, `MIN_TARDANZA_REAL`, `MIN_INJUSTIFICADOS`, `OBSERVACION` y `NOTAS`. Diciembre tiene 837 filas (27 × 31).
- `RESUMEN_JEFES`: totales por trabajador (días asistidos, faltas, tardanzas, horas, minutos de retardo). Total general: 131 días asistidos / 1 falta / 13 tardanzas / 1 262.4 h / 151 min.
- `08_REPORTE_ASISTENCIA_JEFES`, hojas `PLANILLA` / `RXH` / `PERSONAL`:
  - Encabezado en la fila 4: `ID`, nombre y una columna por día (`1\nM`), con texto `HH:MM\nHH:MM` o un código.
  - La falta aparece como `F`.
  - `Asist.` = días asistidos. `Tard.` y `Min. tard.` cuentan solo las tardanzas **injustificadas**: Min. tard. MES = 69 = suma de `MIN INJUST.` del TAREO.

## 2. Cómo funciona el comparador
- **Detección automática de la hoja:** `DICIEMBRE` → `PERSONAL` → primera hoja que tenga una columna `ID`. Se puede forzar con `--hoja-ref` / `--hoja-cand`.
- **Formato de la cuadrícula:** el script reconoce los dos formatos. Formato TAREO: 2 columnas por día. Formato REPORTE: 1 columna por día con `I\nS`.
- **Emparejamiento:** por ID. Si no hay ID, por nombre normalizado (sin tildes, en mayúsculas).
- **Código del día:**
  - Si los dos libros tienen `BASE_DIARIA`, se compara su `CODIGO`.
  - Si no, ambos lados se reducen al código de la cuadrícula: `MARCA` / código / `PEND`.
  - Sinónimos: `F` → `FALTA`, `CES` → `CESADO`, `curso` → `EN CURSO`.
- **Ingreso y salida:** se comparan como `HH:MM`. El `*` no cuenta como diferencia.
- **Salida en Excel:** hojas *Resumen* (resumen ejecutivo, % por día y por trabajador con semáforo, trabajadores que faltan en cada lado), *Diferencias* (ID, fecha, código, ingreso y salida de cada lado), *Totales* (sumas de control, conteo de códigos en el rango, detalle por ID) y *Notas metodológicas*.
- **Versionado:** si el Excel de salida ya existe, se crea `_v2`, `_v3`…
- **Códigos de retorno:** `0` = OK, `2` = falta un archivo (aviso claro), `3` = estructura no reconocida.

## 3. Uso (desde la raíz del repositorio)
```bash
python3 clientes/corporacion-aji/trabajo/kuro_comparar_tareos.py \
  clientes/corporacion-aji/insumos/referencia_izumi/TAREO_2026.xlsx \
  clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v1.xlsx \
  --desde 2026-12-01 --hasta 2026-12-07
# Salida por defecto: clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_cuadre-tareo-kuro_v1.xlsx
# Reporte para jefes de Kira: agregar --hoja-cand PERSONAL (y usar 08_REPORTE... como referencia)
```

## 4. Pruebas realizadas (07/12/2026)
| Prueba | Celdas | % código | % total | Sumas de control |
|---|---|---|---|---|
| TAREO Izumi vs. sí mismo | 189 (27 × 7) | 100 % | 100 % | 0 diferencias en todos los totales |
| TAREO Izumi vs. reporte para jefes de Izumi (otro formato) | 189 | 100 % | 100 % | Días asistidos 131 = 131; Min. injust. 69 = 69; Faltas 1 = 1 |
| TAREO Izumi vs. Kira | — | — | — | Archivo de Kira aún no existe (el script devolvió 2 con aviso) |

## 5. Supuestos [VALIDAR]
- Si Kira usa otros nombres de columna o de código, hay que agregarlos en `ALIAS_TOTALES` / `ALIAS_CODIGOS`.
- Si el tareo de Kira no trae `BASE_DIARIA`, no se puede distinguir ASIST de TARD. por día. En ese caso se comparan en *Totales* (`TARD.`, `MIN TARD.`).
- Los totales del TAREO cubren todo lo cargado en el mes, no solo el rango indicado.
- El Excel de cuadre contiene datos personales (Ley N.° 29733): no publicarlo ni subirlo a `docs/`.
