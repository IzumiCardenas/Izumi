# Propuesta de analítica y BI: Corporación AJI

**Elaborado por:** Kuro (Sala Analítica y BI) · **Fecha:** 2026-12-07 · **Versión:** v1 · **Estado:** propuesta. No se ha ejecutado nada ni se han procesado datos.

> **Nota:** el servicio de Analítica todavía no figura como contratado en la ficha del cliente [VALIDAR con Izumi]. Aún no hay bases de AJI en `insumos/`, así que el documento no incluye cifras, metas ni líneas base. Los tiempos son rangos estimados y empiezan a correr cuando llegan los datos.

## Resumen ejecutivo
1. AJI está empezando a ordenar su información de personal (tareo, contrataciones) y de negocio (ventas por cajón, docena y unidad; almacén). Es un buen momento para fijar una estructura de datos limpia desde el inicio.
2. Recomiendo empezar por **automatizar el tareo desde los .dat del biométrico junto con Kira**. Da un resultado inmediato, quita trabajo manual y produce los datos que necesitan las iniciativas 2 y 6.
3. Las iniciativas comerciales y de almacén (3 y 4) son las de mayor impacto en el negocio. Pueden empezar en paralelo cuando AJI comparta sus exportaciones de ventas e inventario.

## Iniciativas priorizadas

| # | Iniciativa | Impacto | Esfuerzo | Prioridad |
|---|---|---|---|---|
| 1 | Automatizar el tareo desde .dat (con Kira) | Alto | Medio | **1, empezar ya** |
| 2 | Tablero de asistencia, tardanzas y horas extras | Alto | Bajo (si ya existe la 1) | 2 |
| 3 | KPIs de ventas por unidad de venta (cajón/docena/unidad) | Alto | Medio | 2 |
| 4 | Rotación de inventario y quiebres de stock | Alto | Medio-alto | 3 |
| 5 | Embudo de reclutamiento de la campaña de Neko | Medio | Bajo | 3 |
| 6 | Costo de planilla por área (ventas/almacén) | Medio | Bajo-medio | 4 |

**1. Automatizar el tareo desde .dat (Python, con Kira)**
- *Problema que resuelve:* consolidar las marcaciones a mano es lento y provoca errores (marcaciones duplicadas o impares, turnos que cruzan la medianoche).
- *Datos que necesitamos de AJI:* archivos .dat de un periodo de muestra, modelo del biométrico y su formato de exportación [VALIDAR], padrón de trabajadores con código de marcador y área, horarios y turnos, feriados y tolerancias.
- *Entregable:* script en `trabajo/` que lee los .dat y genera un Excel de tareo con log de incidencias y cuadres de control (marcaciones leídas frente a procesadas). La revisión normativa queda a cargo de Kira.
- *Tiempo estimado:* 1 a 2 semanas.

**2. Tablero de asistencia y horas extras (Power BI o Excel)**
- *Problema que resuelve:* hoy no hay visibilidad de ausentismo, tardanzas ni horas extras por área y por semana.
- *Datos que necesitamos de AJI:* la salida de la iniciativa 1 y la política interna de horas extras (autorización, topes) [VALIDAR].
- *Entregable:* tablero con medidas DAX (ausentismo %, tardanzas, horas extras al 25 % y al 35 % según el D. S. 007-2002-TR, sujeto a verificación de vigencia), semáforos y ficha de cada KPI.
- *Tiempo estimado:* 1 semana después de la iniciativa 1.

**3. KPIs de ventas por unidad de venta**
- *Problema que resuelve:* mezclar cajones, docenas y unidades distorsiona los volúmenes, los precios promedio y los márgenes. Hace falta normalizar a una unidad base.
- *Datos que necesitamos de AJI:* exportación de ventas (fecha, SKU, unidad de venta, cantidad, precio, cliente, vendedor), tabla de equivalencias SKU (unidades por docena y por cajón) y costo de importación por SKU, si lo tienen.
- *Entregable:* modelo estrella con calendario y tablero de ventas por canal mayorista/minorista, mix por unidad de venta, ticket promedio, top SKU y comparación con el periodo anterior.
- *Tiempo estimado:* 2 a 3 semanas.

**4. Rotación de inventario y quiebres de stock**
- *Problema que resuelve:* en una importadora, el stock inmovilizado y los quiebres de stock cuestan caro por los tiempos de reposición desde China.
- *Datos que necesitamos de AJI:* stock por SKU y almacén (fotos periódicas o kárdex), ingresos por importación con fechas, lead time de los proveedores y ventas (de la iniciativa 3).
- *Entregable:* reporte de días de inventario, clasificación ABC, alertas de stock mínimo y punto de reorden, y lista de SKU sin movimiento.
- *Tiempo estimado:* 2 a 4 semanas, según la calidad del kárdex.

**5. Embudo de reclutamiento (campaña de Neko)**
- *Problema que resuelve:* hoy no se sabe qué canal o pieza de la convocatoria trae candidatos que llegan a contratarse, ni cuánto se tarda en cubrir cada vacante.
- *Datos que necesitamos de AJI y Talento:* registro de postulantes por puesto (ventas/almacén), con canal de origen, etapa y fechas. Propongo una plantilla de registro anonimizable.
- *Entregable:* embudo de postulación, filtro, entrevista, oferta e ingreso, con tasa de conversión por canal y tiempo de cobertura.
- *Tiempo estimado:* 3 a 5 días, más la actualización semanal durante la campaña.

**6. Costo de planilla por área**
- *Problema que resuelve:* la gerencia necesita saber cuánto cuestan ventas y almacén, incluidas las cargas sociales y las horas extras, para decidir cuántas personas contratar.
- *Datos que necesitamos de AJI:* resumen de planilla por área (lo procesa Kira), régimen laboral [VALIDAR general/MYPE] y headcount mensual.
- *Entregable:* reporte mensual de costo por área y por trabajador promedio, con la parte de horas extras y su tendencia. Si ya existe la iniciativa 3, se agrega el ratio costo de planilla / ventas.
- *Tiempo estimado:* 1 semana.

## Recomendación
**Empezar por la iniciativa 1 (tareo desde .dat con Kira).** Kira ya va a procesar el tareo, así que la necesidad es inmediata. Además, es la base de las iniciativas 2 y 6. **Siguiente paso:** pedir a AJI un .dat de muestra (una o dos semanas) y el padrón con los códigos de marcador. En paralelo, solicitar la exportación de ventas y la tabla de equivalencias de cajón y docena para preparar la iniciativa 3.

*Privacidad:* los datos personales (DNI, sueldos, marcaciones) se tratan conforme a la Ley N.° 29733 y no salen de `clientes/corporacion-aji/`.
