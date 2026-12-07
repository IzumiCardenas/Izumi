# Junta de mejora — Analítica y BI (Kuro) · corporacion-aji

**Fecha:** 2026-12-07 · **Participantes:** Kuro (Analítica), Hisaki (Legal), Teru (Talento) · **Convoca:** Izumi
**Tipo:** documento de trabajo interno, no es entregable. Sin nombres ni datos personales: solo IDs del huellero y agregados.

## Resumen ejecutivo
1. **Lo que funcionó:** el comparador de tareos dejó el cuadre Izumi vs. Kira en **100 %** (189 celdas, todas las sumas de control en cero). **Lo que faltó:** no medí lo que más le importa a la gerencia (la jornada frente al límite de 48 h), no entregué el registro del embudo y mi propuesta pone ventas e inventario antes que el riesgo laboral.
2. **Quick win hecho hoy:** el prototipo del **tablero de jornada semanal** ya está listo. En la semana 2026-S49 (01–06/12, solo de martes a sábado), las 24 personas con los 5 días completos promedian **45,5 h reales en 5 días**. Proyectado a 6 días, el promedio de las 26 personas con marcas es **54,7 h**: **25 de 26 en rojo (> 48 h)**, entre ellas **las 15 personas RXH**. Además, **los 45 días con refrigerio marcado (10 IDs) tienen menos de 45 min** (promedio: 30 min).
3. **También listo para Itachi:** la lista de rótulos fijos del Excel de cuadre (unos 85 textos, sin datos), alineada con los códigos de Kira.
4. **Prioridad para los próximos 5 días:** validar el tablero con Hisaki y Kira (criterio de cálculo y sueldos reales), armar el registro de postulantes de Teru con listas desplegables y publicar el embudo semanal.
5. **Lo que bloquea:** el criterio legal del cálculo (diario o semanal; factor 1,25 o 0,25), los sueldos reales (los tiene Kira) y quién llena el registro de postulantes en AJI (y en qué dispositivo).

---

## 1. Autoevaluación honesta

### 1.1 Lo entregado
| Entregable | Qué salió bien | Qué faltó | Qué sobra |
|---|---|---|---|
| Propuesta de analítica v1 | Partí de la necesidad inmediata (el tareo) y no inventé cifras ni metas. | No incluye **cumplimiento laboral** (48 h, sobretiempo, RXH), que hoy es el riesgo más grande del cliente según Legal. Las fichas de KPI están incompletas (falta meta, responsable y periodicidad). Supone Power BI sin preguntar si AJI tiene licencias. | El detalle de ventas e inventario (iniciativas 3 y 4) antes de que la gerencia contrate Analítica y entregue datos. Es largo para un lector que todavía no decide. |
| Comparador de tareos y cuadres v1 a v3 | Reproducible, detecta el formato solo, versiona y no modifica los insumos. El cuadre v2 llegó a 100 %. | (a) Escribe **sin tildes** («Codigo», «Situacion», «Notas metodologicas»): incumple el estándar de idioma. (b) La hoja *Resumen* repite la columna de nombres, que para un cuadre no hace falta (el ID basta). (c) No tiene leyenda de colores en *Resumen*. (d) No tiene diccionario de datos ni log de limpieza formal (mi propio procedimiento lo exige). | El umbral del semáforo (ámbar ≥ 90 %) no tiene sustento: en un cuadre, todo lo que no es 100 % se revisa. Bastan dos estados: OK y REVISAR. |
| `kuro_notas_cuadre.md` | Documenta bien la estructura del sistema de Izumi. | **Está desactualizado:** dice que el archivo de Kira «aún no existe», pero ya existen la v2 (100 %) y la v3. | — |
| Embudo de reclutamiento (iniciativa 5) | — | **No lo entregué** y era de esfuerzo bajo. Teru ya definió las columnas (selección v2, sección 8). | — |

### 1.2 Lecciones
- Medí la **calidad del dato** (¿coinciden dos tareos?), pero no la **pregunta de negocio** (¿cuántas horas trabaja la gente y cuánto riesgo genera eso?). El tablero de hoy corrige ese enfoque.
- En `trabajo/` conviven `procesar_tareo.py` y `LEEME_tareo.md`, un primer script genérico con horario por defecto de 08:00 a 17:00, junto con el script oficial de Kira. Eso puede confundir. Propongo marcarlos como **obsoletos** en el LEEME `[VALIDAR con Kira]`.

---

## 2. Top 5 de mejoras de Analítica (priorizadas)

| # | Mejora | Impacto | Esfuerzo | Entregable concreto | Fecha objetivo |
|---|---|---|---|---|---|
| 1 | **Tablero de jornada semanal vs. 48 h y contingencia** (prototipo hecho hoy) | Alto: cuantifica R1, R2, R4 y R5 del reporte legal con datos reales | Bajo (ya existe) | v2 del tablero con los criterios de Hisaki, los sueldos cargados por Kira y una hoja de semanas cerradas (de lunes a domingo completas) | 2026-12-11 |
| 2 | **Registro de postulantes + embudo semanal** (para Teru) | Alto: dice qué canal funciona y si se cumple la meta de 10 días hábiles | Bajo | Plantilla Excel sin datos, con listas desplegables (sección 8 de selección v2), validaciones (fechas, puntajes de 0 a 100, código P-0001), hoja KPIs y alertas | Plantilla: 2026-12-09; primer corte: una semana después de publicar el aviso |
| 3 | **Flujo semanal de un solo comando**: .dat → tareo (Kira) → cuadre → tablero | Medio-alto: menos pasos manuales y los cuadres quedan en un log | Medio | Script orquestador en `trabajo/` (solo llama a los scripts existentes, no los modifica), log de cuadres por corrida y diccionario de datos de BASE_DIARIA | 2026-12-18 |
| 4 | **Comparador: tildes, rótulos bilingües y versión para la gerencia** | Medio: la gerencia puede leer el cuadre | Bajo | Diccionario `ROTULOS_ZH` con lo que devuelva Itachi, textos con tildes, *Resumen* solo con IDs y leyenda de colores. **Se hace cuando Kira termine sus cambios de hoy**, sin pisar su versión | Después de la revisión de Itachi |
| 5 | **Propuesta de analítica v2** | Medio: ayuda a la gerencia a decidir si contrata | Bajo | Nuevo orden: (1) cumplimiento de jornada y asistencia, (2) embudo y rotación, (3) costo por área, (4) ventas e inventario si se contratan. Fichas de KPI completas y herramienta definida (Excel primero; Power BI solo si hay licencia). Requiere nueva traducción `v2.zh-CN` (coordinar con Itachi) | 2026-12-14 |

*Descartado por ahora:* los tableros de ventas e inventario, porque el servicio no está contratado y no hay datos. Siguen en la propuesta como opción.

---

## 3. Cómo apoyo a Legal y a Talento

### 3.1 A Legal (Hisaki)
| Apoyo | Estado | Detalle |
|---|---|---|
| **Tablero de horas semanales por ID vs. 48 h** | **Prototipo hecho** | Hoja SEMANAL: horas de jornada por ID y semana ISO, horas reales y proyección a 6 días rotulada `[ESTIMADO]`, exceso sobre 48 h, exceso diario sobre 8 h, horas en tramo de 25 % y de 35 %, y semáforo (verde ≤ 45 h; ámbar > 45 y ≤ 48 h; rojo > 48 h). El refrigerio supuesto es un parámetro: 30 min (horario de RR. HH.) o 45 min (mínimo legal). Con 45 min, el resultado no cambia: 25 de 26 siguen en rojo. |
| **Contingencia de sobretiempo con fórmula** | **Prototipo hecho, sin montos** | Hoja CONTINGENCIA. Kira escribe el **sueldo real** en la celda amarilla. Valor hora = sueldo ÷ 30 ÷ 8. Monto = h25 × valor hora × 1,25 + h35 × valor hora × 1,35. Los factores son editables (0,25 / 0,35 si el sueldo ya paga esas horas). Mensual = periodo ÷ días × 6 × 52/12 `[ESTIMADO]`. Sin sueldo, la celda queda vacía: no se inventan montos. Dato observado: el exceso diario suma **147,5 h en 128 días** (≈ 5,7 h por persona en 5 días), coherente con las 7,5 h por semana del escenario A del reporte legal. |
| **Alerta de RXH con marcación** | **Prototipo hecho** | Hoja ALERTAS_RXH: los 15 RXH marcan en el biométrico, 4 tienen tardanzas registradas y los 15 están en rojo de jornada. Las columnas listan indicios (horario fijo, marcación, tardanzas); la calificación la hace Legal. |
| Refrigerio menor al mínimo (R4) | Dato listo | 45 días con 4 marcas (10 IDs): **todos con refrigerio menor a 45 min**; 18 con menos de 30 min. Los otros 76 días con marcas solo tienen 2 marcas, así que el refrigerio **no queda registrado** (R3). |
| Siguiente | Por hacer | (a) Retroactivo: si existen .dat de meses anteriores, extender el cálculo hacia atrás (la prescripción es de 4 años, Ley 27321). (b) Simulador de horarios (opciones 1-a, 1-b y 3 del reporte): horas netas por turno y personas necesarias por franja. Para eso necesito la afluencia o las ventas por hora. (c) Alerta de marcas en feriados (08/12 canjeado; 25/12 FER) y seguimiento mensual del indicador «RXH con marcación». |

> El tablero sirve para **regularizar**, no para ocultar. Sigue la advertencia del reporte legal: no se borran ni se alteran marcas, y el Excel lleva «asistencia» en el nombre para que .gitignore lo excluya.

### 3.2 A Talento (Teru)
| Apoyo | Detalle |
|---|---|
| **Registro de postulantes (Excel)** | Uso las 26 columnas de la sección 8 de selección v2 tal como están: listas desplegables (puesto, canal AJI-FB/IG/WA/TT/QR/PORTAL/REFERIDO/SIN_CODIGO, resultados, motivos), validación de fechas y de puntajes de 0 a 100, y código P-0001 correlativo. **Sin nombres, DNI ni celular.** |
| **Embudo por canal y puesto** | Postulantes → pasa filtro → asiste a la jornada → recomendado → seleccionado → acepta → ingresa → sigue a 90 días. Muestra la conversión de cada paso, por canal. |
| **Tablero de postulaciones por WhatsApp** | Postulantes por día y canal; tiempo de respuesta (meta ≤ 1 día); tiempo de cobertura en días hábiles de lunes a sábado (meta ≤ 10, con `NETWORKDAYS.INTL`); **alerta** si un postulante lleva más de 2 días hábiles sin respuesta en una etapa; control de que todos reciban el mensaje final; motivos de descarte y de rechazo de la oferta. |
| **KPIs de rotación** | Desde PERIODOS_LABORALES (fechas de ingreso y cese; lo procesa Kira): rotación mensual = ceses ÷ plantilla promedio; rotación temprana (< 90 días); por condición (planilla/RXH) y por puesto. Ya se ven 3 IDs con periodo cesado que siguen activos en el huellero. |
| **Línea base para desempeño** | Puntualidad (tardanzas y minutos por ID y semana) desde el tareo, durante 1 o 2 meses, antes de fijar metas. **Ojo:** usar la puntualidad de personas RXH en una evaluación de desempeño agrega indicios de subordinación. Lo consulto con Hisaki antes de calcularlo para RXH. |

---

## 4. Lo que necesito

### 4.1 De Hisaki (Legal)
1. **Criterio de cálculo:** ¿confirmas el cálculo **diario** sobre 8 h (sin pacto de redistribución) como base de la contingencia? ¿Muestro también el semanal (exceso sobre 48 h) solo como referencia?
2. **Factor:** ¿uso por defecto 1,25 / 1,35 (hora completa + sobretasa) o 0,25 / 0,35 (solo sobretasa)? ¿De qué depende, caso por caso?
3. **Refrigerio no marcado** (76 días con solo 2 marcas): ¿asumo 30 min (horario de RR. HH.), 45 min (mínimo legal) o 0 min (no hay prueba de que se tomó)? Cambia las horas efectivas.
4. **Umbral ámbar:** ¿45 h te sirve como alerta temprana, o prefieres otro valor?
5. **Alcance de la contingencia:** ¿agrego escenarios con EsSalud 9 %, beneficios sociales de los RXH (según régimen) y la indemnización del 100 % por sobretiempo impuesto? Necesito la fórmula de cada concepto y el régimen (general o MYPE).
6. **Retroactivo:** ¿hasta qué fecha conviene calcular? ¿Pido a AJI los .dat históricos?
7. **Circulación:** ¿el tablero puede ir a la gerencia traducido o queda solo como insumo tuyo y del abogado?
8. **Datos de postulantes:** plazo de conservación (columna `fecha_eliminacion_datos`) y si el registro puede vivir en Google Sheets o debe ser un Excel local.
9. ¿Puedo calcular la puntualidad de los RXH como KPI de desempeño, o solo la de planilla mientras se define la modalidad?

### 4.2 De Teru (Talento)
1. **¿Quién llena el registro y desde dónde?** (PC con Excel, Google Sheets o celular). Si es desde el celular, conviene un formulario que alimente la hoja.
2. **Corte semanal:** ¿qué día y quién me envía el registro?
3. **Vacantes por puesto y fecha de inicio de la campaña**, para medir la cobertura y el avance (personas que ingresan ÷ vacantes).
4. **Días hábiles:** ¿de lunes a sábado para todos los tiempos (respuesta, cobertura)? ¿Se descuentan los feriados del 08/12 y del 25/12?
5. **Códigos por pieza:** ¿Neko usará un código por pieza (p. ej. AJI-FB-01, AJI-FB-02) para comparar creatividades, o solo uno por canal?
6. **Rotación:** ¿AJI registra el motivo de cese (renuncia, despido, fin de contrato)? Sin ese dato solo puedo medir la rotación total.
7. **Desempeño v2:** confirma los 3 KPIs por puesto y su fuente, para preparar la línea base solo con fuentes que existen.
8. **Metas del embudo:** ¿hay metas (% que pasa el filtro, % de aceptación) o medimos primero 2 o 3 semanas de línea base?

---

## Archivos
- Tablero (prototipo, **gitignorado** porque contiene datos de asistencia): `clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_tablero-asistencia-jornada-kuro_v1.xlsx`. Hojas: SEMANAL, PARAMETROS, DIARIO, CONTINGENCIA, ALERTAS_RXH, CUADRE (9 controles en OK) y Notas metodológicas.
- Script reproducible: `clientes/corporacion-aji/trabajo/kuro_tablero_jornada.py` (solo lee la BASE_DIARIA del tareo v2; no copia nombres ni DNI).
- Rótulos para Itachi: `clientes/corporacion-aji/trabajo/kuro_rotulos-cuadre_es.md`.

*Kuro — Sala Analítica y BI.*
