#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kira (Sala Planillas y Nómina) - Tareo mensual a partir del biométrico.
Cliente: corporacion-aji

Genera, para el periodo 01..corte del mes:
  a) <fecha>_corporacion-aji_tareo-diciembre-kira_v1.xlsx
     LEEME, DICIEMBRE (mismo formato que TAREO_2026 de Izumi), RESUMEN_JEFES,
     ALERTAS, BASE_DIARIA, BASE_MARCACIONES, CUADRE_BIOMETRICO, CUADRE_IZUMI,
     SUPUESTOS.
  b) <fecha>_corporacion-aji_reporte-asistencia-jefes-kira_v1.xlsx
     PLANILLA, RXH y PERSONAL (mismo formato que el reporte para jefes de Izumi).

Insumos (solo lectura, nunca se modifican):
  - insumos/CMYD213160049_attlog.dat   marcaciones (TAB, CRLF, ID con espacios)
  - insumos/1_report.xls               reporte del biométrico (maestro, turnos,
                                       estadístico y excepciones)
  - insumos/referencia_izumi/TAREO_2026.xlsx   SOLO para: ficha de personal
       (condición PLANILLA/RXH, empresa, DNI, puesto, fecha de ingreso/cese,
       horario) que no existe en los insumos del biométrico, y para el cuadre
       contra el resultado de Izumi. Ningún cálculo de asistencia se copia de ahí.

Reglas de cálculo (detalle en la hoja SUPUESTOS y en kira_notas_tareo.md):
  - Entrada 09:30 (confirmada en «Reporte de Excepciones»). Salida según el
    horario de la ficha (L-V 19:30 / sáb 18:00, salvo excepciones); el
    biométrico usa 19:30 todos los días y eso se muestra aparte en el cuadre.
  - Tardanza: minuto de entrada (sin segundos) > 09:30; minutos = diferencia
    en minutos enteros (mismo criterio que el biométrico). Sin tolerancia
    general. Tolerancias especiales solo si se cargan en TOLERANCIAS_ESPECIALES.
  - Domingo = DSO (el «Reporte de Turnos» no asigna turno el domingo).
  - Día de corte (hoy): jornada en curso. Quien marcó: entrada + «en curso»
    (sin horas hasta el cierre). Quien no marcó: PEND (no es falta).
  - Una sola marca en día cerrado: INC (horas = 0) y alerta.
  - Horas: última marca - primera marca; con 4 marcas se descuenta el
    refrigerio marcado (2.ª a 3.ª marca). Exceso de refrigerio > 30 min.
  - Redondeo a 2 decimales solo al final (totales).

MODO v2 (por defecto desde el 07/12/2026): la fuente de verdad es el libro de
RR. HH. insumos/referencia_izumi/CONTROL_ASISTENCIA_2026.xlsx (solo lectura):
  - PERIODOS_LABORALES: personas del mes (un periodo = una fila), ID del
    huellero, condición PLANILLA/RXH, COD_HORARIO, ingreso/cese (antes del
    ingreso = SING; después del cese = CESADO, nunca FALTA), CONTROLA_ASISTENCIA
    (NO = NC) y SIN_MARCA_SALIDA (SI = salida por defecto = fin del horario).
  - CONFIGURACION_HORARIOS: entrada/salida L-V y sábado, día de descanso y
    refrigerio máximo por COD_HORARIO.
  - CONFIGURACION_TARDANZAS: la fila con VIGENTE_DESDE más reciente (no futura)
    para cada día: TOLERANCIA_MIN, FORMA_DE_CONTAR (DESDE_ENTRADA = dentro de la
    tolerancia no hay tardanza y, si se pasa, cuentan todos los minutos;
    SOLO_EXCESO = cuentan solo los minutos sobre la tolerancia), IMPORTE_POR_MINUTO
    y APLICA_A (PLANILLA / PLANILLA Y RXH / NINGUNO).
  - CONFIGURACION_GENERAL: SEPARACION_MIN_MARCAS (marcas repetidas) y
    DIAS_ALERTA_SIN_MARCAS.
  - CALENDARIO_FERIADOS (FER / FERL / DSC / DNL / REV), BASE_INCIDENCIAS (código
    de día completo; ANULADO no se aplica), BASE_PERMISOS (minutos con/sin goce;
    no anulan la tardanza), BASE_JUSTIFICANTES (minutos justificados; vacío =
    todos) y BASE_CORRECCIONES (reemplazan la marca; la original no se toca).
  - HORAS = horas brutas (última - primera marca), igual que la columna HORAS de
    Izumi; HORAS NETAS (descuenta el refrigerio marcado) va en columna aparte.
  - Día de corte: quien marcó entrada queda PROVISIONAL con salida asumida = fin
    del horario (igual que Izumi); quien no marcó queda PEND.
  MODO v1: reproduce el tareo v1 (solo biométrico + ficha del TAREO_2026).

Uso (desde la raíz del repo):
  python3 clientes/corporacion-aji/trabajo/kira_tareo_diciembre.py \
      [--modo v2|v1] [--corte 2026-12-07] [--anio 2026 --mes 12]
"""

import argparse
import math
import os
import re
from collections import OrderedDict, defaultdict
from datetime import date, datetime, time, timedelta

import openpyxl
import xlrd
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

VERSION = "kira-1.0"          # se reemplaza por kira-2.0 en modo v2 (ver main)
AQUI = os.path.dirname(os.path.abspath(__file__))
CLIENTE_DIR = os.path.normpath(os.path.join(AQUI, ".."))
CLIENTE = "corporacion-aji"

MESES = ["ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO",
         "AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"]
DIAS_LARGO = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
DIAS_CORTO = ["L", "M", "M", "J", "V", "S", "D"]

HORARIO_BIOMETRICO = (9 * 60 + 30, 19 * 60 + 30)   # confirmado en el .xls
REFRIGERIO_PERMITIDO_MIN = 30                       # [VALIDAR] criterio de Izumi
DUPLICADO_SEG = 120                                 # marcas repetidas
# Tolerancias especiales por fecha: {date: (minutos, "motivo")}. Vacío a
# propósito: no figuran en los insumos del biométrico (ver notas).
TOLERANCIAS_ESPECIALES = {}

TOTALES = ["ASIST", "TARD.", "MIN TARD.", "MIN INJUST.", "FALTA", "FJ", "DM", "VAC",
           "LCG", "LSG", "LPM", "LPP", "DC", "FER", "FERL", "DSC", "REV", "INC",
           "SING", "CESADO", "HORAS", "EXC. REF. (MIN)", "DIAS ASISTIDOS", "TOTAL DIAS"]

# ---------------------------------------------------------------------------
# Estilos (copiados de los archivos de Izumi)
# ---------------------------------------------------------------------------
AZUL = "1F4E78"
AZUL2 = "2F75B5"
VERDE = "375623"
F = {k: PatternFill("solid", fgColor=v) for k, v in {
    "azul": AZUL, "azul2": AZUL2, "verde": VERDE, "tard": "FFF2CC", "falta": "F4B6B6",
    "fj": "DDEBF7", "sing": "D9D9D9", "ces": "BFBFBF", "dso": "EDEDED", "fer": "E4DFEC",
    "ferl": "FCE4D6", "dnl": "E2EFDA", "vac": "C6EFCE", "dm": "FFEB9C", "lsg": "F8CBAD",
    "inc": "F8CBAD", "rev": "FFC000", "nc": "F2F2F2", "pend": "FFFFFF", "tot": "DDEBF7",
    "jf_falta": "F8CBAD", "ok": "C6EFCE", "dif": "FCE4D6"}.items()}
THIN = Side(style="thin", color="BFBFBF")
BORDE = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTRO = Alignment(horizontal="center", vertical="center", wrap_text=True)
CODIGO_FILL = {"FALTA": "falta", "FJ": "fj", "SING": "sing", "CESADO": "ces", "CES": "ces",
               "DSO": "dso", "FER": "fer", "FERL": "ferl", "DSC": "fj", "DNL": "dnl",
               "VAC": "vac", "DM": "dm", "LCG": "dnl", "LSG": "lsg", "LPM": "dnl",
               "LPP": "dnl", "DC": "fj", "SUSP": "lsg", "OTRO": "dso", "INC": "inc",
               "REV": "rev", "NC": "nc", "PEND": "pend"}
LEYENDA = [
    [("ASIST", "Asistio a tiempo"), ("TARD.", "Tardanza"), ("FALTA", "Falta injustificada")],
    [("FJ", "Falta justificada"), ("SING", "Sin ingreso (aun no entraba)"),
     ("CESADO", "Ya ceso (en la cuadricula se ve como CES)")],
    [("DSO", "Descanso semanal (domingo)"), ("FER", "Feriado no laborado"),
     ("FERL", "Feriado laborado (sin canje)")],
    [("DSC", "Descanso por canje de feriado"), ("DNL", "Dia no laborable adoptado por la empresa"),
     ("VAC", "Vacaciones")],
    [("DM", "Descanso medico"), ("LCG", "Licencia con goce"), ("LSG", "Licencia sin goce")],
    [("LPM", "Licencia por maternidad"), ("LPP", "Licencia por paternidad"),
     ("DC", "Descanso compensatorio (por feriado trabajado)")],
    [("SUSP", "Suspension"), ("OTRO", "Otra incidencia de dia completo"),
     ("INC", "Marca incompleta (una sola marca)")],
    [("REV", "Revisar (no vino en feriado canjeado)"), ("NC", "No controla asistencia (no marca)"),
     ("PEND", "Pendiente: jornada de hoy aun no termina / sin marca todavia (no es falta)")],
]


def font(b=False, color=None, sz=9):
    return Font(bold=b, color=color, size=sz)


def hhmm(t):
    return t.strftime("%H:%M") if t else None


def tmin(t):
    """Minuto del día sin segundos (criterio del biométrico)."""
    return t.hour * 60 + t.minute


def mtxt(m):
    return f"{m // 60:02d}:{m % 60:02d}"


# ---------------------------------------------------------------------------
# Lectura de insumos
# ---------------------------------------------------------------------------
def leer_dat(ruta):
    """Lee el attlog.dat (TAB, CRLF, ID con espacios). Devuelve lista de marcas."""
    with open(ruta, "rb") as fh:
        crudo = fh.read()
    try:
        texto = crudo.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = crudo.decode("latin-1")
    marcas, invalidas = [], []
    for n, linea in enumerate(texto.splitlines(), 1):
        if not linea.strip():
            continue
        partes = [p.strip() for p in linea.split("\t")]
        try:
            ts = datetime.strptime(partes[1], "%Y-%m-%d %H:%M:%S")
            ident = str(int(partes[0]))
        except (IndexError, ValueError):
            invalidas.append((n, linea[:60]))
            continue
        extra = partes[2:] + [""] * 4
        marcas.append({"id": ident, "ts": ts, "verif": extra[0], "estado": extra[1],
                       "codigo": extra[2], "otro": extra[3], "linea": n})
    return marcas, invalidas


def _id(v):
    if isinstance(v, float):
        return str(int(v))
    return str(v).strip()


def leer_report_xls(ruta):
    wb = xlrd.open_workbook(ruta)
    # Maestro y turnos
    sh = wb.sheet_by_name("Reporte de Turnos")
    periodo = sh.cell_value(1, 1)
    cab_dias = [int(x) for x in sh.row_values(2)[3:] if x != ""]
    maestro = OrderedDict()
    for r in range(4, sh.nrows):
        fila = sh.row_values(r)
        if fila[0] == "":
            continue
        turnos = {d: (fila[3 + i] != "") for i, d in enumerate(cab_dias)}
        maestro[_id(fila[0])] = {"nombre": str(fila[1]).strip(),
                                 "depto": str(fila[2]).strip(), "turnos": turnos}
    # Estadístico
    sh = wb.sheet_by_name("Reporte Estadístico")
    est = OrderedDict()
    for r in range(4, sh.nrows):
        f = sh.row_values(r)
        if f[0] == "":
            continue
        norm, real = str(f[11]).split("/")
        est[_id(f[0])] = {"horas_normal": f[3], "horas_real": f[4],
                          "tard_cant": int(f[5]), "tard_min": int(f[6]),
                          "st_cant": int(f[7]), "st_min": int(f[8]),
                          "dias_normal": int(norm), "dias_real": int(real),
                          "falta_dias": int(f[13])}
    # Excepciones (para confirmar el horario)
    sh = wb.sheet_by_name("Reporte de Excepciones")
    exc = []
    for r in range(4, sh.nrows):
        f = sh.row_values(r)
        if f[0] == "":
            continue
        exc.append({"id": _id(f[0]), "fecha": f[3], "ent": f[4], "sal": f[5],
                    "ret": f[8], "st": f[9], "falta": f[10]})
    return periodo, maestro, est, exc


def confirmar_horario(exc):
    """Reconstruye entrada (= hora - retardo) y salida (= hora + salida temprana)."""
    ent, sal = defaultdict(int), defaultdict(int)
    for e in exc:
        if e["ent"] and e["ret"]:
            h, m = map(int, e["ent"].split(":"))
            ent[mtxt(h * 60 + m - int(e["ret"]))] += 1
        if e["sal"] and e["st"]:
            h, m = map(int, e["sal"].split(":"))
            sal[mtxt(h * 60 + m + int(e["st"]))] += 1
    return dict(ent), dict(sal)


def leer_referencia_izumi(ruta, hoja_mes, anio, mes):
    """Ficha de personal + totales de Izumi (hoja del mes) y su BASE_DIARIA del mes."""
    wb = openpyxl.load_workbook(ruta, read_only=True)
    ws = wb[hoja_mes]
    ficha, tot_izq = [], {}
    for fila in ws.iter_rows(min_row=7, values_only=True):
        if fila[0] is None or not isinstance(fila[0], (int, float)):
            break
        p = {"empresa": fila[1], "nombre": fila[2],
             "id": None if fila[3] in (None, "") else str(int(fila[3])),
             "dni": fila[4], "condicion": fila[5], "puesto": fila[6],
             "ingreso": fila[7].date() if isinstance(fila[7], datetime) else None,
             "cese": fila[8].date() if isinstance(fila[8], datetime) else None,
             "horario": fila[9]}
        ficha.append(p)
        tot_izq[p["id"] or ("NC:" + str(len(ficha)))] = dict(zip(TOTALES, fila[72:96]))
    base = {}
    ws = wb["BASE_DIARIA"]
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i < 4 or not isinstance(r[0], datetime):
            continue
        if r[0].year == anio and r[0].month == mes and r[5] not in (None, ""):
            base[(str(r[5]), r[0].date())] = {
                "codigo": r[10], "horas": r[19] or 0, "brutas": r[16] or 0,
                "entrada": r[11], "salida": r[14], "min_tard": r[20] or 0,
                "min_just": r[21] or 0, "min_injust": r[22] or 0, "sal_ant": r[23] or 0,
                "origen": r[28], "obs": r[29] or "", "notas": r[30] or ""}
    wb.close()
    return ficha, tot_izq, base


def parse_horario(txt):
    """'L-V 09:30-19:30 / sab 09:30-18:00' -> {weekday: (ini_min, fin_min)}."""
    res = {}
    if not txt:
        return {d: HORARIO_BIOMETRICO for d in range(6)}
    for bloque in str(txt).split("/"):
        m = re.search(r"([A-Za-z\-]+)\s+(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})", bloque)
        if not m:
            continue
        dias = m.group(1).lower()
        rango = (int(m.group(2)) * 60 + int(m.group(3)), int(m.group(4)) * 60 + int(m.group(5)))
        if dias in ("l-v", "lv"):
            for d in range(5):
                res[d] = rango
        elif dias.startswith("l-s"):
            for d in range(6):
                res[d] = rango
        elif dias.startswith("sab"):
            res[5] = rango
        elif dias.startswith("dom"):
            res[6] = rango
    return res or {d: HORARIO_BIOMETRICO for d in range(6)}


# ---------------------------------------------------------------------------
# Cálculo diario
# ---------------------------------------------------------------------------
def depurar_marcas(marcas):
    """Ordena y marca repetidas (misma persona, < DUPLICADO_SEG)."""
    marcas.sort(key=lambda m: (m["id"], m["ts"]))
    ultimo = {}
    for m in marcas:
        prev = ultimo.get(m["id"])
        if prev and (m["ts"] - prev).total_seconds() < DUPLICADO_SEG:
            m["descartada"], m["motivo"] = "SI", f"Marca repetida (< {DUPLICADO_SEG // 60} min de la anterior)"
        else:
            m["descartada"], m["motivo"] = "NO", None
            ultimo[m["id"]] = m["ts"]
    return marcas


def calcular_dia(p, d, marcas_dia, corte, turno_bio):
    """Devuelve el registro diario de una persona."""
    wd = d.weekday()
    horario = p["horario_dict"]
    r = OrderedDict(fecha=d, codigo="", entrada=None, sal_ref=None, ret_ref=None, salida=None,
                    n=len(marcas_dia), brutas=0.0, ref_min=0, exc_ref=0, netas=0.0,
                    min_tard=0, min_just=0, min_injust=0, sal_ant=0, sal_ant_bio=0,
                    origen=None, obs=[], nota=[], celda_i="", celda_s="", estilo=None,
                    presente=False, cerrado=d < corte)
    if d > corte:
        return r  # aún no ocurre: celda vacía
    laborable = (wd in horario) and (turno_bio if turno_bio is not None else wd != 6)
    if p["id"] is None:
        r["codigo"] = "NC" if laborable else "DSO"
        r["celda_i"] = r["celda_s"] = r["codigo"]
        return r
    if p["cese"] and d > p["cese"]:
        r["codigo"], r["celda_i"], r["celda_s"] = "CESADO", "CES", "CES"
        return r
    if p["ingreso"] and d < p["ingreso"]:
        r["codigo"] = r["celda_i"] = r["celda_s"] = "SING"
        return r
    if not laborable and not marcas_dia:
        r["codigo"] = r["celda_i"] = r["celda_s"] = "DSO"
        return r
    ini, fin = horario.get(wd, HORARIO_BIOMETRICO)
    medio = (ini + fin) // 2
    ts = [m["ts"] for m in marcas_dia]
    if not ts:
        if d == corte:
            r["codigo"] = r["celda_i"] = r["celda_s"] = "PEND"
            r["obs"].append("Jornada en curso: sin marca todavia (no se marca falta)")
        else:
            r["codigo"] = r["celda_i"] = r["celda_s"] = "FALTA"
        return r

    r["presente"], r["origen"] = True, "MARCA"
    if not laborable:
        r["obs"].append("Registro marca en dia de descanso")
    # Asignación de marcas
    if d == corte:
        r["entrada"] = ts[0] if tmin(ts[0]) < medio else None
        if len(ts) >= 3:
            r["sal_ref"], r["ret_ref"] = ts[1], ts[2]
        if len(ts) in (2, 4) and tmin(ts[-1]) >= fin:
            r["salida"] = ts[-1]
    elif len(ts) == 1:
        if tmin(ts[0]) < medio:
            r["entrada"] = ts[0]
        else:
            r["salida"] = ts[0]
    else:
        r["entrada"], r["salida"] = ts[0], ts[-1]
        if len(ts) >= 4:
            r["sal_ref"], r["ret_ref"] = ts[1], ts[2]
    # Tardanza (minutos enteros, como el biométrico)
    if r["entrada"]:
        tard = max(0, tmin(r["entrada"]) - ini)
        tol = TOLERANCIAS_ESPECIALES.get(d)
        if tard and tol:
            if tard <= tol[0]:
                r["min_just"] = tard
                r["nota"].append(f"Ingreso {hhmm(r['entrada'])}, dentro de la tolerancia "
                                 f"de {tol[0]} min: {tol[1]}")
                tard_inj = 0
            else:
                tard_inj = tard - tol[0]
                r["nota"].append(f"Ingreso {hhmm(r['entrada'])}, paso la tolerancia de "
                                 f"{tol[0]} min ({tol[1]}): tardanza {tard_inj} min")
            r["min_tard"], r["min_injust"] = tard_inj, tard_inj
        else:
            r["min_tard"] = r["min_injust"] = tard
    # Salida anticipada (horario de ficha y horario del biométrico)
    if r["salida"]:
        r["sal_ant"] = max(0, fin - tmin(r["salida"]))
        r["sal_ant_bio"] = max(0, HORARIO_BIOMETRICO[1] - tmin(r["salida"]))
    # Horas
    if r["cerrado"] and r["entrada"] and r["salida"]:
        r["brutas"] = (r["salida"] - r["entrada"]).total_seconds() / 3600
        if r["sal_ref"] and r["ret_ref"]:
            r["ref_min"] = tmin(r["ret_ref"]) - tmin(r["sal_ref"])   # minutos enteros
            r["exc_ref"] = max(0, r["ref_min"] - REFRIGERIO_PERMITIDO_MIN)
            r["netas"] = r["brutas"] - r["ref_min"] / 60
        else:
            r["netas"] = r["brutas"]
    # Código del día y celdas
    if d == corte:
        r["codigo"] = "TARD." if r["min_injust"] else "ASIST"
        r["celda_i"] = hhmm(r["entrada"]) or "INC"
        r["celda_s"] = hhmm(r["salida"]) if r["salida"] else "en curso"
        r["origen"] = "MARCA (PROVISIONAL)"
        r["nota"].append(f"Jornada en curso: marcas {', '.join(hhmm(t) for t in ts)}. "
                         "Horas y salida se calculan al cerrar el dia.")
    elif r["entrada"] and r["salida"]:
        r["codigo"] = "TARD." if r["min_injust"] else "ASIST"
        r["celda_i"], r["celda_s"] = hhmm(r["entrada"]), hhmm(r["salida"])
        if len(ts) == 3:
            r["obs"].append(f"3 marcas ({', '.join(hhmm(t) for t in ts)}): se usan la "
                            "primera y la ultima; refrigerio no descontado")
            r["nota"].append("3 marcas: se usan la primera y la ultima")
        if len(ts) > 4:
            r["obs"].append(f"{len(ts)} marcas: se usan la primera y la ultima; "
                            "refrigerio = 2.a a 3.a marca")
    else:
        r["codigo"] = "INC"
        unica = ts[0]
        if r["entrada"]:
            r["celda_i"], r["celda_s"] = hhmm(unica), "INC"
            falta = "salida"
        else:
            r["celda_i"], r["celda_s"] = "INC", hhmm(unica)
            falta = "entrada"
        r["obs"].append(f"Una sola marca ({hhmm(unica)}): falta la {falta}. Horas = 0 "
                        "hasta que RR. HH. registre la correccion")
        r["nota"].append(f"Una sola marca ({hhmm(unica)}): falta la {falta}")
    return r


def totales_persona(dias):
    t = OrderedDict((k, 0) for k in TOTALES)
    for r in dias:
        c = r["codigo"]
        if c == "ASIST":
            t["ASIST"] += 1
        elif c == "TARD.":
            t["TARD."] += 1
        elif c in t:
            t[c] += 1
        t["MIN TARD."] += r["min_tard"]
        t["MIN INJUST."] += r["min_injust"]
        t["HORAS"] += r["netas"]
        t["EXC. REF. (MIN)"] += r["exc_ref"]
        if r["presente"]:
            t["DIAS ASISTIDOS"] += 1
        if c and c not in ("DSO", "PEND", "NC"):
            t["TOTAL DIAS"] += 1
    t["HORAS"] = round(t["HORAS"], 2)
    t["_BRUTAS"] = round(sum(r["brutas"] for r in dias), 2)
    return t


# ---------------------------------------------------------------------------
# MODO v2: libro de RR. HH. CONTROL_ASISTENCIA (fuente de verdad)
# ---------------------------------------------------------------------------
TOTALES_V2 = TOTALES + ["HORAS NETAS"]
DIAS_SEMANA_ES = {"LUNES": 0, "MARTES": 1, "MIERCOLES": 2, "JUEVES": 3, "VIERNES": 4,
                  "SABADO": 5, "DOMINGO": 6}
CODIGOS_DIA_COMPLETO = {"FJ", "DM", "VAC", "LCG", "LSG", "LPM", "LPP", "DC", "SUSP", "OTRO",
                        "DSC", "DNL"}


def _d(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return None


def _t2m(v):
    """time/datetime -> minutos del día (None si vacío)."""
    if isinstance(v, datetime):
        v = v.time()
    if isinstance(v, time):
        return v.hour * 60 + v.minute
    return None


def _txt(v):
    if v is None or (isinstance(v, str) and (not v.strip() or v.startswith("="))):
        return None
    return str(v).strip()


def _filas(ws, fila_cab=4):
    """Devuelve (cabecera, filas como dict) de una hoja del CONTROL (encabezado en la fila 4)."""
    filas = list(ws.iter_rows(values_only=True))
    # Encabezado = primera fila con 2 o más textos (las filas 1-2 son título y ayuda)
    fila_cab = next((i + 1 for i, f in enumerate(filas[:8])
                     if sum(isinstance(v, str) and bool(v.strip()) for v in f) >= 2), fila_cab)
    cab = [str(c).strip() if c is not None else "" for c in filas[fila_cab - 1]]
    res = []
    for f in filas[fila_cab:]:
        if not any(v is not None for v in f):
            continue
        res.append({cab[j]: f[j] for j in range(min(len(cab), len(f))) if cab[j]})
    return res


def leer_control(ruta):
    """Lee el libro CONTROL_ASISTENCIA (solo lectura). Ignora las columnas con fórmulas."""
    wb = openpyxl.load_workbook(ruta, read_only=True)
    c = {}
    gen = {}
    for f in _filas(wb["CONFIGURACION_GENERAL"], 3):
        if f.get("PARAMETRO"):
            gen[str(f["PARAMETRO"]).strip()] = f.get("VALOR")
    c["general"] = gen
    c["horarios"] = {}
    for f in _filas(wb["CONFIGURACION_HORARIOS"], 3):
        cod = _txt(f.get("COD_HORARIO"))
        if not cod:
            continue
        desc = _txt(f.get("DIA_DESCANSO")) or "DOMINGO"
        lv = (_t2m(f.get("ENTRADA_LV")), _t2m(f.get("SALIDA_LV")))
        sab = (_t2m(f.get("ENTRADA_SAB")), _t2m(f.get("SALIDA_SAB")))
        dias = {}
        for wd in range(7):
            if wd == DIAS_SEMANA_ES.get(desc.upper(), 6):
                continue
            rango = sab if wd == 5 else lv
            if wd == 6:   # domingo laborable: se asume el horario L-V [VALIDAR]
                rango = lv
            if rango[0] is not None and rango[1] is not None:
                dias[wd] = rango
        c["horarios"][cod] = {"desc": _txt(f.get("DESCRIPCION")) or cod, "dias": dias,
                              "ref_max": int(f.get("REFRIGERIO_MAX_MIN") or REFRIGERIO_PERMITIDO_MIN),
                              "descanso": desc}
    c["tardanzas"] = sorted(
        [{"desde": _d(f.get("VIGENTE_DESDE")), "tol": int(f.get("TOLERANCIA_MIN") or 0),
          "forma": (_txt(f.get("FORMA_DE_CONTAR")) or "DESDE_ENTRADA").upper(),
          "importe": float(f.get("IMPORTE_POR_MINUTO") or 0),
          "aplica": (_txt(f.get("APLICA_A")) or "PLANILLA Y RXH").upper(),
          "obs": _txt(f.get("OBSERVACIONES")) or ""}
         for f in _filas(wb["CONFIGURACION_TARDANZAS"], 3) if _d(f.get("VIGENTE_DESDE"))],
        key=lambda x: x["desde"])
    c["feriados"] = {}
    for f in _filas(wb["CALENDARIO_FERIADOS"]):
        d = _d(f.get("FECHA"))
        if d:
            c["feriados"][d] = {"nombre": _txt(f.get("NOMBRE")), "tipo": (_txt(f.get("TIPO")) or "").upper(),
                                "decision": (_txt(f.get("DECISION_EMPRESA")) or "").upper(),
                                "canje": _d(f.get("FECHA_DESCANSO_CANJE"))}
    c["canjes"] = {v["canje"]: k for k, v in c["feriados"].items() if v["canje"]}
    c["periodos"] = []
    for f in _filas(wb["PERIODOS_LABORALES"]):
        idp = _txt(f.get("ID_PERIODO"))
        if not idp:
            continue
        hue = f.get("ID_HUELLERO")
        hue = None if hue in (None, "") else str(int(float(hue)))
        c["periodos"].append({
            "id_periodo": idp, "dni": _txt(f.get("DNI")), "nombre": _txt(f.get("APELLIDOS_Y_NOMBRES")),
            "id": hue, "empresa": _txt(f.get("EMPRESA")),
            "condicion": (_txt(f.get("CONDICION")) or "").upper() or None,
            "puesto": _txt(f.get("PUESTO")), "cod_horario": _txt(f.get("COD_HORARIO")) or "H1",
            "ingreso": _d(f.get("FECHA_INGRESO")), "cese": _d(f.get("FECHA_CESE")),
            "controla": (_txt(f.get("CONTROLA_ASISTENCIA")) or "SI").upper() != "NO",
            "sin_salida": (_txt(f.get("SIN_MARCA_SALIDA")) or "NO").upper() == "SI"})
    c["incidencias"] = [
        {"id_periodo": _txt(f.get("ID_PERIODO")), "codigo": (_txt(f.get("CODIGO")) or "").upper(),
         "desde": _d(f.get("FECHA_DESDE")), "hasta": _d(f.get("FECHA_HASTA")) or _d(f.get("FECHA_DESDE")),
         "motivo": _txt(f.get("MOTIVO")) or "", "estado": (_txt(f.get("ESTADO")) or "").upper()}
        for f in _filas(wb["BASE_INCIDENCIAS"]) if _txt(f.get("ID_PERIODO")) and _d(f.get("FECHA_DESDE"))]
    c["permisos"] = [
        {"id_periodo": _txt(f.get("ID_PERIODO")), "fecha": _d(f.get("FECHA")),
         "sal": _t2m(f.get("HORA_SALIDA")), "ret": _t2m(f.get("HORA_RETORNO")),
         "tipo": (_txt(f.get("TIPO")) or "PERMISO").upper(), "goce": (_txt(f.get("GOCE")) or "").upper(),
         "motivo": _txt(f.get("MOTIVO")) or "", "estado": (_txt(f.get("ESTADO")) or "").upper()}
        for f in _filas(wb["BASE_PERMISOS"]) if _txt(f.get("ID_PERIODO")) and _d(f.get("FECHA"))]
    c["justificantes"] = [
        {"id_periodo": _txt(f.get("ID_PERIODO")), "fecha": _d(f.get("FECHA")),
         "min": None if f.get("MINUTOS_JUSTIFICADOS") in (None, "") else int(f.get("MINUTOS_JUSTIFICADOS")),
         "motivo": _txt(f.get("MOTIVO")) or ""}
        for f in _filas(wb["BASE_JUSTIFICANTES"]) if _txt(f.get("ID_PERIODO")) and _d(f.get("FECHA"))]
    c["correcciones"] = [
        {"id_periodo": _txt(f.get("ID_PERIODO")), "fecha": _d(f.get("FECHA")),
         "entrada": f.get("ENTRADA"), "sal_ref": f.get("SALIDA_REFRIGERIO"),
         "ret_ref": f.get("RETORNO_REFRIGERIO"), "salida": f.get("SALIDA"),
         "motivo": _txt(f.get("MOTIVO")) or "", "autoriza": _txt(f.get("AUTORIZA"))}
        for f in _filas(wb["BASE_CORRECCIONES"]) if _txt(f.get("ID_PERIODO")) and _d(f.get("FECHA"))]
    wb.close()
    return c


def regla_tardanza(ctrl, d):
    """Fila de CONFIGURACION_TARDANZAS vigente el día d (VIGENTE_DESDE más reciente <= d)."""
    vig = [t for t in ctrl["tardanzas"] if t["desde"] <= d]
    return vig[-1] if vig else {"desde": None, "tol": 0, "forma": "DESDE_ENTRADA", "importe": 0,
                                "aplica": "PLANILLA Y RXH", "obs": ""}


def personas_v2(ctrl, anio, mes, ndias):
    """Periodos laborales que se cruzan con el mes, ordenados por nombre (como Izumi)."""
    ini, fin = date(anio, mes, 1), date(anio, mes, ndias)
    res = []
    for per in ctrl["periodos"]:
        if per["ingreso"] and per["ingreso"] > fin:
            continue
        if per["cese"] and per["cese"] < ini:
            continue
        p = dict(per)
        h = ctrl["horarios"].get(p["cod_horario"])
        p["horario"] = h["desc"] if h else p["cod_horario"]
        p["horario_dict"] = h["dias"] if h else {wd: HORARIO_BIOMETRICO for wd in range(6)}
        p["ref_max"] = h["ref_max"] if h else REFRIGERIO_PERMITIDO_MIN
        p["inc"] = [x for x in ctrl["incidencias"] if x["id_periodo"] == p["id_periodo"]]
        p["perm"] = [x for x in ctrl["permisos"] if x["id_periodo"] == p["id_periodo"]]
        p["just"] = [x for x in ctrl["justificantes"] if x["id_periodo"] == p["id_periodo"]]
        p["corr"] = [x for x in ctrl["correcciones"] if x["id_periodo"] == p["id_periodo"]]
        res.append(p)
    res.sort(key=lambda x: (x["nombre"] or ""))
    return res


def _ts(d, v):
    """Hora corregida (time) -> datetime del día d."""
    if isinstance(v, datetime):
        v = v.time()
    return datetime.combine(d, v) if isinstance(v, time) else None


def calcular_dia_v2(p, d, marcas_dia, corte, ctrl):
    """Registro diario con las reglas del libro CONTROL_ASISTENCIA (modo v2)."""
    wd = d.weekday()
    horario = p["horario_dict"]
    r = OrderedDict(fecha=d, codigo="", entrada=None, sal_ref=None, ret_ref=None, salida=None,
                    n=len(marcas_dia), brutas=0.0, ref_min=0, exc_ref=0, netas=0.0,
                    min_tard=0, min_just=0, min_injust=0, tard_bruto=0, sal_ant=0, sal_ant_bio=0,
                    perm_cg=0, perm_sg=0, importe=0.0, provisional=False,
                    origen=None, obs=[], nota=[], celda_i="", celda_s="", estilo=None,
                    presente=False, cerrado=d < corte)
    if d > corte:
        return r

    def dia_completo(cod, celda=None):
        r["codigo"] = cod
        r["celda_i"] = r["celda_s"] = celda or cod
        return r

    laborable = wd in horario
    if not p["controla"]:
        return dia_completo("NC" if laborable else "DSO")
    if p["ingreso"] and d < p["ingreso"]:
        return dia_completo("SING")
    if p["cese"] and d > p["cese"]:
        return dia_completo("CESADO", "CES")
    ts = [m["ts"] for m in marcas_dia]
    # Incidencia de día completo (BASE_INCIDENCIAS, no anulada)
    inc = next((x for x in p["inc"] if x["estado"] != "ANULADO" and x["codigo"] in CODIGOS_DIA_COMPLETO
                and x["desde"] <= d <= x["hasta"]), None)
    if inc:
        dia_completo(inc["codigo"])
        r["origen"] = "INCIDENCIA"
        r["obs"].append(f"{inc['codigo']}: {inc['motivo']}")
        if ts:
            r["obs"].append(f"Tiene {len(ts)} marca(s) ese dia: revisar la incidencia")
        return r
    # Feriados y canjes (CALENDARIO_FERIADOS)
    fer = ctrl["feriados"].get(d)
    if d in ctrl["canjes"] and not ts and laborable:
        r["obs"].append(f"Descanso por canje del feriado {ctrl['canjes'][d]:%d/%m}")
        return dia_completo("DSC")
    if fer and laborable:
        if fer["decision"] == "NO SE LABORA" and not ts:
            r["obs"].append(f"Feriado: {fer['nombre']}")
            return dia_completo("FER")
        if fer["decision"] == "SE ACOGE" and not ts:
            r["obs"].append(f"Dia no laborable: {fer['nombre']}")
            return dia_completo("DNL")
        if fer["decision"] == "SE CANJEA" and not ts and d < corte:
            r["obs"].append(f"Feriado canjeado ({fer['nombre']}) sin marcas")
            return dia_completo("REV")
    corr = next((x for x in p["corr"] if x["fecha"] == d), None)
    if not laborable and not ts and not corr:
        return dia_completo("DSO")
    rango = horario.get(wd) or horario.get(0) or HORARIO_BIOMETRICO
    ini, fin = rango
    medio = (ini + fin) // 2
    if not ts and not corr:
        if d == corte:
            r["obs"].append("Jornada en curso: sin marca todavia (no se marca falta)")
            r["codigo"] = "PEND"
            return r            # celdas vacías, como el TAREO de Izumi
        return dia_completo("FALTA")

    # Asignación de marcas
    if d == corte and ts:
        # Jornada en curso: la salida solo se toma si ya pasó el fin del horario
        r["entrada"] = ts[0] if tmin(ts[0]) < medio else None
        if len(ts) >= 3:
            r["sal_ref"], r["ret_ref"] = ts[1], ts[2]
        if len(ts) in (2, 4) and tmin(ts[-1]) >= fin:
            r["salida"] = ts[-1]
        elif len(ts) == 2 and not r["sal_ref"]:
            r["obs"].append(f"Segunda marca {hhmm(ts[1])} del dia en curso (antes del fin del horario): "
                            "se confirma con la siguiente descarga")
    elif len(ts) == 1:
        if tmin(ts[0]) < medio:
            r["entrada"] = ts[0]
        else:
            r["salida"] = ts[0]
    elif len(ts) >= 2:
        r["entrada"], r["salida"] = ts[0], ts[-1]
        if len(ts) >= 4:
            r["sal_ref"], r["ret_ref"] = ts[1], ts[2]
    r["origen"] = "MARCA"
    ent_bio, sal_bio = r["entrada"], r["salida"]
    if corr:   # BASE_CORRECCIONES: reemplaza solo lo que se corrige
        for k in ("entrada", "sal_ref", "ret_ref", "salida"):
            v = _ts(d, corr[k])
            if v:
                r[k] = v
        r["origen"] = "CORRECCION"
        r["nota"].append(f"Corregido: {corr['motivo']}"
                         + (f" (autoriza {corr['autoriza']})" if corr["autoriza"] else ""))
    r["presente"] = True
    if not laborable:
        r["obs"].append("Registro marca en dia de descanso")
    if fer and laborable and fer["decision"] in ("NO SE LABORA", "SE LABORA"):
        r["obs"].append(f"Trabajo en feriado ({fer['nombre']}): ver CONTROL_FERIADOS")
    if d in ctrl["canjes"]:
        r["obs"].append(f"Marco en su dia de descanso por canje del feriado {ctrl['canjes'][d]:%d/%m}")
    # Salida faltante: día en curso (provisional) o salida por defecto
    if r["entrada"] and not r["salida"]:
        if d == corte:
            r["salida"] = datetime.combine(d, time(fin // 60, fin % 60))
            r["provisional"] = True
            r["obs"].append(f"PROVISIONAL: dia en curso, salida asumida {mtxt(fin)}")
            r["nota"].append(f"Dia en curso: salida asumida {mtxt(fin)} (provisional).")
        elif p["sin_salida"]:
            r["salida"] = datetime.combine(d, time(fin // 60, fin % 60))
            r["obs"].append("Salida por defecto (no marca salida)")
    # Tardanza (CONFIGURACION_TARDANZAS vigente + BASE_JUSTIFICANTES)
    if r["entrada"]:
        regla = regla_tardanza(ctrl, d)
        real = max(0, tmin(r["entrada"]) - ini)
        r["tard_bruto"] = max(0, tmin(ent_bio) - ini) if ent_bio else 0
        aplica = regla["aplica"] == "PLANILLA Y RXH" or regla["aplica"] == (p["condicion"] or "")
        if not aplica:
            if real:
                r["obs"].append(f"Tardanza de {real} min no aplica a {p['condicion']} "
                                f"(regla vigente desde {regla['desde']:%d/%m/%Y})")
            real = 0
        elif real and regla["tol"]:
            if real <= regla["tol"]:
                r["nota"].append(f"Ingreso {hhmm(r['entrada'])}, dentro de la tolerancia de "
                                 f"{regla['tol']} min: {regla['obs']}")
                real = 0
            else:
                if regla["forma"] == "SOLO_EXCESO":
                    real -= regla["tol"]
                r["nota"].append(f"Ingreso {hhmm(r['entrada'])}, paso la tolerancia de {regla['tol']} "
                                 f"min ({regla['obs']}): tardanza {real} min.")
        r["min_tard"] = real
        js = [x for x in p["just"] if x["fecha"] == d]
        if real and js:
            jm = sum(real if x["min"] is None else x["min"] for x in js)
            r["min_just"] = min(real, jm)
            r["nota"].append(f"Tardanza justificada ({r['min_just']} min): "
                             + "; ".join(x["motivo"] for x in js))
        r["min_injust"] = real - r["min_just"]
        r["importe"] = r["min_injust"] * regla["importe"]
    # Permisos por horas (no anulan la tardanza: solo se informan)
    for x in p["perm"]:
        if x["fecha"] != d or x["estado"] == "ANULADO":
            continue
        dur = (x["ret"] - x["sal"]) if (x["sal"] is not None and x["ret"] is not None) else 0
        if x["goce"] == "SIN GOCE":
            r["perm_sg"] += dur
        else:
            r["perm_cg"] += dur
        r["nota"].append(f"{x['tipo'].capitalize()} {mtxt(x['sal']) if x['sal'] is not None else ''}-"
                         f"{mtxt(x['ret']) if x['ret'] is not None else ''} ({dur} min, "
                         f"{x['goce'] or 'goce por definir'}): {x['motivo']}")
    # Salida anticipada
    if r["salida"] and not r["provisional"]:
        r["sal_ant"] = max(0, fin - tmin(r["salida"]))
    if sal_bio:
        r["sal_ant_bio"] = max(0, HORARIO_BIOMETRICO[1] - tmin(sal_bio))
    # Horas (brutas = salida - entrada; netas descuentan el refrigerio marcado)
    if r["entrada"] and r["salida"]:
        r["brutas"] = max(0.0, (r["salida"] - r["entrada"]).total_seconds() / 3600)
        if r["sal_ref"] and r["ret_ref"]:
            r["ref_min"] = tmin(r["ret_ref"]) - tmin(r["sal_ref"])
            r["exc_ref"] = max(0, r["ref_min"] - p["ref_max"])
        r["netas"] = r["brutas"] - r["ref_min"] / 60
    # Código y celdas
    if r["entrada"] and r["salida"]:
        r["codigo"] = "TARD." if r["min_tard"] else "ASIST"
        r["celda_i"] = hhmm(r["entrada"])
        r["celda_s"] = "en curso" if r["provisional"] else hhmm(r["salida"])
        # Día provisional: ORIGEN se mantiene (MARCA), como Izumi; la observación dice PROVISIONAL
        if len(ts) == 3 and d != corte:
            r["obs"].append(f"3 marcas ({', '.join(hhmm(t) for t in ts)}): se usan la primera y "
                            "la ultima; refrigerio no descontado")
        if len(ts) > 4:
            r["obs"].append(f"{len(ts)} marcas: se usan la primera y la ultima; refrigerio = 2.a a 3.a marca")
    else:
        r["codigo"] = "INC"
        unica = r["entrada"] or r["salida"]
        if r["entrada"]:
            r["celda_i"], r["celda_s"], falta = hhmm(unica), "INC", "salida"
        else:
            r["celda_i"], r["celda_s"], falta = "INC", hhmm(unica), "entrada"
        r["obs"].append(f"Una sola marca ({hhmm(unica)}): falta la {falta}. Horas = 0 hasta que "
                        "RR. HH. registre la correccion en BASE_CORRECCIONES")
        r["nota"].append(f"Una sola marca ({hhmm(unica)}): falta la {falta}")
    return r


def totales_persona_v2(dias):
    t = OrderedDict((k, 0) for k in TOTALES_V2)
    for r in dias:
        c = r["codigo"]
        if c in t and c not in ("HORAS",):
            t[c] += 1
        t["MIN TARD."] += r["min_tard"]
        t["MIN INJUST."] += r["min_injust"]
        t["HORAS"] += round(r["brutas"], 2)        # criterio de Izumi: suma de horas del dia
        t["HORAS NETAS"] += round(r["netas"], 2)   # redondeadas (= suma de BASE_DIARIA)
        t["EXC. REF. (MIN)"] += r["exc_ref"]
        if r["presente"]:
            t["DIAS ASISTIDOS"] += 1
        if c and c not in ("DSO", "PEND", "NC"):
            t["TOTAL DIAS"] += 1
    t["CESADO"] = sum(1 for r in dias if r["codigo"] == "CESADO")
    t["_BRUTAS"] = round(t["HORAS"], 2)
    t["_NETAS"] = round(t["HORAS NETAS"], 2)
    t["HORAS"] = round(t["HORAS"], 2)
    t["HORAS NETAS"] = round(t["HORAS NETAS"], 2)
    t["_BRUTAS_SIN_REDONDEO"] = round(sum(r["brutas"] for r in dias), 2)
    return t


def _hm(v):
    if isinstance(v, datetime):
        v = v.time()
    return v.strftime("%H:%M") if isinstance(v, time) else None


def causa_v2(r, bi):
    """Explica una diferencia día a día entre Kira v2 e Izumi (sin nombres)."""
    causas = []
    if r["codigo"] != bi["codigo"]:
        causas.append(f"Codigo distinto ({bi['codigo']} / {r['codigo']})")
    if _hm(bi["entrada"]) != hhmm(r["entrada"]) or _hm(bi["salida"]) != hhmm(r["salida"]):
        causas.append(f"Marcas distintas (Izumi {_hm(bi['entrada'])}-{_hm(bi['salida'])}; "
                      f"Kira {hhmm(r['entrada'])}-{hhmm(r['salida'])})")
    if (bi["min_tard"] or 0) != r["min_tard"] or (bi["min_injust"] or 0) != r["min_injust"]:
        causas.append("Minutos de tardanza distintos")
    if abs(round(r["brutas"], 2) - (bi["brutas"] or 0)) >= 0.005:
        dh = round(r["brutas"] - (bi["brutas"] or 0), 3)
        causas.append("Redondeo de horas (Izumi redondea cada dia; Kira solo el total)"
                      if abs(dh) < 0.01 else f"Horas brutas distintas ({dh:+.2f} h)")
    return "; ".join(causas)


def cuadre_izumi_v2(personas, tot_izumi, base_izumi, corte):
    """Cuadre por persona y por día contra TAREO_2026 (HORAS = brutas, como Izumi)."""
    dif, res = [], []
    nc_keys = iter([k for k in tot_izumi if k.startswith("NC:")])
    for p in personas:
        key = p["id"] or next(nc_keys, None)
        ti = tot_izumi.get(key, {})
        causas_p = []
        netas_iz = 0.0
        for r in p["dias"]:
            if r["fecha"] > corte or not p["id"]:
                continue
            bi = base_izumi.get((p["id"], r["fecha"]))
            if not bi:
                continue
            netas_iz += bi["horas"] or 0
            causa = causa_v2(r, bi)
            if not causa:
                continue
            causas_p.append(f"{r['fecha']:%d/%m}: {causa}")
            dif.append([r["fecha"], p["id"], bi["codigo"], r["codigo"], bi["min_tard"], r["min_tard"],
                        bi["min_injust"], r["min_injust"], round(bi["brutas"] or 0, 2),
                        round(r["brutas"], 2), round(r["brutas"] - (bi["brutas"] or 0), 2), causa])
        k = p["tot"]
        fila = [p["id"] or "-", p["condicion"]]
        for c in ("ASIST", "TARD.", "MIN TARD.", "MIN INJUST.", "FALTA", "INC", "SING",
                  "HORAS", "EXC. REF. (MIN)", "DIAS ASISTIDOS", "TOTAL DIAS"):
            vi, vk = ti.get(c) or 0, k[c]
            fila += [vi, vk, round(vk - vi, 2)]
        fila += [round(netas_iz, 2), k["HORAS NETAS"], round(k["HORAS NETAS"] - netas_iz, 2)]
        if p["id"] and abs(k["HORAS"] - (ti.get("HORAS") or 0)) >= 0.005:
            causas_p.append(f"Total de horas distinto ({k['HORAS'] - (ti.get('HORAS') or 0):+.2f} h)")
        res.append(fila + ["; ".join(causas_p) or "OK"])
    return dif, res


# ---------------------------------------------------------------------------
# Escritura: utilidades
# ---------------------------------------------------------------------------
def celda(ws, fila, col, valor, fill=None, fnt=None, align=CENTRO, borde=True, fmt=None):
    c = ws.cell(row=fila, column=col, value=valor)
    if fill:
        c.fill = F[fill] if isinstance(fill, str) else fill
    c.font = fnt or font()
    if align:
        c.alignment = align
    if borde:
        c.border = BORDE
    if fmt:
        c.number_format = fmt
    return c


def tabla(ws, fila_cab, cabeceras, filas, anchos=None, fmt_col=None):
    for j, h in enumerate(cabeceras, 1):
        celda(ws, fila_cab, j, h, "azul", font(True, "FFFFFF"))
    for i, fila in enumerate(filas, fila_cab + 1):
        for j, v in enumerate(fila, 1):
            fmt = (fmt_col or {}).get(j)
            if isinstance(v, (date, datetime)) and not fmt:
                fmt = "dd/mm/yyyy"
            if isinstance(v, time) and not fmt:
                fmt = "hh:mm:ss"
            celda(ws, i, j, v, align=Alignment(vertical="center", wrap_text=False), fmt=fmt)
    if anchos:
        for j, w in enumerate(anchos, 1):
            ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = ws.cell(row=fila_cab + 1, column=1)


def titulo(ws, t1, t2=None):
    ws["A1"] = t1
    ws["A1"].font = Font(bold=True, color=AZUL, size=14)
    if t2:
        ws["A2"] = t2
        ws["A2"].font = Font(bold=True, color=VERDE, size=10)


# ---------------------------------------------------------------------------
# Principal
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--anio", type=int, default=2026)
    ap.add_argument("--mes", type=int, default=12)
    ap.add_argument("--corte", default="2026-12-07",
                    help="Fecha de la descarga (día en curso). AAAA-MM-DD")
    ap.add_argument("--dat", default=os.path.join(CLIENTE_DIR, "insumos", "CMYD213160049_attlog.dat"))
    ap.add_argument("--xls", default=os.path.join(CLIENTE_DIR, "insumos", "1_report.xls"))
    ap.add_argument("--ref", default=os.path.join(CLIENTE_DIR, "insumos", "referencia_izumi",
                                                  "TAREO_2026.xlsx"))
    ap.add_argument("--salida-dir", default=os.path.join(CLIENTE_DIR, "entregables"))
    ap.add_argument("--control", default=os.path.join(CLIENTE_DIR, "insumos", "referencia_izumi",
                                                      "CONTROL_ASISTENCIA_2026.xlsx"),
                    help="Libro de RR. HH. (solo modo v2)")
    ap.add_argument("--modo", choices=("v1", "v2"), default="v2",
                    help="v1 = tareo original (biometrico + ficha); v2 = reglas del CONTROL_ASISTENCIA")
    args = ap.parse_args()
    global VERSION
    v2 = args.modo == "v2"
    VERSION = "kira-2.0" if v2 else "kira-1.0"
    TOT = TOTALES_V2 if v2 else TOTALES

    anio, mes = args.anio, args.mes
    corte = datetime.strptime(args.corte, "%Y-%m-%d").date()
    mes_txt = MESES[mes - 1]
    ndias = (date(anio + (mes == 12), mes % 12 + 1, 1) - timedelta(days=1)).day
    dias_mes = [date(anio, mes, i) for i in range(1, ndias + 1)]
    dias_periodo = [d for d in dias_mes if d <= corte]
    proceso = datetime.now()
    pref = f"{corte.isoformat()}_{CLIENTE}"
    ruta_tareo = os.path.join(args.salida_dir, f"{pref}_tareo-{mes_txt.lower()}-kira_{args.modo}.xlsx")
    ruta_jefes = os.path.join(args.salida_dir, f"{pref}_reporte-asistencia-jefes-kira_{args.modo}.xlsx")

    # ---- Insumos
    marcas, invalidas = leer_dat(args.dat)
    ctrl = leer_control(args.control) if v2 else None
    if v2:
        global DUPLICADO_SEG
        DUPLICADO_SEG = int(ctrl["general"].get("SEPARACION_MIN_MARCAS") or 2) * 60
    marcas = depurar_marcas(marcas)
    periodo_bio, maestro_bio, est_bio, exc_bio = leer_report_xls(args.xls)
    conf_ent, conf_sal = confirmar_horario(exc_bio)
    ficha, tot_izumi, base_izumi = leer_referencia_izumi(args.ref, mes_txt, anio, mes)

    # Personal: ficha de RR. HH. (orden de Izumi); nombres cortos del biométrico como respaldo
    personas = []
    if v2:
        personas = personas_v2(ctrl, anio, mes, ndias)
        for p in personas:
            p["nombre_bio"] = maestro_bio.get(p["id"], {}).get("nombre") if p["id"] else None
    for p in ([] if v2 else ficha):
        p = dict(p)
        p["nombre_bio"] = maestro_bio.get(p["id"], {}).get("nombre") if p["id"] else None
        p["horario_dict"] = parse_horario(p["horario"])
        personas.append(p)
    ids_ficha = {p["id"] for p in personas if p["id"]}
    ids_dat = {m["id"] for m in marcas}
    ids_bio = set(maestro_bio)

    marcas_validas = [m for m in marcas if m["descartada"] == "NO"
                      and m["ts"].year == anio and m["ts"].month == mes and m["ts"].date() <= corte]
    por_dia = defaultdict(list)
    for m in marcas_validas:
        por_dia[(m["id"], m["ts"].date())].append(m)

    # ---- Cálculo
    for p in personas:
        p["dias"] = []
        for d in dias_mes:
            turno = None
            if p["id"] in maestro_bio and d.day in maestro_bio[p["id"]]["turnos"]:
                turno = maestro_bio[p["id"]]["turnos"][d.day]
            if v2:
                p["dias"].append(calcular_dia_v2(p, d, por_dia.get((p["id"], d), []), corte, ctrl))
            else:
                p["dias"].append(calcular_dia(p, d, por_dia.get((p["id"], d), []), corte, turno))
        p["tot"] = totales_persona_v2(p["dias"]) if v2 else totales_persona(p["dias"])

    nombre_de = {p["id"]: p["nombre"] for p in personas if p["id"]}
    for m in marcas:
        m["nombre"] = nombre_de.get(m["id"]) or maestro_bio.get(m["id"], {}).get("nombre")

    # ---- Alertas
    alertas = []

    def alerta(fecha, tipo, p, detalle, que):
        alertas.append([fecha, tipo, p.get("id_periodo") if p else None, p["nombre"] if p else None,
                        p["id"] if p else None, detalle, que])

    for p in personas:
        for r in p["dias"]:
            d = r["fecha"]
            if d > corte:
                continue
            if r["codigo"] == "INC":
                alerta(d, "UNA SOLA MARCA", p, r["obs"][-1],
                       "Confirmar la hora real con el jefe y registrar la correccion.")
            if r["codigo"] == "FALTA":
                alerta(d, "FALTA", p, "Dia laborable sin ninguna marca.",
                       "Confirmar si fue falta, permiso, DM o vacaciones.")
            if r["n"] == 3:
                alerta(d, "3 MARCAS", p, "Marcas: " + ", ".join(
                    hhmm(m["ts"]) for m in por_dia[(p["id"], d)]) +
                    ". Se usan la primera y la ultima.",
                    "Si alguna falta o sobra, registra la correccion.")
            if r["codigo"] not in ("PEND",) and r["sal_ant"] >= 15:
                alerta(d, "SALIDA ANTICIPADA", p,
                       f"Salio {hhmm(r['salida'])}: {r['sal_ant']} min antes del horario.",
                       "Verificar permiso o autorizacion.")
            if r["exc_ref"] >= 5:
                alerta(d, "EXCESO DE REFRIGERIO", p,
                       f"Refrigerio de {r['ref_min']} min ({r['exc_ref']} min sobre "
                       f"{p.get('ref_max', REFRIGERIO_PERMITIDO_MIN)}).", "Revisar con el jefe.")
            if v2 and r["origen"] == "CORRECCION":
                alerta(d, "CORRECCION APLICADA", p, r["nota"][0],
                       "Informativo: la marca original del huellero se conserva en BASE_MARCACIONES.")
            if v2 and "Salida por defecto" in " ".join(r["obs"]):
                alerta(d, "SALIDA POR DEFECTO", p, f"Sin marca de salida: se asume {hhmm(r['salida'])} "
                       "(SIN_MARCA_SALIDA = SI en PERIODOS_LABORALES).",
                       "Informativo. Confirmar que la persona sigue autorizada a no marcar salida.")
            if d == corte and r["presente"]:
                alerta(d, "JORNADA EN CURSO", p, r["nota"][-1],
                       "Volver a procesar con la descarga posterior a la salida.")
        if v2:
            racha = mx = 0
            for r in p["dias"]:
                if r["codigo"] == "FALTA":
                    racha += 1
                    mx = max(mx, racha)
                elif r["codigo"] not in ("DSO", ""):
                    racha = 0
            lim = int(ctrl["general"].get("DIAS_ALERTA_SIN_MARCAS") or 6)
            if mx >= lim:
                alerta(None, "DIAS SEGUIDOS SIN MARCAS", p, f"{mx} dias laborables seguidos sin marcar.",
                       "Posible cese no registrado: confirmar y registrar FECHA_CESE.")
        if p["id"] is None:
            alerta(None, "SIN ID DE HUELLERO", p, "Figura en la ficha como NC (no marca).",
                   "Confirmar si esta exonerado del control de asistencia.")
        if p["id"] and not p["dni"]:
            alerta(None, "FICHA INCOMPLETA", p, "Sin DNI en la ficha de personal.",
                   "Completar el documento (obligatorio para T-Registro/PLAME si es planilla).")
        if p["condicion"] == "PLANILLA" and not p["empresa"]:
            alerta(None, "FICHA INCOMPLETA", p, "Trabajador en planilla sin empresa empleadora.",
                   "Indicar la empresa (RUC) que lo declara en T-Registro/PLAME.")
    pend = [p for p in personas if p["id"] and p["dias"][corte.day - 1]["codigo"] == "PEND"]
    alertas.append([corte, "DIA PENDIENTE", None, None, None,
                    f"{len(pend)} trabajadores aun sin marca el {corte:%d/%m} (descarga en curso): "
                    "PEND, no falta.", "Descargar el huellero despues de la salida y reprocesar."])
    for i in sorted(ids_bio - ids_ficha, key=int) if v2 else []:
        pers = [x for x in ctrl["periodos"] if x["id"] == i]
        ult = max(pers, key=lambda x: x["cese"] or date(9999, 1, 1)) if pers else None
        if ult and ult["cese"]:
            det = (f"Sigue registrado en el huellero, pero su ultimo periodo ({ult['id_periodo']}) "
                   f"ceso el {ult['cese']:%d/%m/%Y}. Sin marcas en el periodo.")
            que = "Dar de baja el ID en el huellero (y verificar la baja en T-Registro si era planilla)."
        else:
            det = "Existe en el biometrico, sin marcas y sin periodo en PERIODOS_LABORALES."
            que = "Confirmar si ceso o si debe darse de baja en el huellero."
        alertas.append([None, "ID SIN PERIODO VIGENTE", ult["id_periodo"] if ult else None,
                        None, i, det, que])
    if v2:
        ids_per = {x["id_periodo"] for x in ctrl["periodos"]}
        for hoja, lista in (("BASE_INCIDENCIAS", ctrl["incidencias"]), ("BASE_PERMISOS", ctrl["permisos"]),
                            ("BASE_JUSTIFICANTES", ctrl["justificantes"]),
                            ("BASE_CORRECCIONES", ctrl["correcciones"])):
            for x in lista:
                if x["id_periodo"] not in ids_per:
                    alertas.append([None, "ID_PERIODO NO EXISTE", x["id_periodo"], None, None,
                                    f"{hoja}: registro con un ID_PERIODO que no esta en PERIODOS_LABORALES.",
                                    "Corregir el ID_PERIODO en el libro CONTROL_ASISTENCIA."])
        tol_ind = sorted({x["fecha"] for x in ctrl["justificantes"]
                          if x["min"] and regla_tardanza(ctrl, x["fecha"])["tol"]
                          and date(anio, mes, 1) <= x["fecha"] <= corte})
        for f_ in tol_ind:
            n_ = sum(1 for x in ctrl["justificantes"] if x["fecha"] == f_ and x["min"])
            alertas.append([f_, "REGLA POR CONFIRMAR", None, None, None,
                            f"CONFIGURACION_TARDANZAS aplica {regla_tardanza(ctrl, f_)['tol']} min de "
                            f"tolerancia a todos, pero BASE_JUSTIFICANTES registra {n_} tolerancias "
                            "individuales del mismo dia 'solo para quienes la solicitaron'. Se aplico la "
                            "regla general (como el TAREO de Izumi).",
                            "Confirmar si la tolerancia es general o solo para quienes la pidieron."])
    for i in sorted(ids_bio - ids_ficha, key=int) if not v2 else []:
        alertas.append([None, "ID SIN FICHA", None, maestro_bio[i]["nombre"], i,
                        f"Existe en el biometrico, sin marcas en el periodo "
                        f"({est_bio.get(i, {}).get('falta_dias', '?')} faltas segun el equipo) "
                        "y no figura en la ficha de personal.",
                        "Confirmar si ceso o si debe darse de baja en el huellero."])
    for i in sorted(ids_dat - ids_ficha, key=int):
        alertas.append([None, "MARCA SIN FICHA", None, None, i,
                        "Tiene marcas pero no esta en la ficha.", "Identificar al trabajador."])
    alertas.append([None, "HORARIO > 48 H", None, None, None,
                    "El horario L-V 09:30-19:30 / sab 09:30-18:00 suma 58.5 h de permanencia "
                    "semanal (55.5 h descontando 30 min de refrigerio de L-S). La jornada maxima "
                    "es 48 h (Const. art. 25; D.S. 007-2002-TR, art. 1).",
                    "Validar jornada pactada; el exceso seria sobretiempo (D.S. 007-2002-TR, "
                    "art. 10: +25 % / +35 %)."])
    orden_tipo = {}
    alertas.sort(key=lambda a: (a[0] or date(1900, 1, 1), orden_tipo.setdefault(a[1], len(orden_tipo)),
                                int(a[4]) if a[4] and str(a[4]).isdigit() else 999))

    # ---- Cuadre contra el biométrico (Reporte Estadístico)
    cuadre_bio = []
    for i in sorted(ids_bio | ids_ficha, key=int):
        p = next((x for x in personas if x["id"] == i), None)
        b = est_bio.get(i)
        dias = [r for r in p["dias"] if r["fecha"] <= corte] if p else []
        k_tc = sum(1 for r in dias if r.get("tard_bruto", r["min_tard"]) > 0)
        k_tm = sum(r.get("tard_bruto", r["min_tard"]) for r in dias)
        k_sc = sum(1 for r in dias if r["sal_ant_bio"] > 0)
        k_sm = sum(r["sal_ant_bio"] for r in dias)
        k_sc2 = sum(1 for r in dias if r["sal_ant"] > 0)
        k_sm2 = sum(r["sal_ant"] for r in dias)
        k_da = sum(1 for r in dias if r["presente"])
        k_fa = sum(1 for r in dias if r["codigo"] == "FALTA")
        causas = []
        if b is None:
            causas.append("No figura en el biometrico")
            b = {}
        if p is None:
            causas.append("ID del biometrico sin ficha ni marcas: no entra al tareo")
        if p and b:
            if (k_tc, k_tm) != (b["tard_cant"], b["tard_min"]):
                corr_d = [r for r in dias if r.get("origen") == "CORRECCION"]
                causas.append("Tardanzas distintas: " + (
                    "entrada corregida por RR. HH. (BASE_CORRECCIONES); el equipo no tiene esa marca"
                    if corr_d else "revisar"))
            if (k_sc, k_sm) != (b["st_cant"], b["st_min"]):
                causas.append("Salidas tempranas distintas con horario 19:30: revisar")
            if k_da != b["dias_real"]:
                causas.append("Dias asistidos distintos: revisar")
            if k_fa != b["falta_dias"]:
                extra = []
                if any(r["codigo"] == "PEND" for r in dias):
                    extra.append(f"el equipo cuenta el {corte:%d/%m} como falta; Kira lo deja PEND")
                if any(r["codigo"] == "SING" for r in dias):
                    extra.append("dias SING (antes del ingreso) el equipo los cuenta como falta")
                if any(r["codigo"] == "INC" for r in dias):
                    extra.append("el equipo no cuenta como falta los dias con una sola marca")
                causas.append("Faltas: " + "; ".join(extra or ["revisar"]))
            if k_sm2 != k_sm:
                causas.append(f"Salida temprana con horario de ficha = {k_sc2} / {k_sm2} min "
                              "(el equipo exige 19:30 tambien el sabado"
                              + (" y a este trabajador" if p["horario_dict"].get(0) != HORARIO_BIOMETRICO else "")
                              + ")")
        cuadre_bio.append([i, k_tc, b.get("tard_cant"), k_tm, b.get("tard_min"),
                           k_sc, b.get("st_cant"), k_sm, b.get("st_min"),
                           k_da, b.get("dias_real"), k_fa, b.get("falta_dias"),
                           k_sc2, k_sm2, "; ".join(causas) or "OK"])

    # ---- Cuadre contra Izumi (día por día)
    dif_izumi = []
    cuadre_izumi = []
    if v2:
        dif_izumi, cuadre_izumi = cuadre_izumi_v2(personas, tot_izumi, base_izumi, corte)
    for p in ([] if v2 else personas):
        key = p["id"] or next(k for k in tot_izumi if k.startswith("NC:"))
        ti = tot_izumi.get(key, {})
        causas_p = set()
        if p["id"]:
            for r in p["dias"]:
                if r["fecha"] > corte:
                    continue
                bi = base_izumi.get((p["id"], r["fecha"]))
                if not bi:
                    continue
                cod_i = {"PEND": "PEND"}.get(bi["codigo"], bi["codigo"])
                cod_k = r["codigo"]
                d_h = round(r["netas"] - (bi["horas"] or 0), 2)
                d_t = r["min_tard"] - (bi["min_tard"] or 0)
                if cod_i == cod_k and abs(d_h) < 0.015 and d_t == 0:
                    continue
                txt = f"{bi['obs']} {bi['notas']}"
                if "PROVISIONAL" in txt or "en curso" in txt:
                    causa = ("Dia en curso: Izumi asume salida 19:30 y suma horas; Kira no "
                             "cuenta horas hasta el cierre")
                elif bi["origen"] == "CORRECCION":
                    causa = "Correccion manual de RR. HH. (marca olvidada); Kira solo ve el .dat"
                elif "por defecto" in txt:
                    causa = ("Salida por defecto configurada por RR. HH.; en el .dat solo hay "
                             "entrada: Kira marca INC")
                elif "tolerancia" in txt:
                    causa = ("Tolerancia especial registrada por RR. HH. (no figura en el .dat "
                             "ni en el report.xls)")
                elif bi["min_just"]:
                    causa = "Tardanza justificada por RR. HH."
                elif cod_i == cod_k and abs(d_h) < 0.015:
                    causa = "Diferencia de minutos: revisar"
                elif cod_i == cod_k:
                    causa = "Redondeo / calculo de horas: revisar"
                else:
                    causa = "Codigo distinto: revisar"
                causas_p.add(causa.split(":")[0].split(";")[0].split(" (")[0])
                dif_izumi.append([r["fecha"], p["id"], cod_i, cod_k, bi["min_tard"], r["min_tard"],
                                  bi["min_injust"], r["min_injust"], round(bi["horas"] or 0, 2),
                                  round(r["netas"], 2), d_h, causa])
        k = p["tot"]
        fila = [p["id"] or "-", p["condicion"]]
        for c in ("ASIST", "TARD.", "MIN TARD.", "MIN INJUST.", "FALTA", "INC", "SING",
                  "HORAS", "EXC. REF. (MIN)", "DIAS ASISTIDOS", "TOTAL DIAS"):
            vi, vk = ti.get(c) or 0, k[c]
            fila += [vi, vk, round(vk - vi, 2)]
        fila += [ti.get("HORAS") or 0, k["_BRUTAS"], round(k["_BRUTAS"] - (ti.get("HORAS") or 0), 2)]
        if k["HORAS"] != k["_BRUTAS"]:
            causas_p.add("HORAS de Izumi = horas brutas (no descuenta el refrigerio marcado); "
                         "Kira = horas netas")
        if p["id"] and abs(k["_BRUTAS"] - (ti.get("HORAS") or 0)) >= 0.005 and \
                abs(k["_BRUTAS"] - (ti.get("HORAS") or 0)) <= 0.03:
            causas_p.add("Redondeo de +/-0.01 h (Izumi redondea cada dia)")
        fila.append("; ".join(sorted(causas_p)) or "OK")
        cuadre_izumi.append(fila)

    # =======================================================================
    # Libro 1: tareo
    # =======================================================================
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "LEEME"
    n_cerrados = (corte - date(anio, mes, 1)).days
    leeme = [
        (f"TAREO {mes_txt} {anio} - elaborado por Kira (Sala Planillas y Nomina)", None),
        (None, None),
        ("Fecha de proceso", proceso.strftime("%d/%m/%Y %H:%M")),
        ("Script", f"clientes/{CLIENTE}/trabajo/kira_tareo_diciembre.py ({VERSION})"),
        ("Archivo .dat", f"{os.path.basename(args.dat)}: {len(marcas)} marcas, "
                         f"{len(invalidas)} lineas no reconocidas, "
                         f"{sum(1 for m in marcas if m['descartada'] == 'SI')} repetidas"),
        ("Reporte del biometrico", f"{os.path.basename(args.xls)} (periodo {periodo_bio})"),
        ("Ficha de personal", "Tomada de referencia_izumi/TAREO_2026.xlsx (condicion, empresa, DNI, "
                              "puesto, ingreso, horario): no existe en los insumos del biometrico"),
        ("Ultima marca del huellero", max(m["ts"] for m in marcas).strftime("%d/%m/%Y %H:%M")),
        ("Dias cerrados hasta", (corte - timedelta(days=1)).strftime("%d/%m/%Y")),
        ("Dia en curso", f"{corte:%d/%m/%Y}: quien ya registro marca aparece con su entrada y 'en curso' "
                         "(sin horas); quien aun no registra marca aparece PEND (no es falta)."),
        ("Horario usado", "Entrada 09:30 (confirmado en el biometrico: "
                          + ", ".join(f"{k} x{v}" for k, v in sorted(conf_ent.items())) +
                          "). Salida segun ficha: L-V 19:30 / sab 18:00 (una persona L-V 18:00 / "
                          "sab 13:00). El biometrico exige 19:30 todos los dias ("
                          + ", ".join(f"{k} x{v}" for k, v in sorted(conf_sal.items())) + ")."),
        ("Tolerancia", "Ninguna (igual que el biometrico). Tolerancias especiales: "
                       + (", ".join(f"{k:%d/%m} {v[0]} min" for k, v in TOLERANCIAS_ESPECIALES.items())
                          or "no cargadas (ver notas)")),
        ("Alertas", len(alertas)),
        (None, None),
        ("Importante", "Las faltas y tardanzas pueden cambiar si RR. HH. registra justificaciones, "
                       "correcciones o tolerancias. Verificar la vigencia de la normativa citada."),
        (None, None),
        ("Hojas", None),
        (None, f"{mes_txt}: tareo mensual (I = ingreso, S = salida, o codigo del dia)"),
        (None, "RESUMEN_JEFES: resumen por trabajador"),
        (None, "ALERTAS: lo que RR. HH. debe revisar"),
        (None, "BASE_DIARIA: un dia por fila (base de todo)"),
        (None, "BASE_MARCACIONES: todas las marcas del .dat, sin cambios"),
        (None, "CUADRE_BIOMETRICO: control contra el 'Reporte Estadistico' del equipo"),
        (None, "CUADRE_IZUMI: diferencias con TAREO_2026 (por persona y por dia)"),
        (None, "SUPUESTOS: reglas y supuestos [VALIDAR]"),
    ]
    if v2:
        regla_txt = "; ".join(
            f"desde {t['desde']:%d/%m/%Y}: {t['tol']} min {t['forma']} ({t['aplica']})"
            for t in ctrl["tardanzas"] if t["desde"] >= date(anio, mes, 1) - timedelta(days=31))
        leeme = [
            (f"TAREO {mes_txt} {anio} - elaborado por Kira (Sala Planillas y Nomina) - v2", None),
            (None, None),
            ("Fecha de proceso", proceso.strftime("%d/%m/%Y %H:%M")),
            ("Script", f"clientes/{CLIENTE}/trabajo/kira_tareo_diciembre.py ({VERSION}, --modo v2)"),
            ("Libro de RR. HH.", f"{os.path.basename(args.control)} (fuente de verdad, solo lectura)"),
            ("Archivo .dat", f"{os.path.basename(args.dat)}: {len(marcas)} marcas, "
                             f"{len(invalidas)} lineas no reconocidas, "
                             f"{sum(1 for m in marcas if m['descartada'] == 'SI')} repetidas "
                             f"(< {DUPLICADO_SEG // 60} min, SEPARACION_MIN_MARCAS)"),
            ("Reporte del biometrico", f"{os.path.basename(args.xls)} (periodo {periodo_bio}): solo para el cuadre"),
            ("Personal", f"{len(personas)} periodos de PERIODOS_LABORALES vigentes en el mes "
                         f"({sum(1 for p in personas if p['condicion'] == 'PLANILLA')} planilla / "
                         f"{sum(1 for p in personas if p['condicion'] == 'RXH')} RxH)"),
            ("Ultima marca del huellero", max(m["ts"] for m in marcas).strftime("%d/%m/%Y %H:%M")),
            ("Dias cerrados hasta", (corte - timedelta(days=1)).strftime("%d/%m/%Y")),
            ("Dia en curso", f"{corte:%d/%m/%Y}: quien marco entrada queda PROVISIONAL (salida asumida = fin "
                             "del horario, 'en curso' en la cuadricula, horas provisionales); quien aun no "
                             "marca queda PEND (celda vacia, no es falta)."),
            ("Horarios", "; ".join(f"{k}: {v['desc']} (descanso {v['descanso'].lower()}, refrigerio "
                                   f"{v['ref_max']} min)" for k, v in ctrl["horarios"].items())),
            ("Tolerancias", regla_txt),
            ("HORAS", "Horas brutas (ultima - primera marca), igual que la columna HORAS de Izumi. "
                      "HORAS NETAS (descuenta el refrigerio marcado) va en columna aparte."),
            ("Alertas", len(alertas)),
            (None, None),
            ("Importante", "Los cambios se registran en CONTROL_ASISTENCIA y se vuelve a procesar. "
                           "Verificar la vigencia de la normativa citada."),
            (None, None),
            ("Hojas", None),
            (None, f"{mes_txt}: tareo mensual (I = ingreso, S = salida, o codigo del dia)"),
            (None, "RESUMEN_JEFES: resumen por trabajador"),
            (None, "ALERTAS: lo que RR. HH. debe revisar"),
            (None, "BASE_DIARIA: un dia por fila (base de todo)"),
            (None, "BASE_MARCACIONES: todas las marcas del .dat, sin cambios"),
            (None, "CUADRE_BIOMETRICO: control contra el 'Reporte Estadistico' del equipo"),
            (None, "CUADRE_IZUMI: diferencias con TAREO_2026 (por persona y por dia)"),
            (None, "SUPUESTOS: reglas y supuestos [VALIDAR]"),
        ]
    for i, (a, b) in enumerate(leeme, 1):
        ws.cell(i, 1, a).font = Font(bold=True, size=10 if i > 1 else 12, color=AZUL if i == 1 else None)
        ws.cell(i, 2, b).alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 120

    # ---- Hoja del mes (formato TAREO_2026)
    ws = wb.create_sheet(mes_txt)
    estado = f"CARGA PARCIAL (hasta {corte:%d/%m}) - {corte:%d/%m} jornada en curso"
    titulo(ws, f"TAREO {mes_txt} {anio}", estado)
    fijas = ["N", "EMPRESA", "APELLIDOS Y NOMBRES", "ID", "DNI", "CONDICION", "PUESTO",
             "FECHA INGRESO", "FECHA CESE", "HORARIO"]
    for j, h in enumerate(fijas, 1):
        celda(ws, 4, j, h, "azul", font(True, "FFFFFF"))
        ws.merge_cells(start_row=4, start_column=j, end_row=6, end_column=j)
    for k, d in enumerate(dias_mes):
        c = 11 + 2 * k
        celda(ws, 4, c, DIAS_LARGO[d.weekday()], "azul", font(True, "FFFFFF"))
        celda(ws, 4, c + 1, None, "azul")
        ws.merge_cells(start_row=4, start_column=c, end_row=4, end_column=c + 1)
        celda(ws, 5, c, datetime(d.year, d.month, d.day), "azul", font(True, "FFFFFF"), fmt="dd/mm")
        celda(ws, 5, c + 1, None, "azul")
        ws.merge_cells(start_row=5, start_column=c, end_row=5, end_column=c + 1)
        celda(ws, 6, c, "I", "azul2", font(True, "FFFFFF"))
        celda(ws, 6, c + 1, "S", "azul2", font(True, "FFFFFF"))
    c0 = 11 + 2 * len(dias_mes)
    for j, h in enumerate(TOT):
        celda(ws, 4, c0 + j, h, "verde", font(True, "FFFFFF"))
        ws.merge_cells(start_row=4, start_column=c0 + j, end_row=6, end_column=c0 + j)
    fila = 7
    for n, p in enumerate(personas, 1):
        vals = [n, p["empresa"], p["nombre"], int(p["id"]) if p["id"] else None, p["dni"],
                p["condicion"], p["puesto"],
                datetime.combine(p["ingreso"], time()) if p["ingreso"] else None,
                datetime.combine(p["cese"], time()) if p["cese"] else None, p["horario"]]
        for j, v in enumerate(vals, 1):
            celda(ws, fila, j, v, fnt=font(j == 3), align=CENTRO if j != 3 else Alignment(vertical="center"),
                  fmt="dd/mm/yy" if j in (8, 9) else None)
        for k, r in enumerate(p["dias"]):
            c = 11 + 2 * k
            vi, vs = r["celda_i"] or None, r["celda_s"] or None
            if vi and r["nota"] and vi not in CODIGO_FILL:
                vi = vi + "*"
            ci = celda(ws, fila, c, vi)
            cs = celda(ws, fila, c + 1, vs)
            cod = r["codigo"]
            if cod in CODIGO_FILL and r["celda_i"] == cod:
                ci.fill = cs.fill = F[CODIGO_FILL[cod]]
                if cod == "PEND":
                    ci.font = cs.font = font(color="A6A6A6")
            elif cod == "INC":
                (cs if r["celda_s"] == "INC" else ci).fill = F["inc"]
            if r["min_injust"]:
                ci.fill = F["tard"]
                ci.font = font(True, "C00000")
            elif r["min_just"]:
                ci.font = font(True, AZUL2)
            if r["nota"] and vi and vi.endswith("*"):
                ci.comment = Comment(" | ".join(r["nota"]), "Kira")
        for j, h in enumerate(TOT):
            celda(ws, fila, c0 + j, p["tot"][h])
        fila += 1
    # Leyenda
    fila += 2
    ws.cell(fila, 3, "LEYENDA").font = font(True)
    for fila_ley in LEYENDA:
        fila += 1
        for (cod, desc), col in zip(fila_ley, (3, 11, 19)):
            c = ws.cell(fila, col, cod)
            c.font = font(True)
            if cod in CODIGO_FILL:
                c.fill = F[CODIGO_FILL[cod]]
            elif cod == "TARD.":
                c.fill = F["tard"]
            ws.cell(fila, col + 1, desc).font = font()
    fila += 2
    ws.cell(fila, 3, "Hora en rojo con fondo amarillo = tardanza (sin justificar). '*' = tiene nota "
                     "(pasa el mouse por la celda). 'en curso' = la jornada de hoy aun no termina: no "
                     "se calculan horas ni salida. INC = una sola marca (falta entrada o salida).").font = font()
    # Anchos como Izumi
    for col, w in zip("ABCDEFGHIJ", (4.5, 13, 39, 5, 10, 11, 29, 10, 10, 31)):
        ws.column_dimensions[col].width = w
    for j in range(11, c0):
        ws.column_dimensions[L(j)].width = 5.6
    for j in range(c0, c0 + len(TOT)):
        ws.column_dimensions[L(j)].width = 6.5
    ws.row_dimensions[4].height = 18
    ws.freeze_panes = "D7"

    # ---- RESUMEN_JEFES
    ws = wb.create_sheet("RESUMEN_JEFES")
    titulo(ws, f"RESUMEN DEL TAREO - {mes_txt} {anio}",
           f"Estado: CARGA PARCIAL (hasta {corte:%d/%m})   |   Procesado: "
           f"{proceso:%d/%m/%Y %H:%M}   |   Dias cerrados hasta: {corte - timedelta(days=1):%d/%m/%Y}"
           f"   |   {corte:%d/%m}: jornada en curso")
    n_pl = sum(1 for p in personas if p["condicion"] == "PLANILLA")
    n_rx = sum(1 for p in personas if p["condicion"] == "RXH")
    T = lambda k, cond=None: sum(p["tot"][k] for p in personas if cond in (None, p["condicion"]))
    cab = ["Personal del mes", "Dias asistidos", "Faltas", "Tardanzas", "Horas totales",
           "Minutos de retardo"]
    for j, h in enumerate(cab, 2):
        celda(ws, 4, j, h, "azul", font(True, "FFFFFF"))
    vals = [f"{len(personas)}  ({n_pl} planilla / {n_rx} RxH)", T("DIAS ASISTIDOS"), T("FALTA"),
            T("TARD."), round(T("HORAS"), 1), T("MIN TARD.")]
    for j, v in enumerate(vals, 2):
        celda(ws, 5, j, v, "tot", font(True))
    cab = ["N", "APELLIDOS Y NOMBRES", "CONDICION", "DIAS ASISTIDOS", "FALTAS", "TARDANZAS",
           "HORAS TOTALES", "MINUTOS DE RETARDO", "OTRAS AUSENCIAS", "OBSERVACIONES"]
    if v2:
        cab.append("HORAS NETAS")   # HORAS TOTALES = brutas (criterio de Izumi)
    for j, h in enumerate(cab, 1):
        celda(ws, 7, j, h, "azul", font(True, "FFFFFF"))
    fila = 8
    for n, p in enumerate(personas, 1):
        t = p["tot"]
        otras = ", ".join(f"{k}: {t[k]}" for k in ("INC", "SING", "FJ", "DM", "VAC", "LCG", "LSG")
                          if t[k]) or None
        obs = []
        if p["id"] is None:
            obs.append("No marca asistencia")
        if p["ingreso"] and p["ingreso"].year == anio and p["ingreso"].month == mes:
            obs.append(f"Ingreso {p['ingreso']:%d/%m}")
        r_hoy = p["dias"][corte.day - 1]
        if r_hoy["presente"]:
            obs.append(f"{corte:%d/%m} en curso")
        if t["INC"]:
            obs.append("Dias con una sola marca: sin horas")
        vals = [n, p["nombre"], p["condicion"], t["DIAS ASISTIDOS"], t["FALTA"], t["TARD."],
                round(t["HORAS"], 1), t["MIN TARD."], otras, "; ".join(obs) or None]
        if v2:
            vals.append(round(t["HORAS NETAS"], 1))
        for j, v in enumerate(vals, 1):
            celda(ws, fila, j, v, align=Alignment(vertical="center", horizontal="left" if j in (2, 9, 10) else "center"))
        fila += 1
    for etiqueta, cond in (("SUBTOTAL PLANILLA", "PLANILLA"), ("SUBTOTAL RXH", "RXH"), ("TOTAL", None)):
        vals = [None, etiqueta, None, T("DIAS ASISTIDOS", cond), T("FALTA", cond), T("TARD.", cond),
                round(T("HORAS", cond), 1), T("MIN TARD.", cond), None, None]
        if v2:
            vals.append(round(T("HORAS NETAS", cond), 1))
        for j, v in enumerate(vals, 1):
            celda(ws, fila, j, v, "tot", font(True))
        fila += 1
    fila += 1
    ws.cell(fila, 1, "PARA ATENCION").font = font(True, sz=10)
    top = max(personas, key=lambda x: x["tot"]["MIN TARD."])
    faltas = [p for p in personas if p["tot"]["FALTA"]]
    incs = [p for p in personas if p["tot"]["INC"]]
    lineas = [f"Mas minutos de retardo: {top['nombre']} ({top['tot']['MIN TARD.']} min)",
              "Con faltas injustificadas: " + (", ".join(f"{p['nombre']} ({p['tot']['FALTA']})"
                                                         for p in faltas) or "ninguno"),
              "Con marcas incompletas (sin horas): " + (", ".join(
                  f"{p['nombre']} ({p['tot']['INC']} dias)" for p in incs) or "ninguno"),
              f"El {corte:%d/%m} esta en curso: no se marca falta a quien aun no marca (PEND).",
              "Las faltas y tardanzas pueden cambiar si RR. HH. registra justificaciones o tolerancias."]
    for t_ in lineas:
        fila += 1
        ws.cell(fila, 2, t_).font = font(sz=10)
    for col, w in zip("ABCDEFGHIJ", (5, 40, 11, 10, 8, 10, 10, 12, 18, 40)):
        ws.column_dimensions[col].width = w

    # ---- ALERTAS
    ws = wb.create_sheet("ALERTAS")
    titulo(ws, f"Alertas ({len(alertas)})", "Corrige en el libro CONTROL_ASISTENCIA y vuelve a procesar.")
    tabla(ws, 4, ["FECHA", "TIPO", "ID_PERIODO", "APELLIDOS_Y_NOMBRES", "ID_HUELLERO", "DETALLE",
                  "QUE_HACER"], alertas, [11, 22, 11, 36, 12, 90, 60])

    # ---- BASE_DIARIA (periodo 01..corte)
    ws = wb.create_sheet("BASE_DIARIA")
    titulo(ws, f"Base diaria {mes_txt.lower()} {anio} (01-{corte:%d/%m})",
           "Un dia por trabajador. Es la base de todas las hojas.")
    cab = ["FECHA", "MES", "QUINCENA", "DIA", "ID_HUELLERO", "DNI", "APELLIDOS_Y_NOMBRES",
           "CONDICION", "EMPRESA", "CODIGO", "ENTRADA", "SALIDA_REFRIGERIO", "RETORNO_REFRIGERIO",
           "SALIDA", "N_MARCAS", "HORAS_BRUTAS", "REFRIGERIO_MIN", "EXCESO_REFRIGERIO_MIN",
           "HORAS_NETAS", "MIN_TARDANZA_REAL", "MIN_JUSTIFICADOS", "MIN_INJUSTIFICADOS",
           "SALIDA_ANTICIPADA_MIN", "SALIDA_ANTIC_MIN_HORARIO_BIOMETRICO", "ORIGEN", "OBSERVACION",
           "NOTAS"]
    if v2:
        cab += ["ID_PERIODO", "PERMISO_MIN_CON_GOCE", "PERMISO_MIN_SIN_GOCE", "IMPORTE_REFERENCIAL"]
    filas = []
    for d in dias_periodo:
        for p in personas:
            r = p["dias"][d.day - 1]
            filas.append([datetime(d.year, d.month, d.day), f"{anio}-{mes:02d}",
                          "Q1" if d.day <= 15 else "Q2", DIAS_LARGO[d.weekday()][:3], p["id"],
                          p["dni"], p["nombre"], p["condicion"], p["empresa"], r["codigo"],
                          r["entrada"].time() if r["entrada"] else None,
                          r["sal_ref"].time() if r["sal_ref"] else None,
                          r["ret_ref"].time() if r["ret_ref"] else None,
                          r["salida"].time() if r["salida"] else None, r["n"],
                          round(r["brutas"], 2), r["ref_min"], r["exc_ref"], round(r["netas"], 2),
                          r["min_tard"], r["min_just"], r["min_injust"], r["sal_ant"],
                          r["sal_ant_bio"], r["origen"], "; ".join(r["obs"]) or None,
                          " | ".join(r["nota"]) or None])
            if v2:
                filas[-1] += [p["id_periodo"], r["perm_cg"], r["perm_sg"], round(r["importe"], 2)]
    tabla(ws, 4, cab, filas, [11, 8, 8, 5, 9, 10, 36, 10, 16, 8, 9, 9, 9, 9, 7, 8, 8, 8, 8, 8, 8, 8,
                              8, 10, 18, 60, 60, 10, 9, 9, 10], {1: "dd/mm/yyyy"})

    # ---- BASE_MARCACIONES
    ws = wb.create_sheet("BASE_MARCACIONES")
    titulo(ws, f"Marcaciones del huellero ({os.path.basename(args.dat)}, sin cambios)",
           f"DESCARTADA = SI cuando es una marca repetida (< {DUPLICADO_SEG // 60} min). " +
           ("ID_PERIODO = periodo de PERIODOS_LABORALES vigente en la fecha de la marca." if v2 else
            "ID_PERIODO lo asigna el libro de RR. HH. de Izumi (no disponible)."))

    def periodo_de(m):
        if not v2:
            return None, m["nombre"]
        d = m["ts"].date()
        for x in ctrl["periodos"]:
            if x["id"] == m["id"] and (not x["ingreso"] or x["ingreso"] <= d) and \
                    (not x["cese"] or d <= x["cese"]):
                return x["id_periodo"], x["nombre"]
        return None, None
    filas = [[int(m["id"]), datetime.combine(m["ts"].date(), time()), m["ts"].time(), *periodo_de(m),
              os.path.basename(args.dat), m["descartada"], m["motivo"], m["verif"],
              m["estado"], m["codigo"], m["otro"], m["linea"]]
             for m in sorted(marcas, key=lambda m: (m["ts"], int(m["id"])))]
    tabla(ws, 4, ["ID_HUELLERO", "FECHA", "HORA", "ID_PERIODO", "APELLIDOS_Y_NOMBRES", "ARCHIVO",
                  "DESCARTADA", "MOTIVO", "VERIFICACION", "ESTADO", "CODIGO", "OTRO", "LINEA_DAT"],
          filas, [11, 11, 10, 11, 36, 28, 11, 30, 12, 8, 8, 6, 10], {2: "dd/mm/yyyy"})

    # ---- CUADRE_BIOMETRICO
    ws = wb.create_sheet("CUADRE_BIOMETRICO")
    titulo(ws, "Cuadre contra el 'Reporte Estadistico' del biometrico (01-07/12)",
           "Tardanzas y salidas tempranas comparables con el horario del equipo (09:30-19:30, L-S). "
           "Ultimas columnas: salida temprana con el horario de la ficha (lo que usa el tareo).")
    cab = ["ID", "TARD CANT KIRA", "TARD CANT BIO", "TARD MIN KIRA", "TARD MIN BIO",
           "SAL TEMP CANT KIRA (19:30)", "SAL TEMP CANT BIO", "SAL TEMP MIN KIRA (19:30)",
           "SAL TEMP MIN BIO", "DIAS ASIST KIRA", "DIAS ASIST BIO (REAL)", "FALTAS KIRA",
           "FALTAS BIO", "SAL TEMP CANT (HORARIO FICHA)", "SAL TEMP MIN (HORARIO FICHA)",
           "RESULTADO / CAUSA DE LA DIFERENCIA"]
    tot = ["TOTAL"] + [sum((f[j] or 0) for f in cuadre_bio) for j in range(1, 15)] + [None]
    tabla(ws, 4, cab, cuadre_bio + [tot], [6] + [10] * 14 + [110])
    for i, f in enumerate(cuadre_bio, 5):
        for a, b in ((2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13)):
            ok = f[a - 1] == f[b - 1]
            for col in (a, b):
                ws.cell(i, col).fill = F["ok"] if ok else F["dif"]
    for j in range(1, 17):
        ws.cell(5 + len(cuadre_bio), j).font = font(True)
    ws.row_dimensions[4].height = 45

    # ---- CUADRE_IZUMI
    ws = wb.create_sheet("CUADRE_IZUMI")
    titulo(ws, "Cuadre contra TAREO_2026 de Izumi (hoja del mes y BASE_DIARIA)",
           ("IZ = Izumi, K = Kira, DIF = Kira - Izumi. HORAS = horas brutas en ambos (criterio de Izumi); "
            "HORAS NETAS IZ = suma de HORAS_NETAS de su BASE_DIARIA. Abajo, el detalle por dia (solo si hay "
            "diferencia) y su causa." if v2 else
            "IZ = Izumi, K = Kira, DIF = Kira - Izumi. HORAS BRUTAS IZ = columna HORAS de Izumi. Abajo, el detalle por dia y su causa."))
    cab = ["ID", "CONDICION"]
    for c in ("ASIST", "TARD", "MIN TARD", "MIN INJUST", "FALTA", "INC", "SING", "HORAS",
              "EXC REF", "DIAS ASIST", "TOTAL DIAS", "HORAS NETAS" if v2 else "HORAS BRUTAS"):
        cab += [f"{c} IZ", f"{c} K", f"{c} DIF"]
    cab.append("CAUSAS")
    totf = ["TOTAL", None] + [round(sum(f[j] or 0 for f in cuadre_izumi), 2)
                              for j in range(2, len(cab) - 1)] + [None]
    tabla(ws, 4, cab, cuadre_izumi + [totf], [6, 10] + [6.5] * 36 + [90])
    for i, f in enumerate(cuadre_izumi + [totf], 5):
        for j in range(4, 3 + 36, 3):
            ws.cell(i, j + 1).fill = F["ok"] if not f[j] else F["dif"]
    ws.row_dimensions[4].height = 30
    fila = 7 + len(cuadre_izumi)
    ws.cell(fila, 1, "DETALLE POR DIA (solo dias con diferencia)").font = font(True, sz=10)
    cabd = ["FECHA", "ID", "COD IZ", "COD K", "MIN TARD IZ", "MIN TARD K", "MIN INJ IZ",
            "MIN INJ K", "HORAS IZ", "HORAS K", "DIF HORAS", "CAUSA"]
    for j, h in enumerate(cabd, 1):
        celda(ws, fila + 1, j, h, "azul", font(True, "FFFFFF"))
    for i, f in enumerate(dif_izumi, fila + 2):
        for j, v in enumerate(f, 1):
            celda(ws, i, j, datetime.combine(v, time()) if isinstance(v, date) else v,
                  align=Alignment(vertical="center"), fmt="dd/mm/yyyy" if j == 1 else None)
    ws.freeze_panes = "C5"

    # ---- SUPUESTOS
    ws = wb.create_sheet("SUPUESTOS")
    sup = [
        "1. Periodo: 01/12 al 07/12/2026. Dias cerrados: 01-06/12. 07/12 en curso (descarga de la manana).",
        "2. Entrada 09:30 confirmada en 'Reporte de Excepciones' (hora - retardo = 09:30 en todos los casos). "
        "El equipo usa salida 19:30 todos los dias y jornada 60:00 h / 6 dias (10 h por dia).",
        "3. Salida contractual tomada de la ficha de Izumi (L-V 19:30, sab 18:00; un trabajador L-V 18:00, "
        "sab 13:00). [VALIDAR] el horario del sabado con el contrato.",
        "4. Sin tolerancia: tardanza si el minuto de entrada es posterior a 09:30 (09:30:59 no es tardanza). "
        "Minutos sin segundos, igual que el biometrico.",
        "5. Tolerancias especiales (huelga/manifestacion 01-04/12) NO aplicadas: no figuran en los insumos "
        "del biometrico. Se pueden cargar en TOLERANCIAS_ESPECIALES del script. [VALIDAR]",
        "6. Domingo 06/12 = DSO (sin turno en 'Reporte de Turnos'). No hay feriados en 01-07/12; 08/12 y "
        "25/12 son feriados (D. Leg. 713) [verificar calendario oficial].",
        "7. 07/12: con marca = entrada + 'en curso', cuenta como dia asistido, horas 0 hasta el cierre; "
        "sin marca = PEND (no falta).",
        "8. Una sola marca en dia cerrado = INC, cuenta como dia asistido (hay prueba de presencia), horas 0. "
        "Antes del punto medio del horario se toma como entrada; despues, como salida.",
        "9. Horas = ultima - primera marca; con 4 marcas se descuenta el refrigerio marcado. Con 2 o 3 marcas "
        "no se descuenta refrigerio (mismo criterio que Izumi) [VALIDAR].",
        f"10. Refrigerio permitido {REFRIGERIO_PERMITIDO_MIN} min; el exceso se informa en EXC. REF. (MIN). [VALIDAR]",
        "11. Condicion (PLANILLA/RXH), empresa, DNI, puesto, fechas de ingreso/cese y horario: tomados de "
        "TAREO_2026 de Izumi porque el biometrico solo trae nombre corto y departamento 'Empresa'.",
        "12. IDs del biometrico sin ficha y sin marcas (3) no entran al tareo: se listan en ALERTAS.",
        "13. Normativa: jornada maxima 8 h diarias / 48 h semanales (Const. art. 25; D.S. 007-2002-TR); "
        "sobretiempo +25 % / +35 % (D.S. 007-2002-TR, art. 10). Verificar vigencia.",
        "14. Redondeo a 2 decimales solo en totales (Izumi redondea cada dia: puede haber +/-0.01 h).",
    ]
    if v2:
        sup = [
            "1. Periodo: 01/12 al 07/12/2026. Dias cerrados: 01-06/12. 07/12 en curso (descarga de la manana).",
            "2. Fuente de verdad: CONTROL_ASISTENCIA_2026.xlsx (libro de RR. HH.). El .dat aporta las marcas; "
            "el report.xls solo se usa para el cuadre.",
            "3. Personal = PERIODOS_LABORALES que se cruzan con el mes (un periodo = una fila, orden alfabetico). "
            "Antes del ingreso = SING; despues del cese = CESADO (nunca FALTA). CONTROLA_ASISTENCIA = NO -> NC.",
            "4. Horario por COD_HORARIO (CONFIGURACION_HORARIOS): entrada/salida L-V y sabado; DIA_DESCANSO = DSO. "
            "[VALIDAR] el sabado con el contrato (el biometrico exige 19:30).",
            "5. Tardanza = minuto de entrada - entrada del horario (sin segundos). Regla del dia = fila de "
            "CONFIGURACION_TARDANZAS con la VIGENTE_DESDE mas reciente. DESDE_ENTRADA: dentro de la tolerancia "
            "no hay tardanza; si se pasa, cuentan todos los minutos. SOLO_EXCESO: cuentan los minutos sobre la "
            "tolerancia. APLICA_A define si alcanza a RxH.",
            "6. Codigo TARD. = hubo minutos de tardanza (aunque esten justificados), igual que Izumi. "
            "BASE_JUSTIFICANTES: MINUTOS_JUSTIFICADOS vacio = todos; MIN INJUST. = tardanza - justificados.",
            "7. 02-04/12: se aplico la tolerancia general de 15 min (CONFIGURACION_TARDANZAS), aunque "
            "BASE_JUSTIFICANTES dice 'solo para quienes la solicitaron'. [VALIDAR]",
            "8. BASE_CORRECCIONES reemplaza solo la marca corregida (ORIGEN = CORRECCION); la marca original "
            "queda en BASE_MARCACIONES.",
            "9. SIN_MARCA_SALIDA = SI: con una sola marca, la salida es el fin del horario del dia "
            "(salida por defecto). Sin ese indicador, una sola marca = INC (0 h).",
            "10. Dia de corte: entrada + salida asumida al fin del horario (PROVISIONAL), igual que Izumi.",
            "11. HORAS = brutas (salida - entrada), criterio de la columna HORAS de Izumi; HORAS NETAS descuenta "
            "el refrigerio marcado (4 marcas). El refrigerio no forma parte de la jornada salvo pacto "
            "(D.S. 007-2002-TR, art. 7) [VALIDAR cual se usa para pagos].",
            "12. Redondeo: horas del dia a 2 decimales y total = suma de los dias (igual que Izumi, para que el "
            "total cuadre con BASE_DIARIA).",
            "13. Feriados (CALENDARIO_FERIADOS): NO SE LABORA = FER (con marcas = FERL); SE CANJEA = dia normal "
            "(sin marcas = REV) y FECHA_DESCANSO_CANJE = DSC; SE ACOGE = DNL. 08/12 y 09/12 se canjean por 24/12 y "
            "26/12; 25/12 FER (D. Leg. 713; verificar calendario oficial).",
            "14. BASE_INCIDENCIAS (ESTADO distinto de ANULADO) pone el codigo de dia completo. BASE_PERMISOS se "
            "informa en minutos con/sin goce y no anula la tardanza (asi esta en las notas de RR. HH.). [VALIDAR]",
            "15. IMPORTE_REFERENCIAL = minutos injustificados x IMPORTE_POR_MINUTO (S/ referencial; lo valida "
            "el contador).",
            "16. Normativa: jornada maxima 8 h diarias / 48 h semanales (Const. art. 25; D.S. 007-2002-TR); "
            "sobretiempo +25 % / +35 % (D.S. 007-2002-TR, art. 10). Verificar vigencia.",
        ]
    ws["A1"] = "SUPUESTOS Y CRITERIOS"
    ws["A1"].font = Font(bold=True, color=AZUL, size=12)
    for i, s in enumerate(sup, 3):
        ws.cell(i, 1, s).alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 150

    os.makedirs(args.salida_dir, exist_ok=True)
    wb.save(ruta_tareo)

    # =======================================================================
    # Libro 2: reporte para jefes
    # =======================================================================
    wbj = openpyxl.Workbook()
    wbj.remove(wbj.active)
    leyenda_j = ("Amarillo = tardanza, rojo = falta, naranja = marca incompleta (INC), gris = sin ingreso / "
                 "no controla / descanso, 'curso' = jornada de hoy en curso, en blanco = dias que aun no "
                 "ocurren o PEND (sin marca todavia hoy), * = tiene nota (ver abajo)")
    for hoja, cond in (("PLANILLA", "PLANILLA"), ("RXH", "RXH"), ("PERSONAL", None)):
        ws = wbj.create_sheet(hoja)
        sub = {"PLANILLA": "PERSONAL EN PLANILLA", "RXH": "PERSONAL POR RECIBO POR HONORARIOS",
               "PERSONAL": "TODO EL PERSONAL"}[hoja]
        ncol = 2 + len(dias_mes) + 9
        ws.cell(1, 1, f"REPORTE DE ASISTENCIA - {mes_txt} {anio} - {sub}").font = Font(bold=True, color=AZUL, size=12)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncol)
        ws.cell(2, 1, f"Datos hasta: {corte:%d/%m/%Y}   |   CARGA PARCIAL (hasta {corte:%d/%m}) (PRELIMINAR)"
                      f"   |   Generado: {proceso:%d/%m/%Y %H:%M} (Kira)   |   {leyenda_j}").font = font(sz=8)
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncol)
        cab = ["ID", "APELLIDOS Y NOMBRES"] + [f"{d.day}\n{DIAS_CORTO[d.weekday()]}" for d in dias_mes] + \
              ["Asist.", "Faltas\n1-15", "Faltas\n16-fin", "Faltas\nMES", "Tard.", "Min. tard.\n1-15",
               "Min. tard.\n16-fin", "Min. tard.\nMES", "Just."]
        for j, h in enumerate(cab, 1):
            celda(ws, 4, j, h, "azul", font(True, "FFFFFF", 7))
        notas = []
        fila = 5
        for p in personas:
            if cond and p["condicion"] != cond:
                continue
            celda(ws, fila, 1, p["id"] or "-", fnt=font(sz=7))
            celda(ws, fila, 2, p["nombre"], fnt=font(True, sz=7), align=Alignment(vertical="center", wrap_text=True))
            for k, r in enumerate(p["dias"]):
                cod = r["codigo"]
                fill, fnt_ = None, font(sz=7)
                if not cod or cod == "PEND":
                    v, fill, fnt_ = None, "pend", font(color="A6A6A6", sz=7)
                elif cod in ("FALTA",):
                    v, fill, fnt_ = "F", "jf_falta", font(True, "9C0006", 7)
                elif cod in ("DSO", "NC", "SING", "CESADO"):
                    v = r["celda_i"]
                    fill = "dso" if cod == "DSO" else "nc"
                    fnt_ = font(color="595959" if cod == "DSO" else "7F7F7F", sz=7)
                else:
                    ent = r["celda_i"] + ("*" if r["nota"] and r["celda_i"] != "INC" else "")
                    sal = "curso" if r["celda_s"] == "en curso" else r["celda_s"]
                    v = f"{ent}\n{sal}"
                    if cod == "INC":
                        fill = "inc"
                    if r["min_injust"]:
                        fill, fnt_ = "tard", font(True, "7F6000", 7)
                celda(ws, fila, 3 + k, v, fill, fnt_)
                if r["nota"] and cod not in ("PEND", ""):
                    notas.append(f"  {p['nombre']}: {r['fecha']:%d/%m} - {'; '.join(r['nota'])}")
            q1 = [r for r in p["dias"] if r["fecha"].day <= 15]
            q2 = [r for r in p["dias"] if r["fecha"].day > 15]
            f1 = sum(r["codigo"] == "FALTA" for r in q1)
            f2 = sum(r["codigo"] == "FALTA" for r in q2)
            m1 = sum(r["min_injust"] for r in q1)
            m2 = sum(r["min_injust"] for r in q2)
            res = [p["tot"]["DIAS ASISTIDOS"], f1, f2, f1 + f2,
                   sum(1 for r in p["dias"] if r["min_injust"]), m1, m2, m1 + m2,
                   sum(1 for r in p["dias"] if r["min_just"])]
            for j, v in enumerate(res):
                celda(ws, fila, 3 + len(dias_mes) + j, v, "tot", font(True, "000000", 8))
            ws.row_dimensions[fila].height = 21
            fila += 1
        fila += 1
        ws.cell(fila, 1, "NOTAS DEL MES").font = font(True, sz=9)
        for t_ in notas:
            fila += 1
            ws.cell(fila, 1, t_).font = font(sz=8)
            ws.merge_cells(start_row=fila, start_column=1, end_row=fila, end_column=ncol)
        ws.column_dimensions["A"].width = 4
        ws.column_dimensions["B"].width = 26
        for j in range(3, ncol + 1):
            ws.column_dimensions[L(j)].width = 5.3
        ws.row_dimensions[4].height = 22
        ws.freeze_panes = "C5"
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.print_options.horizontalCentered = True
    wbj.save(ruta_jefes)

    # ---- Control de calidad en consola (sin nombres)
    print(f"Marcas leidas: {len(marcas)} | invalidas: {len(invalidas)} | repetidas: "
          f"{sum(1 for m in marcas if m['descartada'] == 'SI')}")
    print(f"IDs .dat: {len(ids_dat)} | IDs ficha: {len(ids_ficha)} (+{sum(1 for p in personas if not p['id'])} NC)"
          f" | IDs biometrico: {len(ids_bio)} | .dat sin ficha: {sorted(ids_dat - ids_ficha)}"
          f" | biometrico sin ficha: {sorted(ids_bio - ids_ficha, key=int)}")
    print(f"Horario confirmado: entradas {conf_ent} | salidas {conf_sal}")
    print("Totales:", {k: (round(T(k), 2) if k == 'HORAS' else T(k)) for k in
                       ("ASIST", "TARD.", "MIN TARD.", "FALTA", "INC", "SING", "HORAS",
                        "EXC. REF. (MIN)", "DIAS ASISTIDOS", "TOTAL DIAS")})
    print("Codigo hoy:", {c: sum(1 for p in personas if p["dias"][corte.day - 1]["codigo"] == c)
                          for c in ("ASIST", "TARD.", "PEND", "NC")})
    print("Cuadre biometrico (ID: causa):")
    for f in cuadre_bio:
        print("  ", f[0], "->", f[-1])
    print("Cuadre Izumi (ID: causa):")
    for f in cuadre_izumi:
        if f[-1] != "OK":
            print("  ", f[0], "->", f[-1])
    print(f"Alertas: {len(alertas)}")
    print("Salidas:", ruta_tareo, ruta_jefes, sep="\n  ")


if __name__ == "__main__":
    main()
