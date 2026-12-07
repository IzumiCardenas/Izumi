# Tareo diario desde biométrico (.dat) — corporacion-aji
1. Copiar el `.dat` del USB a `clientes/corporacion-aji/insumos/` sin modificarlo (ej. `2026-12-07_attlog.dat`).
2. Opcional: maestro CSV `id,nombre,area` en `insumos/` para nombres, áreas y detectar trabajadores sin marcación.
3. Ejecutar desde la raíz del repo: `python3 clientes/corporacion-aji/trabajo/procesar_tareo.py clientes/corporacion-aji/insumos/2026-12-07_attlog.dat --fecha 2026-12-07 --maestro clientes/corporacion-aji/insumos/trabajadores.csv --salida-xlsx clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_tareo-diario_v1.xlsx`
4. Parámetros [VALIDAR]: `--entrada 08:00 --salida 17:00 --tolerancia 10 --refrigerio 60` (por defecto); ajustarlos al horario real de AJI.
5. Otros: `--umbral-refrigerio 5` (h), `--duplicado-min 2`, `--rango-antes 120` / `--rango-despues 240` (min alrededor de la entrada).
6. Formatos aceptados: ZKTeco y similares, tab o espacios, latin-1/UTF-8, fechas `AAAA-MM-DD`, `AAAA/MM/DD` o `DD/MM/AAAA`.
7. Salida: Excel con hojas Resumen, Tareo, Observaciones y Supuestos (si falta openpyxl, genera 4 CSV con `;`).
8. Revisar en Resumen que los cuadres digan "OK" y las "Líneas no reconocidas" (muestra al final).
9. Horas extras = horas potenciales (tramo 25 % / 35 %, D.S. 007-2002-TR), sin montos; validar autorización del sobretiempo.
10. No soporta turnos que cruzan medianoche; no identifica feriados. No reutilizar con datos de otros clientes.
