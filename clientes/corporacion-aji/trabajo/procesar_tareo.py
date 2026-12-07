#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Procesador de tareo diario a partir de marcaciones biométricas (.dat)
Cliente: corporacion-aji  |  Sala Planillas y Nómina

Uso:
  python3 procesar_tareo.py <ruta.dat> --fecha 2026-12-07 \
      [--entrada 08:00 --salida 17:00 --tolerancia 10 --refrigerio 60] \
      [--maestro trabajadores.csv] --salida-xlsx <ruta.xlsx>

Lee archivos tipo attlog.dat (ZKTeco y similares):
  ID <tab/espacios> AAAA-MM-DD HH:MM:SS <tab> verificación <tab> estado <tab> cód. trabajo ...
Tolera columnas extra, líneas vacías, codificación latin-1 y fechas con «/»
(AAAA/MM/DD o DD/MM/AAAA).

IMPORTANTE: el horario, la tolerancia y el refrigerio son parámetros [VALIDAR]
hasta que el cliente confirme su horario contractual. Las horas extras se
reportan solo como HORAS POTENCIALES (sin montos), separadas en tramo 25 %
(2 primeras horas) y tramo 35 % (siguientes), conforme al D.S. 007-2002-TR
(TUO de la Ley de Jornada de Trabajo, Horario y Trabajo en Sobretiempo), art. 10.
Nunca modifica el archivo original: solo lo lee.
"""

import argparse
import csv
import os
import re
import sys
from collections import OrderedDict
from datetime import datetime, date, timedelta

VERSION = "1.0"

# ---------------------------------------------------------------------------
# Lectura del .dat
# ---------------------------------------------------------------------------
# Fecha-hora en formato AAAA-MM-DD / AAAA/MM/DD o DD/MM/AAAA / DD-MM-AAAA
RE_ISO = re.compile(
    r"(?P<y>\d{4})[-/.](?P<m>\d{1,2})[-/.](?P<d>\d{1,2})[ T\t]+"
    r"(?P<H>\d{1,2}):(?P<M>\d{2})(?::(?P<S>\d{2}))?"
)
RE_DMY = re.compile(
    r"(?P<d>\d{1,2})[-/.](?P<m>\d{1,2})[-/.](?P<y>\d{4})[ T\t]+"
    r"(?P<H>\d{1,2}):(?P<M>\d{2})(?::(?P<S>\d{2}))?"
)

ESTADOS = {"0": "Entrada", "1": "Salida", "2": "Salida descanso",
           "3": "Regreso descanso", "4": "Entrada HE", "5": "Salida HE"}


def leer_texto(ruta):
    """Lee el archivo probando utf-8 (con/sin BOM) y, si falla, latin-1."""
    with open(ruta, "rb") as fh:
        crudo = fh.read()
    for cod in ("utf-8-sig", "latin-1"):
        try:
            return crudo.decode(cod), cod
        except UnicodeDecodeError:
            continue
    return crudo.decode("latin-1", errors="replace"), "latin-1 (con reemplazos)"


def parsear_linea(linea):
    """Devuelve dict con id, dt, verificacion, estado, codigo_trabajo o None."""
    texto = linea.strip().strip("\x00")
    if not texto:
        return None
    m = RE_ISO.search(texto) or RE_DMY.search(texto)
    if not m:
        return None
    previo = texto[:m.start()].strip()
    if not previo:
        return None
    # El ID es el último token antes de la fecha (tolera prefijos extra)
    id_trab = re.split(r"[\s,;]+", previo)[-1].strip()
    if not id_trab:
        return None
    try:
        dt = datetime(int(m["y"]), int(m["m"]), int(m["d"]),
                      int(m["H"]), int(m["M"]), int(m["S"] or 0))
    except ValueError:
        return None
    resto = [t for t in re.split(r"[\s,;]+", texto[m.end():].strip()) if t]
    return {
        "id": id_trab,
        "dt": dt,
        "verificacion": resto[0] if len(resto) > 0 else "",
        "estado": resto[1] if len(resto) > 1 else "",
        "codigo_trabajo": resto[2] if len(resto) > 2 else "",
    }


def clave_id(valor):
    """Normaliza el ID para cruzar con el maestro (quita espacios y ceros a la izquierda)."""
    v = str(valor).strip()
    return v.lstrip("0") or "0"


# ---------------------------------------------------------------------------
# Maestro de trabajadores (opcional)
# ---------------------------------------------------------------------------
def leer_maestro(ruta):
    texto, _ = leer_texto(ruta)
    lineas = [l for l in texto.splitlines() if l.strip()]
    if not lineas:
        return OrderedDict()
    try:
        dialecto = csv.Sniffer().sniff(lineas[0], delimiters=",;\t|")
    except csv.Error:
        dialecto = csv.excel
    lector = csv.DictReader(lineas, dialect=dialecto)
    campos = {(c or "").strip().lower(): c for c in (lector.fieldnames or [])}
    if "id" not in campos:
        raise SystemExit("ERROR: el maestro debe tener columnas id,nombre,area (falta 'id').")
    maestro = OrderedDict()
    for fila in lector:
        idv = (fila.get(campos["id"]) or "").strip()
        if not idv:
            continue
        maestro[clave_id(idv)] = {
            "id": idv,
            "nombre": (fila.get(campos.get("nombre", ""), "") or "").strip(),
            "area": (fila.get(campos.get("area", ""), "") or "").strip(),
        }
    return maestro


# ---------------------------------------------------------------------------
# Cálculo
# ---------------------------------------------------------------------------
def hhmm(txt):
    try:
        return datetime.strptime(txt, "%H:%M").time()
    except ValueError:
        raise SystemExit(f"ERROR: hora inválida '{txt}' (use HH:MM).")


def minutos(td):
    return td.total_seconds() / 60.0


def procesar(args):
    texto, codificacion = leer_texto(args.dat)
    lineas = texto.splitlines()
    fecha = datetime.strptime(args.fecha, "%Y-%m-%d").date()

    n_vacias = n_invalidas = n_otras_fechas = 0
    invalidas_muestra = []
    marcas = {}          # clave_id -> list[dict]
    id_original = {}     # clave_id -> id tal como viene en el .dat
    for i, linea in enumerate(lineas, 1):
        if not linea.strip():
            n_vacias += 1
            continue
        reg = parsear_linea(linea)
        if reg is None:
            n_invalidas += 1
            if len(invalidas_muestra) < 20:
                invalidas_muestra.append((i, linea.strip()[:80]))
            continue
        if reg["dt"].date() != fecha:
            n_otras_fechas += 1
            continue
        k = clave_id(reg["id"])
        id_original.setdefault(k, reg["id"])
        marcas.setdefault(k, []).append(reg)

    maestro = leer_maestro(args.maestro) if args.maestro else OrderedDict()

    h_ent = datetime.combine(fecha, hhmm(args.entrada))
    h_sal = datetime.combine(fecha, hhmm(args.salida))
    if h_sal <= h_ent:
        raise SystemExit("ERROR: la hora de salida debe ser posterior a la de entrada "
                         "(turnos que cruzan medianoche no están soportados en v1).")
    jornada_min = minutos(h_sal - h_ent) - args.refrigerio
    lim_tolerancia = h_ent + timedelta(minutes=args.tolerancia)
    rango_ini = h_ent - timedelta(minutes=args.rango_antes)
    rango_fin = h_ent + timedelta(minutes=args.rango_despues)

    tareo, observaciones = [], []
    n_marc_dia = sum(len(v) for v in marcas.values())

    def obs(k, nombre, tipo, detalle):
        observaciones.append({"ID": id_original.get(k) or maestro.get(k, {}).get("id", k),
                              "Nombre": nombre, "Tipo": tipo, "Detalle": detalle})

    # Orden: primero el maestro (si existe), luego IDs del .dat no presentes en el maestro
    claves = list(maestro.keys()) + sorted(
        [k for k in marcas if k not in maestro],
        key=lambda x: (len(x), x))

    for k in claves:
        info = maestro.get(k, {})
        nombre = info.get("nombre", "")
        area = info.get("area", "")
        ident = id_original.get(k) or info.get("id", k)
        regs = sorted(marcas.get(k, []), key=lambda r: r["dt"])
        fila = OrderedDict([("ID", ident)])
        if args.maestro:
            fila["Nombre"] = nombre
            fila["Área"] = area
        fila.update(OrderedDict([
            ("Ingreso", ""), ("Salida", ""), ("N.º marcaciones", len(regs)),
            ("Marcaciones válidas", 0), ("Duplicadas (<2 min)", 0),
            ("Tardanza (min)", 0), ("Horas trabajadas", 0.0),
            ("HE potenciales total (h)", 0.0), ("HE tramo 25 % (h)", 0.0),
            ("HE tramo 35 % (h)", 0.0), ("Estado", ""), ("Observaciones", ""),
        ]))
        notas = []

        if args.maestro and k not in maestro:
            notas.append("ID no existe en el maestro")
            obs(k, nombre, "ID no registrado en maestro",
                "Marcó en el biométrico pero no figura en el maestro de trabajadores.")

        if not regs:
            fila["Estado"] = "Sin marcación"
            notas.append("Sin marcación en la fecha (posible falta, descanso, licencia o DM)")
            obs(k, nombre, "Sin marcación",
                "No registra marcaciones en la fecha. Verificar falta/descanso médico/licencia/vacaciones.")
            fila["Observaciones"] = "; ".join(notas)
            tareo.append(fila)
            continue

        # Depurar duplicados: marcaciones a menos de N minutos de la anterior válida
        validas, n_dup = [regs[0]], 0
        for r in regs[1:]:
            if minutos(r["dt"] - validas[-1]["dt"]) < args.duplicado_min:
                n_dup += 1
                obs(k, nombre, "Marcación duplicada",
                    f"{r['dt']:%H:%M:%S} a menos de {args.duplicado_min} min de "
                    f"{validas[-1]['dt']:%H:%M:%S}; se ignora para el cálculo.")
            else:
                validas.append(r)
        fila["Marcaciones válidas"] = len(validas)
        fila["Duplicadas (<2 min)"] = n_dup
        if n_dup:
            notas.append(f"{n_dup} marcación(es) duplicada(s)")

        ingreso = validas[0]["dt"]
        fila["Ingreso"] = ingreso.strftime("%H:%M:%S")

        if ingreso < rango_ini or ingreso > rango_fin:
            notas.append("Ingreso fuera de rango")
            obs(k, nombre, "Ingreso fuera de rango",
                f"Ingreso {ingreso:%H:%M} fuera del rango {rango_ini:%H:%M}–{rango_fin:%H:%M} "
                f"(posible otro turno o marcación errada).")

        if len(validas) == 1:
            fila["Estado"] = "Incompleto"
            notas.append("Una sola marcación (sin salida)")
            obs(k, nombre, "Una sola marcación",
                f"Solo registra {ingreso:%H:%M}. No se calculan horas; confirmar salida con el jefe de área.")
        else:
            salida = validas[-1]["dt"]
            fila["Salida"] = salida.strftime("%H:%M:%S")
            if len(validas) % 2 == 1:
                notas.append("Marcaciones impares")
                obs(k, nombre, "Marcación impar",
                    f"{len(validas)} marcaciones válidas (número impar). Se usa primera y última; "
                    "revisar si falta una marcación de refrigerio.")
            permanencia = minutos(salida - ingreso)
            desc_ref = args.refrigerio if permanencia >= args.umbral_refrigerio * 60 else 0
            trab = max(0.0, permanencia - desc_ref)
            fila["Horas trabajadas"] = trab / 60.0
            he = max(0.0, trab - jornada_min)
            fila["HE potenciales total (h)"] = he / 60.0
            fila["HE tramo 25 % (h)"] = min(he, 120.0) / 60.0
            fila["HE tramo 35 % (h)"] = max(0.0, he - 120.0) / 60.0
            fila["Estado"] = "Completo"
            if he > 0:
                obs(k, nombre, "Horas extras potenciales",
                    f"{he/60:.2f} h sobre la jornada de {jornada_min/60:.2f} h. "
                    "Validar autorización/acuerdo de sobretiempo (D.S. 007-2002-TR).")

        if ingreso > lim_tolerancia:
            tard = minutos(ingreso - h_ent)
            fila["Tardanza (min)"] = tard
            notas.append(f"Tardanza {tard:.0f} min")
            obs(k, nombre, "Tardanza",
                f"Ingreso {ingreso:%H:%M:%S}; horario {h_ent:%H:%M} + tolerancia {args.tolerancia} min.")

        fila["Observaciones"] = "; ".join(notas)
        tareo.append(fila)

    # Totales de control (redondeo solo al final)
    con_marc = [f for f in tareo if f["N.º marcaciones"] > 0]
    tot = {
        "horas": sum(f["Horas trabajadas"] for f in tareo),
        "he": sum(f["HE potenciales total (h)"] for f in tareo),
        "he25": sum(f["HE tramo 25 % (h)"] for f in tareo),
        "he35": sum(f["HE tramo 35 % (h)"] for f in tareo),
        "tard_min": sum(f["Tardanza (min)"] for f in tareo),
        "tard_n": sum(1 for f in tareo if f["Tardanza (min)"] > 0),
        "marc": sum(f["N.º marcaciones"] for f in tareo),
        "dup": sum(f["Duplicadas (<2 min)"] for f in tareo),
    }
    for f in tareo:
        for c in ("Horas trabajadas", "HE potenciales total (h)", "HE tramo 25 % (h)",
                  "HE tramo 35 % (h)", "Tardanza (min)"):
            f[c] = round(f[c], 2)

    cuadre_marc = "OK" if tot["marc"] == n_marc_dia else "DIFERENCIA"
    cuadre_he = "OK" if abs(tot["he"] - tot["he25"] - tot["he35"]) < 1e-9 else "DIFERENCIA"
    sin_marc = sum(1 for f in tareo if f["Estado"] == "Sin marcación")
    incomp = sum(1 for f in tareo if f["Estado"] == "Incompleto")

    resumen = [
        ("RESUMEN EJECUTIVO", ""),
        ("1.", f"{len(con_marc)} trabajador(es) con marcación el {fecha:%d/%m/%Y}; "
               f"{sin_marc} sin marcación; {incomp} con registro incompleto."),
        ("2.", f"{tot['tard_n']} tardanza(s) que suman {tot['tard_min']:.0f} min; "
               f"{tot['he']:.2f} h extras potenciales (25 %: {tot['he25']:.2f} h; 35 %: {tot['he35']:.2f} h)."),
        ("3.", f"{len(observaciones)} observación(es) por revisar (ver hoja Observaciones)."),
        ("4.", "Horario, tolerancia y refrigerio son SUPUESTOS [VALIDAR] hasta confirmación del cliente."),
        ("", ""),
        ("PARÁMETROS", ""),
        ("Archivo procesado", os.path.basename(args.dat)),
        ("Codificación detectada", codificacion),
        ("Fecha del tareo", fecha.strftime("%d/%m/%Y")),
        ("Horario [VALIDAR]", f"{args.entrada} – {args.salida}"),
        ("Tolerancia [VALIDAR] (min)", args.tolerancia),
        ("Refrigerio [VALIDAR] (min)", args.refrigerio),
        ("Jornada ordinaria neta (h)", round(jornada_min / 60.0, 2)),
        ("Maestro de trabajadores", os.path.basename(args.maestro) if args.maestro else "No proporcionado"),
        ("", ""),
        ("CONTROL DE LECTURA", ""),
        ("Líneas totales del archivo", len(lineas)),
        ("Líneas vacías", n_vacias),
        ("Líneas no reconocidas", n_invalidas),
        ("Marcaciones de otras fechas (excluidas)", n_otras_fechas),
        ("Marcaciones de la fecha", n_marc_dia),
        ("Cuadre líneas (vacías + no rec. + otras fechas + fecha = total)",
         "OK" if n_vacias + n_invalidas + n_otras_fechas + n_marc_dia == len(lineas) else "DIFERENCIA"),
        ("", ""),
        ("TOTALES DE CONTROL", ""),
        ("Trabajadores en tareo", len(tareo)),
        ("Trabajadores en maestro", len(maestro) if args.maestro else "N/A"),
        ("IDs distintos en el .dat (fecha)", len(marcas)),
        ("Trabajadores con marcación", len(con_marc)),
        ("Trabajadores sin marcación", sin_marc),
        ("Registros incompletos (una sola marcación)", incomp),
        ("Marcaciones en tareo", tot["marc"]),
        ("Cuadre marcaciones (.dat = tareo)", cuadre_marc),
        ("Marcaciones duplicadas ignoradas", tot["dup"]),
        ("Total horas trabajadas", round(tot["horas"], 2)),
        ("Total HE potenciales (h)", round(tot["he"], 2)),
        ("  HE tramo 25 % (h)", round(tot["he25"], 2)),
        ("  HE tramo 35 % (h)", round(tot["he35"], 2)),
        ("Cuadre HE (total = 25 % + 35 %)", cuadre_he),
        ("Tardanzas (n.º)", tot["tard_n"]),
        ("Tardanzas (min)", round(tot["tard_min"], 2)),
        ("Observaciones (n.º)", len(observaciones)),
    ]
    if invalidas_muestra:
        resumen.append(("", ""))
        resumen.append(("LÍNEAS NO RECONOCIDAS (muestra)", ""))
        for n, t in invalidas_muestra:
            resumen.append((f"Línea {n}", t))

    supuestos = [
        ("Horario de trabajo", f"{args.entrada} a {args.salida} (parámetro). [VALIDAR] con el horario contractual de AJI."),
        ("Tolerancia", f"{args.tolerancia} min. [VALIDAR] según reglamento interno de trabajo."),
        ("Tardanza", "Si el ingreso supera horario + tolerancia, se computan los minutos desde la hora de entrada "
                     "(no desde el fin de la tolerancia). [VALIDAR] criterio del RIT."),
        ("Refrigerio", f"{args.refrigerio} min, descontado solo si la permanencia es ≥ {args.umbral_refrigerio} h. "
                       "No forma parte de la jornada (D.S. 007-2002-TR, art. 7). [VALIDAR]"),
        ("Horas trabajadas", "Primera marcación (ingreso) a última marcación (salida) menos refrigerio. "
                             "Las marcaciones intermedias no se usan para el cálculo."),
        ("Horas extras", "Horas trabajadas que exceden la jornada ordinaria neta. Son POTENCIALES: el sobretiempo es "
                         "voluntario y requiere acuerdo/autorización (D.S. 007-2002-TR, arts. 9-10). Tramos: 2 primeras "
                         "horas con sobretasa mínima 25 % y siguientes 35 %. No se calculan montos. Verificar el límite "
                         "de jornada (8 h diarias / 48 h semanales)."),
        ("Duplicados", f"Marcaciones a menos de {args.duplicado_min} min de la anterior se ignoran y se reportan."),
        ("Ingreso fuera de rango", f"Ingreso antes de {rango_ini:%H:%M} o después de {rango_fin:%H:%M}."),
        ("Turnos nocturnos", "v1 no soporta turnos que cruzan medianoche; esas marcaciones aparecerán como incompletas."),
        ("Feriados / descanso semanal", "No se identifican automáticamente. [VALIDAR] si la fecha es feriado o día de descanso."),
        ("Sin marcación", "Solo se detecta si se proporciona el maestro. No implica falta: validar DM, licencias, vacaciones."),
        ("Formato del .dat", "ID, fecha-hora, verificación, estado (0 entrada / 1 salida…), código de trabajo. "
                             "La columna estado no se usa para el cálculo (se toma primera y última marcación)."),
        ("Normativa", "D.S. 007-2002-TR y su reglamento D.S. 008-2002-TR. Verificar vigencia a la fecha del periodo."),
        ("Herramienta", f"procesar_tareo.py v{VERSION}. Archivo original no modificado."),
    ]
    return resumen, tareo, observaciones, supuestos


# ---------------------------------------------------------------------------
# Salida
# ---------------------------------------------------------------------------
def escribir_xlsx(ruta, resumen, tareo, observaciones, supuestos):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter

    negrita = Font(bold=True)
    cab = PatternFill("solid", fgColor="DDEBF7")
    alerta = PatternFill("solid", fgColor="FCE4D6")

    def hoja(ws, encabezado, filas):
        ws.append(encabezado)
        for c in ws[1]:
            c.font, c.fill = negrita, cab
        for f in filas:
            ws.append(list(f))
        ws.freeze_panes = "A2"
        for i, col in enumerate(ws.columns, 1):
            ancho = max(len(str(c.value)) if c.value is not None else 0 for c in col)
            ws.column_dimensions[get_column_letter(i)].width = min(max(10, ancho + 2), 90)

    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen"
    hoja(ws, ["Concepto", "Valor"], resumen)
    for fila in ws.iter_rows(min_row=2):
        if fila[0].value and str(fila[0].value).isupper():
            fila[0].font = negrita
        if fila[1].value == "DIFERENCIA":
            fila[1].fill = alerta

    cols = list(tareo[0].keys()) if tareo else ["ID"]
    ws = wb.create_sheet("Tareo")
    hoja(ws, cols, [[f[c] for c in cols] for f in tareo])
    idx_obs = cols.index("Observaciones") + 1 if "Observaciones" in cols else None
    if idx_obs:
        for fila in ws.iter_rows(min_row=2):
            if fila[idx_obs - 1].value:
                fila[idx_obs - 1].fill = alerta

    ws = wb.create_sheet("Observaciones")
    ocols = ["ID", "Nombre", "Tipo", "Detalle"]
    hoja(ws, ocols, [[o[c] for c in ocols] for o in observaciones])

    ws = wb.create_sheet("Supuestos")
    hoja(ws, ["Tema", "Supuesto / criterio"], supuestos)
    for fila in ws.iter_rows(min_row=2):
        fila[1].alignment = Alignment(wrap_text=True, vertical="top")

    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
    wb.save(ruta)
    return [ruta]


def escribir_csv(ruta, resumen, tareo, observaciones, supuestos):
    base = os.path.splitext(ruta)[0]
    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
    salidas = []

    def guardar(sufijo, encabezado, filas):
        p = f"{base}_{sufijo}.csv"
        with open(p, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.writer(fh, delimiter=";")
            w.writerow(encabezado)
            w.writerows(filas)
        salidas.append(p)

    guardar("Resumen", ["Concepto", "Valor"], resumen)
    cols = list(tareo[0].keys()) if tareo else ["ID"]
    guardar("Tareo", cols, [[f[c] for c in cols] for f in tareo])
    guardar("Observaciones", ["ID", "Nombre", "Tipo", "Detalle"],
            [[o["ID"], o["Nombre"], o["Tipo"], o["Detalle"]] for o in observaciones])
    guardar("Supuestos", ["Tema", "Supuesto / criterio"], supuestos)
    return salidas


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Tareo diario desde marcaciones biométricas (.dat). Parámetros de horario: [VALIDAR].",
        allow_abbrev=False)
    p.add_argument("dat", help="Ruta del archivo .dat (attlog). Solo se lee.")
    p.add_argument("--fecha", required=True, help="Fecha a procesar AAAA-MM-DD")
    p.add_argument("--entrada", default="08:00", help="Hora de entrada [VALIDAR] (def. 08:00)")
    p.add_argument("--salida", default="17:00", help="Hora de salida [VALIDAR] (def. 17:00)")
    p.add_argument("--tolerancia", type=int, default=10, help="Tolerancia en min [VALIDAR] (def. 10)")
    p.add_argument("--refrigerio", type=int, default=60, help="Refrigerio en min [VALIDAR] (def. 60)")
    p.add_argument("--umbral-refrigerio", type=float, default=5.0,
                   help="Permanencia mínima (h) para descontar refrigerio (def. 5)")
    p.add_argument("--duplicado-min", type=float, default=2.0,
                   help="Minutos para considerar duplicada una marcación (def. 2)")
    p.add_argument("--rango-antes", type=int, default=120,
                   help="Min antes de la entrada para considerar ingreso en rango (def. 120)")
    p.add_argument("--rango-despues", type=int, default=240,
                   help="Min después de la entrada para considerar ingreso en rango (def. 240)")
    p.add_argument("--maestro", help="CSV con columnas id,nombre,area (opcional)")
    p.add_argument("--salida-xlsx", required=True, help="Ruta del Excel de salida")
    args = p.parse_args(argv)

    if not os.path.isfile(args.dat):
        raise SystemExit(f"ERROR: no existe el archivo {args.dat}")
    try:
        datetime.strptime(args.fecha, "%Y-%m-%d")
    except ValueError:
        raise SystemExit("ERROR: --fecha debe tener formato AAAA-MM-DD")

    resumen, tareo, observaciones, supuestos = procesar(args)
    try:
        import openpyxl  # noqa: F401
        salidas = escribir_xlsx(args.salida_xlsx, resumen, tareo, observaciones, supuestos)
    except ImportError:
        print("AVISO: openpyxl no disponible; se generan CSV (separador ';').", file=sys.stderr)
        salidas = escribir_csv(args.salida_xlsx, resumen, tareo, observaciones, supuestos)

    for concepto, valor in resumen[1:5]:
        print(f"{concepto} {valor}")
    for s in salidas:
        print(f"Generado: {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
