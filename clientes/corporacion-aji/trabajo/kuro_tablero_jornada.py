#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kuro_tablero_jornada.py - Tablero de jornada semanal por ID vs. 48 h (corporacion-aji)
=====================================================================================
Prototipo de Kuro (Sala Analitica y BI) para apoyar a Legal (Hisaki) y a Planillas (Kira).

Lee la hoja BASE_DIARIA del tareo de Kira (solo lectura) y escribe un Excel con:
  PARAMETROS     supuestos editables (jornada, refrigerio supuesto, sobretasas, umbrales)
  DIARIO         un dia por ID con horas de jornada y exceso diario (FORMULAS de Excel)
  SEMANAL        horas por ID y semana ISO vs. 48 h, proyeccion a 6 dias y semaforo
  CONTINGENCIA   sobretiempo valorizado: Kira escribe el sueldo real y Excel calcula
  ALERTAS_RXH    personas RXH con horario y control de asistencia (indicio para Legal)
  CUADRE         controles antes/despues (filas, horas brutas, horas netas)
  NOTAS          ficha de KPI, supuestos [VALIDAR] y normativa

Privacidad (Ley 29733): NO copia nombres ni DNI; solo ID del huellero, ID de periodo y
condicion. Aun asi el Excel tiene datos de asistencia: el nombre lleva "asistencia"
para que .gitignore lo excluya. No publicar ni subir a docs/.

Uso (desde la raiz del repositorio):
  python3 clientes/corporacion-aji/trabajo/kuro_tablero_jornada.py \
      --tareo clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v2.xlsx
Si la salida ya existe se crea la siguiente version (_v2, _v3...).
Codigos de salida: 0 OK, 2 falta el archivo, 3 estructura no reconocida.
"""
import argparse
import datetime as dt
import os
import re
import sys
import unicodedata

import openpyxl
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

CLIENTE = "corporacion-aji"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAREO_DEF = os.path.join(BASE, "entregables", "2026-12-07_corporacion-aji_tareo-diciembre-kira_v2.xlsx")
SALIDA_DEF = os.path.join(BASE, "entregables",
                          "2026-12-07_corporacion-aji_tablero-asistencia-jornada-kuro_v1.xlsx")

# Parametros por defecto (editables luego en la hoja PARAMETROS) -----------------------
PARAMS = [
    ("JORNADA_DIARIA_H", 8, "Jornada maxima diaria (h). Constitucion art. 25; D.S. 007-2002-TR art. 1."),
    ("JORNADA_SEMANAL_H", 48, "Jornada maxima semanal (h). Misma base."),
    ("UMBRAL_AMBAR_H", 45, "Desde aqui (exclusive) la semana se pinta AMBAR; sobre 48 h, ROJO. [VALIDAR con Legal]"),
    ("REFRIGERIO_SUPUESTO_MIN", 30, "Refrigerio que se descuenta cuando el dia NO tiene 4 marcas. 30 = horario de RR. HH.; "
                                    "45 = minimo legal (escenario B de Hisaki). [VALIDAR]"),
    ("DIAS_PROGRAMADOS_SEMANA", 6, "Dias laborables programados por semana (lunes a sabado). [VALIDAR semanas con feriado/canje]"),
    ("FACTOR_TRAMO_25", 1.25, "Hora extra de las 2 primeras horas del dia: 1.25 = hora completa + 25 %. "
                              "Usar 0.25 si el sueldo ya paga esas horas y solo se debe la sobretasa. [REVISION LEGAL]"),
    ("FACTOR_TRAMO_35", 1.35, "Hora extra desde la 3.a hora del dia: 1.35 (o 0.35, mismo criterio). [REVISION LEGAL]"),
    ("DIVISOR_DIAS_MES", 30, "Valor hora = sueldo mensual / 30 / horas diarias."),
    ("SEMANAS_POR_MES", round(52 / 12, 6), "Para pasar de semana a mes: 52 / 12."),
]

AZUL = PatternFill("solid", fgColor="1F4E78")
VERDE = PatternFill("solid", fgColor="C6EFCE")
AMBAR = PatternFill("solid", fgColor="FFEB9C")
ROJO = PatternFill("solid", fgColor="FFC7CE")
INPUT = PatternFill("solid", fgColor="FFF2CC")
GRIS = PatternFill("solid", fgColor="EDEDED")
BLANCO_B = Font(bold=True, color="FFFFFF")
NEGRITA = Font(bold=True)


class ErrorEstructura(Exception):
    pass


def norm(txt):
    """Parte en espanol del encabezado (soporta rotulos bilingues 'ES\\n中文' o 'ES 中文')."""
    s = "" if txt is None else str(txt)
    s = s.split("\n")[0]
    s = re.split(r"[　-鿿＀-￯]", s)[0]
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().upper()


def ruta_versionada(ruta):
    if not os.path.exists(ruta):
        return ruta
    base, ext = os.path.splitext(ruta)
    m = re.search(r"_v(\d+)$", base)
    raiz, n = (base[:m.start()], int(m.group(1))) if m else (base, 1)
    while True:
        n += 1
        nueva = "%s_v%d%s" % (raiz, n, ext)
        if not os.path.exists(nueva):
            return nueva


# --------------------------------------------------------------------------- lectura
NECESARIAS = {"FECHA": ("FECHA",), "ID": ("ID_HUELLERO", "ID HUELLERO", "ID"),
              "PERIODO": ("ID_PERIODO", "ID PERIODO"), "COND": ("CONDICION",),
              "COD": ("CODIGO",), "NMARCAS": ("N_MARCAS", "N MARCAS"),
              "BRUTAS": ("HORAS_BRUTAS", "HORAS BRUTAS"), "NETAS": ("HORAS_NETAS", "HORAS NETAS"),
              "REFR": ("REFRIGERIO_MIN", "REFRIGERIO MIN"), "ORIGEN": ("ORIGEN",),
              "OBS": ("OBSERVACION",), "TARD": ("MIN_TARDANZA_REAL", "MIN TARDANZA REAL")}


def leer_base(ruta):
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    hoja = next((n for n in wb.sheetnames if norm(n).replace(" ", "_").startswith("BASE_DIARIA")), None)
    if not hoja:
        raise ErrorEstructura("No existe la hoja BASE_DIARIA. Hojas: %s" % wb.sheetnames)
    filas = list(wb[hoja].iter_rows(values_only=True))
    fila_enc = next((i for i, f in enumerate(filas[:15])
                     if "FECHA" in [norm(c) for c in f] and "CODIGO" in [norm(c) for c in f]), None)
    if fila_enc is None:
        raise ErrorEstructura("BASE_DIARIA: no se hallo el encabezado (FECHA / CODIGO).")
    enc = [norm(c) for c in filas[fila_enc]]
    col = {}
    for k, alias in NECESARIAS.items():
        j = next((enc.index(a) for a in alias if a in enc), None)
        if j is None:
            raise ErrorEstructura("BASE_DIARIA: falta la columna %s." % alias[0])
        col[k] = j
    datos = []
    for f in filas[fila_enc + 1:]:
        if not f or not isinstance(f[col["FECHA"]], (dt.datetime, dt.date)):
            continue
        fecha = f[col["FECHA"]]
        fecha = fecha.date() if isinstance(fecha, dt.datetime) else fecha
        idh = str(f[col["ID"]]).strip() if f[col["ID"]] not in (None, "") else ""
        per = str(f[col["PERIODO"]] or "").strip()
        datos.append({
            "fecha": fecha, "id": idh, "periodo": per,
            "clave": idh if idh else "SIN-ID (%s)" % per,
            "cond": str(f[col["COND"]] or "").strip().upper(),
            "cod": str(f[col["COD"]] or "").strip().upper(),
            "nmarcas": int(f[col["NMARCAS"]] or 0),
            "brutas": float(f[col["BRUTAS"]] or 0), "netas": float(f[col["NETAS"]] or 0),
            "refr": float(f[col["REFR"]] or 0),
            "origen": str(f[col["ORIGEN"]] or "").strip().upper(),
            "obs": str(f[col["OBS"]] or "").strip(),
            "tard": float(f[col["TARD"]] or 0),
        })
    if not datos:
        raise ErrorEstructura("BASE_DIARIA sin filas de datos.")
    return hoja, datos


def estado_dato(d):
    """Clasifica el dia para decidir si entra al calculo de jornada."""
    obs = d["obs"].upper()
    if d["brutas"] <= 0:
        return "SIN HORAS", 0
    if "PROVISIONAL" in obs:
        return "PROVISIONAL (excluido)", 0
    if "SALIDA POR DEFECTO" in obs:
        return "SALIDA POR DEFECTO (asumida)", 1
    if d["origen"] == "CORRECCION":
        return "CERRADO (con correccion RR. HH.)", 1
    return "CERRADO", 1


def semana_iso(f):
    y, w, _ = f.isocalendar()
    lunes = f - dt.timedelta(days=f.weekday())
    return "%d-S%02d (%s-%s)" % (y, w, lunes.strftime("%d/%m"), (lunes + dt.timedelta(days=6)).strftime("%d/%m"))


# --------------------------------------------------------------------------- calculo espejo (Python)
def calculo_espejo(datos, p):
    """Mismo calculo que las formulas de Excel; sirve como cuadre y para el resumen."""
    sem = {}
    for d in datos:
        est, inc = estado_dato(d)
        if not inc:
            continue
        h = d["netas"] if d["nmarcas"] >= 4 else max(0.0, d["brutas"] - p["REFRIGERIO_SUPUESTO_MIN"] / 60.0)
        exc = max(0.0, h - p["JORNADA_DIARIA_H"])
        k = (d["clave"], semana_iso(d["fecha"]))
        s = sem.setdefault(k, {"cond": d["cond"], "dias": 0, "h": 0.0, "exc": 0.0, "h25": 0.0, "h35": 0.0})
        s["dias"] += 1
        s["h"] += h
        s["exc"] += exc
        s["h25"] += min(exc, 2)
        s["h35"] += max(0.0, exc - 2)
    for s in sem.values():
        s["prom"] = s["h"] / s["dias"]
        s["equiv"] = s["h"] if s["dias"] >= p["DIAS_PROGRAMADOS_SEMANA"] else s["prom"] * p["DIAS_PROGRAMADOS_SEMANA"]
        s["sem"] = ("ROJO" if s["equiv"] > p["JORNADA_SEMANAL_H"] else
                    "AMBAR" if s["equiv"] > p["UMBRAL_AMBAR_H"] else "VERDE")
    return sem


# --------------------------------------------------------------------------- escritura
def encabezado(ws, fila, textos, anchos=None):
    for j, t in enumerate(textos, 1):
        c = ws.cell(row=fila, column=j, value=t)
        c.fill, c.font = AZUL, BLANCO_B
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[fila].height = 45
    if anchos:
        for j, a in enumerate(anchos, 1):
            ws.column_dimensions[get_column_letter(j)].width = a


def semaforo_cf(ws, rango, col_txt):
    """Formato condicional sobre la columna de texto del semaforo (ROJO / AMBAR / VERDE)."""
    primera = rango.split(":")[0]
    fila0 = re.sub(r"[A-Z]+", "", primera)
    ref = "$%s%s" % (col_txt, fila0)
    for txt, fill in (("ROJO", ROJO), ("AMBAR", AMBAR), ("VERDE", VERDE)):
        ws.conditional_formatting.add(rango, FormulaRule(formula=['%s="%s"' % (ref, txt)], fill=fill))


def escribir(ruta_tareo, hoja, datos, salida):
    p = {k: v for k, v, _ in PARAMS}
    espejo = calculo_espejo(datos, p)
    wb = openpyxl.Workbook()

    # ---------------- PARAMETROS (nombres definidos para que las formulas se lean bien)
    wp = wb.active
    wp.title = "PARAMETROS"
    wp["A1"] = "Parámetros del tablero (celdas amarillas editables)"
    wp["A1"].font = Font(bold=True, size=13)
    encabezado(wp, 3, ["Parámetro", "Valor", "Explicación"], [28, 12, 110])
    for i, (k, v, e) in enumerate(PARAMS, 4):
        wp.cell(row=i, column=1, value=k)
        c = wp.cell(row=i, column=2, value=v)
        c.fill = INPUT
        wp.cell(row=i, column=3, value=e).alignment = Alignment(wrap_text=True)
        wb.defined_names[k] = openpyxl.workbook.defined_name.DefinedName(k, attr_text="PARAMETROS!$B$%d" % i)

    # ---------------- DIARIO
    wd = wb.create_sheet("DIARIO")
    cols = ["ID", "ID periodo", "Condición", "Fecha", "Semana ISO", "Código del día", "N.º marcas",
            "Horas brutas (tareo)", "Horas netas (tareo)", "Estado del dato", "Incluye (1/0)",
            "Horas de jornada", "Exceso diario sobre 8 h", "Horas tramo 25 %", "Horas tramo 35 %"]
    encabezado(wd, 1, cols, [16, 11, 11, 11, 24, 10, 8, 10, 10, 30, 8, 10, 10, 10, 10])
    datos_ord = sorted(datos, key=lambda d: (d["clave"].zfill(6), d["fecha"]))
    for i, d in enumerate(datos_ord, 2):
        est, inc = estado_dato(d)
        vals = [d["clave"], d["periodo"], d["cond"], d["fecha"], semana_iso(d["fecha"]), d["cod"],
                d["nmarcas"], d["brutas"], d["netas"], est, inc]
        for j, v in enumerate(vals, 1):
            wd.cell(row=i, column=j, value=v)
        wd.cell(row=i, column=4).number_format = "DD/MM/YYYY"
        wd.cell(row=i, column=12, value="=IF(K{r}=1,IF(G{r}>=4,I{r},MAX(0,H{r}-REFRIGERIO_SUPUESTO_MIN/60)),0)"
                .format(r=i))
        wd.cell(row=i, column=13, value="=MAX(0,L{r}-JORNADA_DIARIA_H)".format(r=i))
        wd.cell(row=i, column=14, value="=MIN(M{r},2)".format(r=i))
        wd.cell(row=i, column=15, value="=MAX(0,M{r}-2)".format(r=i))
        for j in (8, 9, 12, 13, 14, 15):
            wd.cell(row=i, column=j).number_format = "0.00"
        if not inc:
            for j in range(1, 16):
                wd.cell(row=i, column=j).fill = GRIS
    nd = len(datos_ord) + 1
    wd.freeze_panes = "B2"
    wd.auto_filter.ref = "A1:O%d" % nd
    R = lambda c: "DIARIO!$%s$2:$%s$%d" % (c, c, nd)

    # ---------------- SEMANAL
    ws = wb.create_sheet("SEMANAL")
    ws["A1"] = "Horas de jornada por ID y semana ISO (lunes a domingo) vs. 48 h"
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"] = ("Semáforo sobre 'Horas semana equivalentes': real si la semana tiene todos los dias programados; "
                "si no, promedio diario x dias programados [ESTIMADO]. Verde <= 45 h; ambar > 45 y <= 48 h; rojo > 48 h.")
    ws["A2"].alignment = Alignment(wrap_text=True)
    ws.merge_cells("A2:N2")
    ws.row_dimensions[2].height = 32
    cab = ["ID", "Condición", "Semana ISO", "Días con horas (incluidos)", "Horas de jornada (real)",
           "Promedio diario", "Horas semana equivalentes", "Base", "Exceso sobre 48 h", "Exceso diario acumulado",
           "Horas tramo 25 %", "Horas tramo 35 %", "Días > 8 h", "Semáforo"]
    encabezado(ws, 4, cab, [16, 11, 24, 10, 11, 10, 12, 14, 10, 11, 10, 10, 8, 10])
    claves = sorted(espejo.keys(), key=lambda k: (k[1], k[0].zfill(6)))
    for i, (cl, se) in enumerate(claves, 5):
        ws.cell(row=i, column=1, value=cl)
        ws.cell(row=i, column=2, value=espejo[(cl, se)]["cond"])
        ws.cell(row=i, column=3, value=se)
        crit = '%s,$A%d,%s,$C%d' % (R("A"), i, R("E"), i)
        ws.cell(row=i, column=4, value="=SUMIFS(%s,%s)" % (R("K"), crit))
        ws.cell(row=i, column=5, value="=SUMIFS(%s,%s)" % (R("L"), crit))
        ws.cell(row=i, column=6, value="=IF(D{r}>0,E{r}/D{r},0)".format(r=i))
        ws.cell(row=i, column=7, value="=IF(D{r}>=DIAS_PROGRAMADOS_SEMANA,E{r},F{r}*DIAS_PROGRAMADOS_SEMANA)".format(r=i))
        ws.cell(row=i, column=8, value='=IF(D{r}>=DIAS_PROGRAMADOS_SEMANA,"REAL","PROYECTADA [ESTIMADO]")'.format(r=i))
        ws.cell(row=i, column=9, value="=MAX(0,G{r}-JORNADA_SEMANAL_H)".format(r=i))
        ws.cell(row=i, column=10, value="=SUMIFS(%s,%s)" % (R("M"), crit))
        ws.cell(row=i, column=11, value="=SUMIFS(%s,%s)" % (R("N"), crit))
        ws.cell(row=i, column=12, value="=SUMIFS(%s,%s)" % (R("O"), crit))
        ws.cell(row=i, column=13, value='=COUNTIFS(%s,$A%d,%s,$C%d,%s,">0")' % (R("A"), i, R("E"), i, R("M")))
        ws.cell(row=i, column=14, value='=IF(G{r}>JORNADA_SEMANAL_H,"ROJO",IF(G{r}>UMBRAL_AMBAR_H,"AMBAR","VERDE"))'
                .format(r=i))
        for j in (5, 6, 7, 9, 10, 11, 12):
            ws.cell(row=i, column=j).number_format = "0.00"
    ns = len(claves) + 4
    semaforo_cf(ws, "G5:G%d" % ns, "N")
    semaforo_cf(ws, "N5:N%d" % ns, "N")
    ws.freeze_panes = "B5"
    ws.auto_filter.ref = "A4:N%d" % ns
    # totales
    t = ns + 2
    ws.cell(row=t, column=1, value="Resumen").font = NEGRITA
    resumen = [("IDs-semana evaluados", "=COUNTA(A5:A%d)" % ns),
               ("En ROJO (> 48 h)", '=COUNTIF(N5:N%d,"ROJO")' % ns),
               ("En AMBAR (> 45 y <= 48 h)", '=COUNTIF(N5:N%d,"AMBAR")' % ns),
               ("En VERDE (<= 45 h)", '=COUNTIF(N5:N%d,"VERDE")' % ns),
               ("RXH en ROJO", '=COUNTIFS(N5:N%d,"ROJO",B5:B%d,"RXH")' % (ns, ns)),
               ("Horas tramo 25 % (total)", "=SUM(K5:K%d)" % ns),
               ("Horas tramo 35 % (total)", "=SUM(L5:L%d)" % ns),
               ("Promedio de horas semana equivalentes", "=IF(COUNT(G5:G%d)>0,AVERAGE(G5:G%d),0)" % (ns, ns))]
    for k, (a, f) in enumerate(resumen, t + 1):
        ws.cell(row=k, column=1, value=a)
        c = ws.cell(row=k, column=5, value=f)
        c.number_format = "0.00"

    # ---------------- CONTINGENCIA
    wc = wb.create_sheet("CONTINGENCIA")
    wc["A1"] = "Contingencia de sobretiempo por ID (Kira escribe el sueldo mensual real en la columna amarilla)"
    wc["A1"].font = Font(bold=True, size=13)
    wc["A2"] = ("Valor hora = sueldo / DIVISOR_DIAS_MES / JORNADA_DIARIA_H. Monto = h25 x valor hora x FACTOR_TRAMO_25 "
                "+ h35 x valor hora x FACTOR_TRAMO_35. Sin sueldo, la fila queda vacia (no se inventan montos). "
                "Mensual = monto del periodo / dias incluidos x dias programados x semanas por mes [ESTIMADO]. "
                "No incluye beneficios, EsSalud, intereses ni multas. [REVISION LEGAL]")
    wc["A2"].alignment = Alignment(wrap_text=True)
    wc.merge_cells("A2:J2")
    wc.row_dimensions[2].height = 60
    cabc = ["ID", "Condición", "Sueldo mensual S/ (dato real)", "Valor hora S/", "Días incluidos",
            "Horas tramo 25 %", "Horas tramo 35 %", "Monto periodo S/", "Monto mensual estimado S/", "Observación"]
    encabezado(wc, 4, cabc, [16, 11, 14, 11, 10, 10, 10, 13, 14, 40])
    ids = sorted({k[0] for k in espejo}, key=lambda x: x.zfill(6))
    RS = lambda c: "SEMANAL!$%s$5:$%s$%d" % (c, c, ns)
    dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True)
    wc.add_data_validation(dv)
    for i, cl in enumerate(ids, 5):
        cond = next(espejo[k]["cond"] for k in espejo if k[0] == cl)
        wc.cell(row=i, column=1, value=cl)
        wc.cell(row=i, column=2, value=cond)
        c = wc.cell(row=i, column=3)
        c.fill = INPUT
        c.number_format = '"S/ "#,##0.00'
        dv.add(c)
        wc.cell(row=i, column=4, value='=IF(C{r}="","",C{r}/DIVISOR_DIAS_MES/JORNADA_DIARIA_H)'.format(r=i))
        wc.cell(row=i, column=5, value="=SUMIFS(%s,%s,$A%d)" % (RS("D"), RS("A"), i))
        wc.cell(row=i, column=6, value="=SUMIFS(%s,%s,$A%d)" % (RS("K"), RS("A"), i))
        wc.cell(row=i, column=7, value="=SUMIFS(%s,%s,$A%d)" % (RS("L"), RS("A"), i))
        wc.cell(row=i, column=8, value='=IF(C{r}="","",F{r}*D{r}*FACTOR_TRAMO_25+G{r}*D{r}*FACTOR_TRAMO_35)'.format(r=i))
        wc.cell(row=i, column=9, value='=IF(OR(C{r}="",E{r}=0),"",H{r}/E{r}*DIAS_PROGRAMADOS_SEMANA*SEMANAS_POR_MES)'
                .format(r=i))
        wc.cell(row=i, column=10, value=("RXH: el cálculo solo aplica si se reconoce relación laboral [REVISIÓN LEGAL]"
                                         if cond == "RXH" else ""))
        for j in (4, 8, 9):
            wc.cell(row=i, column=j).number_format = '"S/ "#,##0.00'
        for j in (6, 7):
            wc.cell(row=i, column=j).number_format = "0.00"
    nc = len(ids) + 4
    tc = nc + 1
    wc.cell(row=tc, column=1, value="TOTAL").font = NEGRITA
    for j, col in ((5, "E"), (6, "F"), (7, "G"), (8, "H"), (9, "I")):
        c = wc.cell(row=tc, column=j, value="=SUM(%s5:%s%d)" % (col, col, nc))
        c.font = NEGRITA
        c.number_format = '"S/ "#,##0.00' if j >= 8 else "0.00"
    wc.cell(row=tc + 1, column=1, value="Sueldos cargados")
    wc.cell(row=tc + 1, column=5, value="=COUNT(C5:C%d)&\" de \"&COUNTA(A5:A%d)" % (nc, nc))
    wc.freeze_panes = "C5"

    # ---------------- ALERTAS_RXH
    wa = wb.create_sheet("ALERTAS_RXH")
    wa["A1"] = "Personas RXH con horario y control de asistencia (indicio de subordinación, para Legal)"
    wa["A1"].font = Font(bold=True, size=13)
    wa["A2"] = ("Una fila por ID con condicion RXH. Marcar en el biometrico y tener tardanzas controladas son indicios "
                "(no prueba) de relacion laboral; la calificacion la hace Legal / abogado. [REVISION LEGAL]")
    wa["A2"].alignment = Alignment(wrap_text=True)
    wa.merge_cells("A2:G2")
    wa.row_dimensions[2].height = 32
    encabezado(wa, 4, ["ID", "Días con marcacion", "Días con tardanza registrada", "Horas semana equivalentes (max.)",
                       "Semáforo jornada (peor semana)", "Indicios observados", "Alerta"], [16, 11, 12, 13, 13, 46, 12])
    rxh = sorted({d["clave"] for d in datos if d["cond"] == "RXH"}, key=lambda x: x.zfill(6))
    for i, cl in enumerate(rxh, 5):
        sub = [d for d in datos if d["clave"] == cl]
        dm = sum(1 for d in sub if d["nmarcas"] > 0)
        dt_ = sum(1 for d in sub if d["cod"] == "TARD.")
        wa.cell(row=i, column=1, value=cl)
        wa.cell(row=i, column=2, value=dm)
        wa.cell(row=i, column=3, value=dt_)
        c = wa.cell(row=i, column=4, value='=IFERROR(_xlfn.MAXIFS(%s,%s,A%d),0)' % (RS("G"), RS("A"), i))
        c.number_format = "0.00"
        wa.cell(row=i, column=5, value='=IF(D{r}>JORNADA_SEMANAL_H,"ROJO",IF(D{r}>UMBRAL_AMBAR_H,"AMBAR","VERDE"))'
                .format(r=i))
        ind = ["horario fijo (COD_HORARIO)"] + (["marca en biometrico"] if dm else []) + \
              (["tardanzas controladas"] if dt_ else [])
        wa.cell(row=i, column=6, value="; ".join(ind))
        wa.cell(row=i, column=7, value="ALTA" if dm else "REVISAR")
    na = len(rxh) + 4
    semaforo_cf(wa, "E5:E%d" % na, "E")
    wa.cell(row=na + 2, column=1, value="RXH con marcación").font = NEGRITA
    wa.cell(row=na + 2, column=2, value='=COUNTIF(B5:B%d,">0")' % na)
    wa.cell(row=na + 3, column=1, value="RXH con semana > 48 h").font = NEGRITA
    wa.cell(row=na + 3, column=2, value='=COUNTIF(E5:E%d,"ROJO")' % na)

    # ---------------- CUADRE
    wq = wb.create_sheet("CUADRE")
    wq["A1"] = "Cuadres de control (antes vs. después)"
    wq["A1"].font = Font(bold=True, size=13)
    encabezado(wq, 3, ["Control", "Fuente (tareo)", "Tablero", "Diferencia", "Estado"], [52, 14, 14, 12, 10])
    n_inc = sum(estado_dato(d)[1] for d in datos)
    ctrl = [
        ("Filas de BASE_DIARIA leídas vs. filas en DIARIO", len(datos), "=COUNTA(DIARIO!A2:A%d)" % nd),
        ("Suma horas brutas", round(sum(d["brutas"] for d in datos), 2), "=ROUND(SUM(DIARIO!H2:H%d),2)" % nd),
        ("Suma horas netas (tareo)", round(sum(d["netas"] for d in datos), 2), "=ROUND(SUM(DIARIO!I2:I%d),2)" % nd),
        ("Días incluidos en jornada", n_inc, "=SUM(DIARIO!K2:K%d)" % nd),
        ("Días incluidos: DIARIO vs. SEMANAL", n_inc, "=SUM(SEMANAL!D5:D%d)" % ns),
        ("Horas de jornada: DIARIO vs. SEMANAL", "=ROUND(SUM(DIARIO!L2:L%d),2)" % nd, "=ROUND(SUM(SEMANAL!E5:E%d),2)" % ns),
        ("Exceso diario: DIARIO vs. SEMANAL", "=ROUND(SUM(DIARIO!M2:M%d),2)" % nd, "=ROUND(SUM(SEMANAL!J5:J%d),2)" % ns),
        ("Tramos 25 % + 35 % = exceso diario", "=ROUND(SUM(SEMANAL!J5:J%d),2)" % ns,
         "=ROUND(SUM(SEMANAL!K5:K%d)+SUM(SEMANAL!L5:L%d),2)" % (ns, ns)),
        ("Horas de jornada: Python (refrigerio por defecto) vs. Excel",
         round(sum(s["h"] for s in espejo.values()), 2), "=ROUND(SUM(SEMANAL!E5:E%d),2)" % ns),
    ]
    for i, (a, b, c) in enumerate(ctrl, 4):
        wq.cell(row=i, column=1, value=a)
        wq.cell(row=i, column=2, value=b)
        wq.cell(row=i, column=3, value=c)
        wq.cell(row=i, column=4, value="=ROUND(C{r}-B{r},2)".format(r=i))
        wq.cell(row=i, column=5, value='=IF(D{r}=0,"OK","REVISAR")'.format(r=i))
    wq.cell(row=len(ctrl) + 5, column=1,
            value="Nota: el ultimo control solo da OK con REFRIGERIO_SUPUESTO_MIN = %d (valor con que se genero)."
            % p["REFRIGERIO_SUPUESTO_MIN"])
    ne = len(ctrl) + 3
    wq.conditional_formatting.add("E4:E%d" % ne, FormulaRule(formula=['$E4="OK"'], fill=VERDE))
    wq.conditional_formatting.add("E4:E%d" % ne, FormulaRule(formula=['$E4="REVISAR"'], fill=ROJO))

    # ---------------- NOTAS
    wn = wb.create_sheet("Notas metodológicas")
    fechas = sorted({d["fecha"] for d in datos})
    notas = [
        "TABLERO DE JORNADA SEMANAL - corporacion-aji - prototipo v1 (Kuro, Sala Analítica y BI)",
        "",
        "Fuente: %s, hoja %s (solo lectura). Periodo: %s a %s. Generado: %s." % (
            os.path.basename(ruta_tareo), hoja, fechas[0].strftime("%d/%m/%Y"), fechas[-1].strftime("%d/%m/%Y"),
            dt.datetime.now().strftime("%d/%m/%Y %H:%M")),
        "Privacidad: sin nombres ni DNI (solo ID del huellero, ID de periodo y condicion). Contiene datos de asistencia "
        "(Ley 29733): no publicar ni subir a docs/.",
        "",
        "FICHA DEL KPI PRINCIPAL",
        "Definicion: horas de jornada efectiva por persona y semana ISO (lunes a domingo).",
        "Formula: suma de horas de jornada del dia. Dia con 4 marcas = HORAS_NETAS del tareo (descuenta el refrigerio "
        "marcado); dia con 2 o 3 marcas = horas brutas - REFRIGERIO_SUPUESTO_MIN.",
        "Fuente: BASE_DIARIA del tareo de Kira (Planillas). Periodicidad: semanal (y cierre mensual).",
        "Meta: <= 48 h por semana y <= 8 h por dia (Constitucion art. 25; D.S. 007-2002-TR, art. 1). "
        "Responsable del dato: Planillas (Kira); lectura legal: Hisaki; decision: gerencia de AJI.",
        "Semáforo: verde <= 45 h; ambar > 45 y <= 48 h; rojo > 48 h (umbral ambar [VALIDAR con Legal]).",
        "",
        "CRITERIOS Y SUPUESTOS",
        "1. Se excluyen los dias PROVISIONALES (dia en curso con salida asumida) y los dias sin horas "
        "(DSO, PEND, NC, FALTA, SING, INC). Se pintan en gris en DIARIO.",
        "2. Salida por defecto (la persona solo marca la entrada): se incluye con la salida asumida por RR. HH.; "
        "queda marcada en 'Estado del dato'. [VALIDAR]",
        "3. Semana parcial: si la semana tiene menos dias incluidos que DIAS_PROGRAMADOS_SEMANA, las horas "
        "equivalentes son una PROYECCION (promedio diario x dias programados) y se rotulan [ESTIMADO]. "
        "La semana 2026-S49 empieza el 30/11 (fuera del tareo de diciembre): solo tiene martes a sabado.",
        "4. Exceso diario = horas de jornada del dia - 8 (minimo 0). Tramo 25 % = primeras 2 h del dia; "
        "tramo 35 % = desde la 3.a hora (D.S. 007-2002-TR, art. 10). Se usa el calculo diario porque no hay pacto "
        "de jornada redistribuida (criterio conservador del reporte legal de jornada). [REVISION LEGAL]",
        "5. Refrigerio supuesto = 30 min (horario de RR. HH.). Cambiar a 45 en PARAMETROS para el escenario del "
        "minimo legal; todo el libro se recalcula.",
        "6. CONTINGENCIA no lleva sueldos: los escribe Kira en el archivo (dato real). Factor 1.25/1.35 = hora "
        "completa + sobretasa; 0.25/0.35 si el sueldo ya cubre esas horas. No incluye beneficios sociales, EsSalud, "
        "intereses, indemnizacion por sobretiempo impuesto ni multas. Para RXH solo aplica si se reconoce relacion "
        "laboral. [REVISION LEGAL]",
        "7. Las horas del dia vienen redondeadas a 2 decimales por el tareo; se suman sin re-redondear.",
        "8. Feriados y canjes (08/12 y 09/12 se canjean por 24/12 y 26/12): ajustar DIAS_PROGRAMADOS_SEMANA en "
        "esas semanas o usar la proyeccion con cuidado. [VALIDAR]",
        "",
        "NORMATIVA (verificar vigencia): Constitucion Politica del Peru, art. 25; D.S. 007-2002-TR (TUO de Jornada), "
        "arts. 1, 7, 9 y 10; D.S. 008-2002-TR; D.S. 004-2006-TR (registro de asistencia); Ley 29733.",
        "Reproducir: python3 clientes/corporacion-aji/trabajo/kuro_tablero_jornada.py --tareo <tareo.xlsx>",
    ]
    for k, tx in enumerate(notas, 1):
        c = wn.cell(row=k, column=1, value=tx)
        c.alignment = Alignment(wrap_text=True)
        if tx.isupper() or k == 1:
            c.font = NEGRITA
    wn.column_dimensions["A"].width = 130

    # orden de hojas: SEMANAL primero
    wb.move_sheet("SEMANAL", offset=-wb.sheetnames.index("SEMANAL"))
    wb.active = 0
    wb.save(salida)
    return espejo


def main():
    ap = argparse.ArgumentParser(description="Tablero de jornada semanal vs. 48 h - " + CLIENTE)
    ap.add_argument("--tareo", default=TAREO_DEF, help="Tareo de Kira con hoja BASE_DIARIA")
    ap.add_argument("--salida", default=SALIDA_DEF, help="Excel de salida (si existe, se crea _vN)")
    a = ap.parse_args()
    if not os.path.exists(a.tareo):
        print("AVISO: no existe el tareo %s" % a.tareo)
        return 2
    try:
        hoja, datos = leer_base(a.tareo)
    except ErrorEstructura as e:
        print("ERROR de estructura: %s" % e, file=sys.stderr)
        return 3
    salida = ruta_versionada(a.salida)
    esp = escribir(a.tareo, hoja, datos, salida)
    cnt = {}
    for s in esp.values():
        cnt[s["sem"]] = cnt.get(s["sem"], 0) + 1
    print("Filas leidas: %d | IDs-semana: %d | semaforo: %s" % (len(datos), len(esp), cnt))
    print("Horas de jornada (espejo Python): %.2f" % sum(s["h"] for s in esp.values()))
    print("Salida: %s" % salida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
