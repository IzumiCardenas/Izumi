#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kuro_comparar_tareos.py - Control de cuadre entre dos tareos (corporacion-aji)
==============================================================================
Compara un tareo de REFERENCIA (sistema de Izumi, TAREO_2026.xlsx) contra un
tareo CANDIDATO (p. ej. el generado por Kira) celda por celda, en un rango de
fechas, y escribe un Excel de cuadre con hojas Resumen, Diferencias y Totales.

Formatos de cuadricula soportados (deteccion automatica):
  * Tipo TAREO   : hoja mensual (DICIEMBRE) con fila de encabezado (N, ID, APELLIDOS..),
                   fila de fechas y fila I/S -> 2 columnas por dia (ingreso / salida).
  * Tipo REPORTE : hoja PLANILLA/RXH/PERSONAL del reporte para jefes, 1 columna por
                   dia con texto "HH:MM\\nHH:MM" o un codigo (DSO, FALTA...).
Si el libro tiene una hoja BASE_DIARIA (FECHA, ID_HUELLERO, CODIGO...) se usa su
CODIGO del dia (ASIST / TARD. / FALTA...). Si solo uno de los dos libros la tiene,
el codigo se compara al nivel de la cuadricula en ambos (MARCA / DSO / FALTA ...),
para que la comparacion sea justa.

Rotulos bilingues (v3 de Kira, ES / zh-CN): los encabezados «ES\n中文» o «ES 中文»
y los nombres de hoja «DICIEMBRE 12月», «PERSONAL 全体人员»... se reconocen por su
parte en espanol (norm_enc). Retrocompatible: sin caracteres chinos nada cambia.

Emparejamiento de trabajadores: por ID del huellero; los que no tienen ID se
emparejan por nombre normalizado (mayusculas, sin tildes, espacios simples).

Uso (desde la raiz del repositorio):
  python3 clientes/corporacion-aji/trabajo/kuro_comparar_tareos.py \\
      clientes/corporacion-aji/insumos/referencia_izumi/TAREO_2026.xlsx \\
      clientes/corporacion-aji/entregables/2026-12-07_corporacion-aji_tareo-diciembre-kira_v1.xlsx \\
      --desde 2026-12-01 --hasta 2026-12-07

Opciones: --hoja-ref / --hoja-cand (por defecto: DICIEMBRE o PERSONAL o la
primera hoja con encabezado ID), --salida (ruta del Excel; si ya existe se crea
la siguiente version _vN), --etiqueta-ref / --etiqueta-cand (textos de columnas).

Codigos de salida: 0 = OK, 2 = el archivo candidato (o la referencia) no existe,
3 = no se reconocio la estructura de la hoja.

Solo LEE los archivos de entrada (openpyxl read_only + data_only). No usar con
datos de otros clientes.
"""
import argparse
import datetime as dt
import os
import re
import sys
import unicodedata

try:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:  # pragma: no cover
    sys.exit("ERROR: se requiere openpyxl (pip install openpyxl).")

CLIENTE = "corporacion-aji"
RAIZ_CLIENTE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SALIDA_DEF = os.path.join(
    RAIZ_CLIENTE, "entregables", "2026-12-07_corporacion-aji_cuadre-tareo-kuro_v1.xlsx")

RE_HORA = re.compile(r"^(\d{1,2}):(\d{2})(?::\d{2})?\s*(\*?)$")
RE_DIA_TXT = re.compile(r"^(\d{1,2})(?:\s|$)")

# Alias de columnas de totales -> nombre canonico.
# Ojo: en TAREO "ASIST" = dias a tiempo y "DIAS ASISTIDOS" = todos los dias con asistencia;
# en el reporte para jefes "Asist." = dias asistidos y "Tard." / "Min. tard." son solo
# las tardanzas INJUSTIFICADAS (verificado contra TAREO_2026: MIN INJUST. = Min. tard. MES).
ALIAS_TOTALES = {
    "ASIST": "ASIST A TIEMPO", "DIAS ASISTIDOS": "DIAS ASISTIDOS", "ASIST.": "DIAS ASISTIDOS",
    "TARD.": "TARDANZAS", "TARD": "TARDANZAS", "TARDANZAS": "TARDANZAS",
    "MIN TARD.": "MIN TARDANZA", "MIN TARDANZA": "MIN TARDANZA", "MINUTOS DE RETARDO": "MIN TARDANZA",
    "MIN INJUST.": "MIN INJUSTIFICADOS", "MIN. INJUST.": "MIN INJUSTIFICADOS",
    "MIN. TARD. MES": "MIN INJUSTIFICADOS",
    "FALTA": "FALTAS", "FALTAS": "FALTAS", "FALTAS MES": "FALTAS",
    "HORAS": "HORAS", "HORAS TOTALES": "HORAS", "HORAS NETAS": "HORAS",
}
ALIAS_TOTALES_REPORTE = {"TARD.": "TARDANZAS INJUSTIFICADAS", "TARD": "TARDANZAS INJUSTIFICADAS"}
TOTALES_CLAVE = ["DIAS ASISTIDOS", "ASIST A TIEMPO", "TARDANZAS", "TARDANZAS INJUSTIFICADAS",
                 "MIN TARDANZA", "MIN INJUSTIFICADOS", "FALTAS", "HORAS"]
# Sinonimos de codigos de dia (se comparan ya traducidos)
ALIAS_CODIGOS = {"F": "FALTA", "FI": "FALTA", "CES": "CESADO", "CURSO": "EN CURSO",
                 "TARD": "TARD.", "TARDANZA": "TARD.", "ASISTENCIA": "ASIST"}


# --------------------------------------------------------------------------- utilidades
def sin_tildes(txt):
    return "".join(c for c in unicodedata.normalize("NFKD", txt)
                   if not unicodedata.combining(c))


def norm_txt(v):
    """Encabezados/nombres: mayusculas, sin tildes, espacios simples."""
    if v is None:
        return ""
    s = sin_tildes(str(v)).upper().replace("\n", " ")
    return re.sub(r"\s+", " ", s).strip()


RE_CJK = re.compile(r"[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]")


def norm_enc(v):
    """Encabezados y nombres de hoja: como norm_txt, pero sin la parte en chino.
    «MIN TARD.\n迟到分钟数» -> «MIN TARD.»; «PERSONAL 全体人员» -> «PERSONAL»;
    «Faltas\n1-15\n旷工\n1-15日» -> «FALTAS 1-15». Sin chino = norm_txt (v1/v2)."""
    if v is None:
        return ""
    s = str(v)
    if RE_CJK.search(s):
        lineas = [x for x in s.split("\n") if not RE_CJK.search(x)]
        if not lineas:  # todo en una linea: «ES 中文» -> se quita desde el primer caracter chino
            lineas = [RE_CJK.split(s, 1)[0]]
        s = "\n".join(lineas)
    return norm_txt(s)


def norm_id(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    s = str(v).strip()
    if re.fullmatch(r"\d+(\.0+)?", s):
        s = str(int(float(s)))
    return s


def norm_marca(v):
    """Devuelve (valor_normalizado, tiene_asterisco). Horas -> HH:MM."""
    if v is None:
        return "", False
    if isinstance(v, dt.datetime):
        v = v.time()
    if isinstance(v, dt.time):
        return "%02d:%02d" % (v.hour, v.minute), False
    s = str(v).strip()
    if not s:
        return "", False
    m = RE_HORA.match(s)
    if m:
        return "%02d:%02d" % (int(m.group(1)), int(m.group(2))), bool(m.group(3))
    s = norm_txt(s)
    return ALIAS_CODIGOS.get(s, s), False


def es_hora(s):
    return bool(re.fullmatch(r"\d\d:\d\d", s or ""))


def a_num(v):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def a_fecha(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    if isinstance(v, str):
        for f in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                return dt.datetime.strptime(v.strip()[:10], f).date()
            except ValueError:
                pass
    return None


# --------------------------------------------------------------------------- lectura
class ErrorEstructura(Exception):
    pass


def elegir_hoja(wb, preferida, mes_nombre):
    if preferida:
        if preferida in wb.sheetnames:
            return preferida
        for n in wb.sheetnames:  # «PERSONAL» tambien encuentra «PERSONAL 全体人员»
            if norm_enc(n) == norm_enc(preferida):
                return n
        raise ErrorEstructura("La hoja '%s' no existe. Hojas: %s"
                              % (preferida, ", ".join(wb.sheetnames)))
    for cand in (mes_nombre, "PERSONAL", "TAREO"):
        for n in wb.sheetnames:
            if norm_enc(n) == cand:
                return n
    for n in wb.sheetnames:  # primera hoja con encabezado ID / APELLIDOS
        ws = wb[n]
        for fila in ws.iter_rows(min_row=1, max_row=15, values_only=True):
            if any(norm_enc(c) in ("ID", "ID HUELLERO", "ID_HUELLERO") for c in fila):
                return n
    raise ErrorEstructura("No se encontro una hoja de tareo (con columna ID).")


def leer_cuadricula(wb, hoja, desde, hasta):
    """Lee una hoja de tareo. Devuelve dict con trabajadores, dias y totales."""
    ws = wb[hoja]
    filas = [list(r) for r in ws.iter_rows(values_only=True)]
    # 1) fila de encabezado
    h = None
    for i, fila in enumerate(filas[:20]):
        nf = [norm_enc(c) for c in fila]
        if any(c in ("ID", "ID HUELLERO", "ID_HUELLERO") for c in nf) or \
                any(c.startswith("APELLIDOS") for c in nf):
            h = i
            break
    if h is None:
        raise ErrorEstructura("Hoja '%s': no se hallo la fila de encabezado (ID / APELLIDOS)." % hoja)
    enc = [norm_enc(c) for c in filas[h]]
    col_id = next((j for j, c in enumerate(enc) if c in ("ID", "ID HUELLERO", "ID_HUELLERO")), None)
    col_nom = next((j for j, c in enumerate(enc)
                    if c.startswith("APELLIDOS") or c in ("NOMBRE", "NOMBRES", "TRABAJADOR")), None)
    col_cond = next((j for j, c in enumerate(enc) if c == "CONDICION"), None)
    if col_id is None and col_nom is None:
        raise ErrorEstructura("Hoja '%s': falta columna ID o APELLIDOS Y NOMBRES." % hoja)

    # 2) columnas de dias: fila (h..h+2) con mas fechas o numeros de dia
    mejor = (0, None, {})
    for k in range(h, min(h + 3, len(filas))):
        mapa = {}
        for j, c in enumerate(filas[k]):
            f = a_fecha(c) if isinstance(c, (dt.date, dt.datetime)) else None
            if f is None and isinstance(c, (int, float)) and not isinstance(c, bool) \
                    and float(c).is_integer() and 1 <= c <= 31 and k == h:
                f = _fecha_de_dia(int(c), desde)
            if f is None and isinstance(c, str):
                m = RE_DIA_TXT.match(c.strip())
                if m and 1 <= int(m.group(1)) <= 31:
                    f = _fecha_de_dia(int(m.group(1)), desde)
            if f is not None and f not in mapa:
                mapa[f] = j
        if len(mapa) > mejor[0]:
            mejor = (len(mapa), k, mapa)
    if mejor[0] < 1:
        raise ErrorEstructura("Hoja '%s': no se detectaron columnas de dias." % hoja)
    fila_dias, mapa_dias = mejor[1], mejor[2]
    cols = sorted(mapa_dias.values())
    paso = min((b - a for a, b in zip(cols, cols[1:])), default=1)
    doble = paso >= 2  # 2 columnas por dia (I / S)
    ultima_col_dia = max(cols) + (1 if doble else 0)

    # 3) columnas de totales (despues de la ultima columna de dia)
    col_tot = {}
    for j in range(ultima_col_dia + 1, len(enc)):
        if enc[j]:
            nombre = (ALIAS_TOTALES_REPORTE.get(enc[j]) if not doble else None) or \
                ALIAS_TOTALES.get(enc[j], enc[j])
            col_tot.setdefault(nombre, j)

    # 4) filas de datos
    inicio = max(h, fila_dias) + 1
    while inicio < len(filas) and doble and \
            norm_enc(_celda(filas[inicio], cols[0])) in ("I", "INGRESO"):
        inicio += 1
    trabajadores = []
    for nfila, fila in enumerate(filas[inicio:], inicio + 1):
        vid = norm_id(_celda(fila, col_id)) if col_id is not None else ""
        nom = norm_txt(_celda(fila, col_nom)) if col_nom is not None else ""
        if not vid and not nom:
            if trabajadores:
                break
            continue
        if nom.startswith(("SUBTOTAL", "TOTAL", "NOTAS")):
            break
        dias = {}
        for f, j in mapa_dias.items():
            if not (desde <= f <= hasta):
                continue
            if doble:
                ing, ast = norm_marca(_celda(fila, j))
                sal, _ = norm_marca(_celda(fila, j + 1))
            else:
                bruto = _celda(fila, j)
                partes = str(bruto).split("\n") if isinstance(bruto, str) else [bruto]
                ing, ast = norm_marca(partes[0])
                sal, _ = norm_marca(partes[1]) if len(partes) > 1 else ("", False)
                if not es_hora(ing) and not sal:
                    sal = ing  # codigo de dia completo (DSO, FALTA...)
            dias[f] = {"I": ing, "S": sal, "nota": ast, "cod_grid": codigo_grid(ing, sal)}
        tot = {k: a_num(_celda(fila, j)) for k, j in col_tot.items()}
        trabajadores.append({"id": vid, "nombre": nom, "fila": nfila,
                             "condicion": norm_txt(_celda(fila, col_cond)) if col_cond is not None else "",
                             "dias": dias, "totales": tot})
    if not trabajadores:
        raise ErrorEstructura("Hoja '%s': no se encontraron filas de trabajadores." % hoja)
    return {"hoja": hoja, "layout": "TAREO (I/S en 2 columnas)" if doble else "REPORTE (1 columna por dia)",
            "trabajadores": trabajadores, "fechas": sorted(f for f in mapa_dias if desde <= f <= hasta),
            "totales": list(col_tot.keys())}


def _celda(fila, j):
    return fila[j] if j is not None and j < len(fila) else None


def _fecha_de_dia(d, ref):
    try:
        return dt.date(ref.year, ref.month, d)
    except ValueError:
        return None


def codigo_grid(ing, sal):
    """Codigo del dia visto solo desde la cuadricula."""
    if es_hora(ing) or es_hora(sal):
        return "MARCA"
    if ing:
        return ing
    return "PEND"  # celda vacia = pendiente de carga


def leer_base_diaria(wb, desde, hasta):
    """Lee BASE_DIARIA si existe: {(clave_id|nombre): {fecha: {codigo, horas}}}."""
    nombre = next((n for n in wb.sheetnames if norm_enc(n) in ("BASE_DIARIA", "BASE DIARIA")), None)
    if not nombre:
        return None
    ws = wb[nombre]
    cab = None
    idx = {}
    res_id, res_nom = {}, {}
    for fila in ws.iter_rows(values_only=True):
        if cab is None:
            nf = [norm_enc(c) for c in fila]
            if "FECHA" in nf and "CODIGO" in nf:
                cab = nf
                for clave, alias in (("fecha", ("FECHA",)), ("codigo", ("CODIGO",)),
                                     ("id", ("ID_HUELLERO", "ID HUELLERO", "ID")),
                                     ("nom", ("APELLIDOS_Y_NOMBRES", "APELLIDOS Y NOMBRES", "NOMBRE")),
                                     ("horas", ("HORAS_NETAS", "HORAS NETAS", "HORAS")),
                                     ("tard", ("MIN_TARDANZA_REAL", "MIN TARDANZA")),
                                     ("injust", ("MIN_INJUSTIFICADOS", "MIN INJUSTIFICADOS"))):
                    idx[clave] = next((nf.index(a) for a in alias if a in nf), None)
            continue
        f = a_fecha(_celda(fila, idx["fecha"]))
        if f is None or not (desde <= f <= hasta):
            continue
        cod = norm_txt(_celda(fila, idx["codigo"]))
        reg = {"codigo": ALIAS_CODIGOS.get(cod, cod),
               "horas": a_num(_celda(fila, idx.get("horas"))),
               "tard": a_num(_celda(fila, idx.get("tard"))),
               "injust": a_num(_celda(fila, idx.get("injust")))}
        vid = norm_id(_celda(fila, idx.get("id")))
        nom = norm_txt(_celda(fila, idx.get("nom")))
        if vid:
            res_id.setdefault(vid, {})[f] = reg
        if nom:
            res_nom.setdefault(nom, {})[f] = reg
    if cab is None:
        return None
    return {"hoja": nombre, "por_id": res_id, "por_nombre": res_nom}


def cargar(ruta, hoja, desde, hasta):
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    try:
        mes = ["", "ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO", "AGOSTO",
               "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"][desde.month]
        h = elegir_hoja(wb, hoja, mes)
        datos = leer_cuadricula(wb, h, desde, hasta)
        datos["base"] = leer_base_diaria(wb, desde, hasta)
    finally:
        wb.close()
    datos["ruta"] = ruta
    return datos


def codigo_base(datos, trab, fecha):
    b = datos.get("base")
    if not b:
        return None
    reg = None
    if trab["id"]:
        reg = b["por_id"].get(trab["id"], {}).get(fecha)
    if reg is None and trab["nombre"]:
        reg = b["por_nombre"].get(trab["nombre"], {}).get(fecha)
    return reg


# --------------------------------------------------------------------------- comparacion
def emparejar(ref, cand):
    pares, usados = [], set()
    cand_id = {t["id"]: i for i, t in enumerate(cand) if t["id"]}
    cand_nom = {}
    for i, t in enumerate(cand):
        if t["nombre"]:
            cand_nom.setdefault(t["nombre"], i)
    solo_ref = []
    for t in ref:
        j = cand_id.get(t["id"]) if t["id"] else None
        metodo = "ID"
        if j is None or j in usados:
            j = cand_nom.get(t["nombre"]) if t["nombre"] else None
            metodo = "NOMBRE"
        if j is None or j in usados:
            solo_ref.append(t)
            continue
        usados.add(j)
        pares.append((t, cand[j], metodo))
    solo_cand = [t for i, t in enumerate(cand) if i not in usados]
    return pares, solo_ref, solo_cand


def clave(t):
    return t["id"] if t["id"] else "SIN-ID (fila %d)" % t["fila"]


def comparar(r, c, desde, hasta):
    fechas = [desde + dt.timedelta(days=k) for k in range((hasta - desde).days + 1)]
    usa_base = bool(r.get("base")) and bool(c.get("base"))
    pares, solo_ref, solo_cand = emparejar(r["trabajadores"], c["trabajadores"])
    detalle = []  # una fila por trabajador-dia
    for tr, tc, metodo in pares:
        for f in fechas:
            dr = tr["dias"].get(f, {"I": "", "S": "", "nota": False, "cod_grid": "SIN COLUMNA"})
            dc = tc["dias"].get(f, {"I": "", "S": "", "nota": False, "cod_grid": "SIN COLUMNA"})
            if usa_base:
                br, bc = codigo_base(r, tr, f), codigo_base(c, tc, f)
                cod_r = br["codigo"] if br else "SIN BASE"
                cod_c = bc["codigo"] if bc else "SIN BASE"
            else:
                cod_r, cod_c = dr["cod_grid"], dc["cod_grid"]
            ok_cod = cod_r == cod_c
            ok_i = dr["I"] == dc["I"]
            ok_s = dr["S"] == dc["S"]
            detalle.append({"id": clave(tr), "nombre": tr["nombre"], "metodo": metodo,
                            "condicion": tr["condicion"] or tc["condicion"], "fecha": f,
                            "cod_r": cod_r, "cod_c": cod_c,
                            "i_r": dr["I"], "i_c": dc["I"], "s_r": dr["S"], "s_c": dc["S"],
                            "nota_r": dr["nota"], "nota_c": dc["nota"],
                            "ok_cod": ok_cod, "ok_i": ok_i, "ok_s": ok_s,
                            "ok": ok_cod and ok_i and ok_s})
    return {"fechas": fechas, "usa_base": usa_base, "pares": pares,
            "solo_ref": solo_ref, "solo_cand": solo_cand, "detalle": detalle}


def pct(n, d):
    return round(100.0 * n / d, 2) if d else None


# --------------------------------------------------------------------------- salida Excel
AZUL = PatternFill("solid", fgColor="1F4E78")
VERDE = PatternFill("solid", fgColor="C6EFCE")
ROJO = PatternFill("solid", fgColor="FFC7CE")
AMBAR = PatternFill("solid", fgColor="FFEB9C")
BLANCO_B = Font(bold=True, color="FFFFFF")
NEGRITA = Font(bold=True)


def tabla(ws, fila, encabezado, filas, anchos=None):
    for j, t in enumerate(encabezado, 1):
        c = ws.cell(row=fila, column=j, value=t)
        c.fill, c.font = AZUL, BLANCO_B
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, f in enumerate(filas, fila + 1):
        for j, v in enumerate(f, 1):
            ws.cell(row=i, column=j, value=v)
    if anchos:
        for j, a in enumerate(anchos, 1):
            ws.column_dimensions[get_column_letter(j)].width = max(
                ws.column_dimensions[get_column_letter(j)].width or 0, a)
    return fila + len(filas) + 2


def semaforo(celda, valor):
    if valor is None:
        return
    celda.fill = VERDE if valor >= 99.999 else (AMBAR if valor >= 90 else ROJO)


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


def escribir(ruta, r, c, res, desde, hasta, et_r, et_c):
    det = res["detalle"]
    wb = openpyxl.Workbook()

    # ---------------- Resumen
    ws = wb.active
    ws.title = "Resumen"
    total = len(det)
    ok = sum(d["ok"] for d in det)
    ok_cod = sum(d["ok_cod"] for d in det)
    nivel = ("CODIGO de BASE_DIARIA (ASIST / TARD. / FALTA ...)" if res["usa_base"]
             else "codigo de la cuadricula (MARCA / DSO / FALTA / NC / PEND ...)")
    difs_cod = total - ok_cod
    ws["A1"] = "CUADRE DE TAREO - %s vs %s (%s a %s)" % (et_r, et_c, desde.strftime("%d/%m/%Y"),
                                                      hasta.strftime("%d/%m/%Y"))
    ws["A1"].font = Font(bold=True, size=13)
    lineas = [
        "Resumen ejecutivo:",
        "1. Coincidencia total (codigo + ingreso + salida): %s %% de %d celdas trabajador-dia."
        % (pct(ok, total), total),
        "2. Coincidencia solo de codigo del dia: %s %% (%d diferencias de codigo)."
        % (pct(ok_cod, total), difs_cod),
        "3. Trabajadores emparejados: %d | solo en %s: %d | solo en %s: %d."
        % (len(res["pares"]), et_r, len(res["solo_ref"]), et_c, len(res["solo_cand"])),
        "4. Nivel de codigo comparado: %s." % nivel,
        "5. Accion: revisar la hoja Diferencias (rojo) y los Totales con diferencia distinta de 0.",
    ]
    for k, t in enumerate(lineas, 2):
        ws.cell(row=k, column=1, value=t).font = NEGRITA if k == 2 else Font()
    fila = len(lineas) + 3
    meta = [("Referencia (%s)" % et_r, r["ruta"]), ("Hoja referencia", "%s | %s | base diaria: %s"
            % (r["hoja"], r["layout"], r["base"]["hoja"] if r.get("base") else "no")),
            ("Candidato (%s)" % et_c, c["ruta"]), ("Hoja candidato", "%s | %s | base diaria: %s"
            % (c["hoja"], c["layout"], c["base"]["hoja"] if c.get("base") else "no")),
            ("Generado", dt.datetime.now().strftime("%d/%m/%Y %H:%M"))]
    fila = tabla(ws, fila, ["Dato", "Valor"], meta)

    # por dia
    filas_dia = []
    for f in res["fechas"]:
        sub = [d for d in det if d["fecha"] == f]
        n = len(sub)
        filas_dia.append([f, n, sum(d["ok_cod"] for d in sub), pct(sum(d["ok_cod"] for d in sub), n),
                          sum(d["ok"] for d in sub), pct(sum(d["ok"] for d in sub), n)])
    ws.cell(row=fila - 1, column=1, value="Coincidencia por dia").font = NEGRITA
    ini = fila
    fila = tabla(ws, fila, ["Fecha", "Trabajadores comparados", "Codigo igual", "% codigo",
                            "Celda completa igual", "% total"], filas_dia)
    for i in range(len(filas_dia)):
        ws.cell(row=ini + 1 + i, column=1).number_format = "DD/MM/YYYY"
        semaforo(ws.cell(row=ini + 1 + i, column=4), filas_dia[i][3])
        semaforo(ws.cell(row=ini + 1 + i, column=6), filas_dia[i][5])
    # por trabajador
    filas_tr = []
    for tr, tc, metodo in res["pares"]:
        sub = [d for d in det if d["id"] == clave(tr)]
        n = len(sub)
        filas_tr.append([clave(tr), tr["nombre"], tr["condicion"] or tc["condicion"], metodo, n,
                         pct(sum(d["ok_cod"] for d in sub), n), pct(sum(d["ok"] for d in sub), n),
                         sum(not d["ok"] for d in sub)])
    ws.cell(row=fila - 1, column=1, value="Coincidencia por trabajador").font = NEGRITA
    ini = fila
    fila = tabla(ws, fila, ["ID", "Apellidos y nombres", "Condicion", "Emparejado por", "Dias",
                            "% codigo", "% total", "N diferencias"], filas_tr)
    for i in range(len(filas_tr)):
        semaforo(ws.cell(row=ini + 1 + i, column=6), filas_tr[i][5])
        semaforo(ws.cell(row=ini + 1 + i, column=7), filas_tr[i][6])
    # faltantes
    falt = [[clave(t), t["nombre"], "Solo en %s (falta en %s)" % (et_r, et_c)] for t in res["solo_ref"]] + \
           [[clave(t), t["nombre"], "Solo en %s (falta en %s)" % (et_c, et_r)] for t in res["solo_cand"]]
    ws.cell(row=fila - 1, column=1, value="Trabajadores que faltan en un lado").font = NEGRITA
    if not falt:
        falt = [["-", "-", "Ninguno: ambos tareos tienen el mismo personal"]]
    tabla(ws, fila, ["ID", "Apellidos y nombres", "Situacion"], falt)
    for col, a in zip("ABCDEFGH", (22, 40, 14, 16, 14, 12, 12, 14)):
        ws.column_dimensions[col].width = a
    ws.freeze_panes = None

    # ---------------- Diferencias
    wd = wb.create_sheet("Diferencias")
    filas_d = []
    for d in det:
        if d["ok"]:
            continue
        campos = [n for n, k in (("CODIGO", "ok_cod"), ("INGRESO", "ok_i"), ("SALIDA", "ok_s")) if not d[k]]
        filas_d.append([d["id"], d["fecha"], d["cod_r"], d["cod_c"], d["i_r"], d["i_c"],
                        d["s_r"], d["s_c"], ", ".join(campos)])
    if not filas_d:
        filas_d = [["-", None, "Sin diferencias", "", "", "", "", "", ""]]
    tabla(wd, 1, ["ID", "Fecha", "Codigo %s" % et_r, "Codigo %s" % et_c, "Ingreso %s" % et_r,
                  "Ingreso %s" % et_c, "Salida %s" % et_r, "Salida %s" % et_c, "Campos distintos"],
          filas_d, [10, 12, 16, 16, 12, 12, 12, 12, 26])
    for i in range(2, len(filas_d) + 2):
        wd.cell(row=i, column=2).number_format = "DD/MM/YYYY"
        if "CODIGO" in str(wd.cell(row=i, column=9).value):
            for j in (3, 4):
                wd.cell(row=i, column=j).fill = ROJO
    wd.freeze_panes = "B2"
    if filas_d and filas_d[0][0] != "-":
        wd.auto_filter.ref = "A1:I%d" % (len(filas_d) + 1)

    # ---------------- Totales
    wt = wb.create_sheet("Totales")
    comunes = [k for k in r["totales"] if k in c["totales"]]
    orden = [k for k in TOTALES_CLAVE if k in comunes] + [k for k in comunes if k not in TOTALES_CLAVE]
    wt["A1"] = ("Totales de las columnas de resumen de cada hoja (cubren lo cargado en el mes, "
                "no solo el rango). Diferencia = %s - %s." % (et_c, et_r))
    wt["A1"].font = NEGRITA
    filas_t, sum_r, sum_c = [], {}, {}
    for tr, tc, metodo in res["pares"]:
        for k in orden:
            vr, vc = tr["totales"].get(k), tc["totales"].get(k)
            dif = None if vr is None or vc is None else round(vc - vr, 2)
            filas_t.append([clave(tr), k, vr, vc, dif, "OK" if dif == 0 else "REVISAR"])
            sum_r[k] = sum_r.get(k, 0) + (vr or 0)
            sum_c[k] = sum_c.get(k, 0) + (vc or 0)
    fila = 3
    wt.cell(row=fila - 1, column=1, value="Sumas de control (trabajadores emparejados)").font = NEGRITA
    ctrl = [[k, round(sum_r.get(k, 0), 2), round(sum_c.get(k, 0), 2),
             round(sum_c.get(k, 0) - sum_r.get(k, 0), 2)] for k in orden]
    if not ctrl:
        ctrl = [["(sin columnas de totales en comun)", None, None, None]]
    fila = tabla(wt, fila, ["Concepto", "Suma %s" % et_r, "Suma %s" % et_c, "Diferencia"], ctrl)
    # conteo de codigos en el rango
    cods = sorted({d["cod_r"] for d in det} | {d["cod_c"] for d in det})
    cnt = [[k, sum(d["cod_r"] == k for d in det), sum(d["cod_c"] == k for d in det)] for k in cods]
    for x in cnt:
        x.append(x[2] - x[1])
    wt.cell(row=fila - 1, column=1, value="Conteo de codigos del dia en el rango").font = NEGRITA
    fila = tabla(wt, fila, ["Codigo", "N %s" % et_r, "N %s" % et_c, "Diferencia"], cnt)
    wt.cell(row=fila - 1, column=1, value="Detalle por trabajador").font = NEGRITA
    ini = fila
    tabla(wt, fila, ["ID", "Concepto", et_r, et_c, "Diferencia", "Estado"], filas_t,
          [34, 22, 14, 14, 12, 10])
    for i, f in enumerate(filas_t):
        wt.cell(row=ini + 1 + i, column=6).fill = VERDE if f[5] == "OK" else ROJO

    # ---------------- Notas metodologicas
    wn = wb.create_sheet("Notas metodologicas")
    notas = [
        "Unidad de comparacion: trabajador x dia dentro del rango %s a %s." % (desde, hasta),
        "Emparejamiento: por ID del huellero; sin ID, por nombre normalizado (sin tildes, mayusculas).",
        "Codigo del dia: %s." % nivel,
        "Ingreso/Salida: se comparan como HH:MM; el asterisco (*) = 'tiene nota' y no cuenta como diferencia.",
        "Celda vacia en la cuadricula = PEND (pendiente de carga). 'EN CURSO' = dia provisional.",
        "% total = celdas donde coinciden codigo, ingreso y salida / celdas comparadas.",
        "Semaforo: verde = 100 %, ambar >= 90 %, rojo < 90 %.",
        "Totales: se toman de las columnas de resumen de cada hoja; cubren todo lo cargado del mes.",
        "Archivos de entrada solo se leen; este Excel contiene datos personales (Ley 29733): no publicar.",
    ]
    for k, t in enumerate(notas, 1):
        wn.cell(row=k, column=1, value=t)
    wn.column_dimensions["A"].width = 110

    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
    wb.save(ruta)
    return {"total": total, "ok": ok, "ok_cod": ok_cod, "difs": len([d for d in det if not d["ok"]])}


# --------------------------------------------------------------------------- main
def main(argv=None):
    p = argparse.ArgumentParser(description="Cuadre de tareos (referencia vs candidato) - " + CLIENTE)
    p.add_argument("referencia", help="Tareo de referencia (p. ej. TAREO_2026.xlsx de Izumi)")
    p.add_argument("candidato", help="Tareo a evaluar (p. ej. el de Kira)")
    p.add_argument("--desde", default="2026-12-01", help="Fecha inicial AAAA-MM-DD (def. 2026-12-01)")
    p.add_argument("--hasta", default="2026-12-07", help="Fecha final AAAA-MM-DD (def. 2026-12-07)")
    p.add_argument("--hoja-ref", default=None, help="Hoja de la referencia (def. automatica)")
    p.add_argument("--hoja-cand", default=None, help="Hoja del candidato (def. automatica)")
    p.add_argument("--salida", default=SALIDA_DEF, help="Excel de salida (si existe, se crea _vN)")
    p.add_argument("--etiqueta-ref", default="Izumi")
    p.add_argument("--etiqueta-cand", default="Kira")
    a = p.parse_args(argv)

    try:
        desde = dt.date.fromisoformat(a.desde)
        hasta = dt.date.fromisoformat(a.hasta)
    except ValueError:
        sys.exit("ERROR: fechas en formato AAAA-MM-DD.")
    if hasta < desde:
        sys.exit("ERROR: --hasta es anterior a --desde.")

    for etiqueta, ruta in (("referencia", a.referencia), ("candidato", a.candidato)):
        if not os.path.isfile(ruta):
            print("AVISO: el archivo %s todavia no existe:\n  %s\n"
                  "No se genero el cuadre. Vuelva a ejecutar cuando el archivo este disponible."
                  % (etiqueta, ruta), file=sys.stderr)
            return 2

    try:
        r = cargar(a.referencia, a.hoja_ref, desde, hasta)
        c = cargar(a.candidato, a.hoja_cand, desde, hasta)
    except ErrorEstructura as e:
        print("ERROR de estructura: %s" % e, file=sys.stderr)
        return 3

    res = comparar(r, c, desde, hasta)
    salida = ruta_versionada(a.salida)
    k = escribir(salida, r, c, res, desde, hasta, a.etiqueta_ref, a.etiqueta_cand)
    print("Referencia: hoja %s (%s), %d trabajadores, base diaria: %s"
          % (r["hoja"], r["layout"], len(r["trabajadores"]), "si" if r["base"] else "no"))
    print("Candidato : hoja %s (%s), %d trabajadores, base diaria: %s"
          % (c["hoja"], c["layout"], len(c["trabajadores"]), "si" if c["base"] else "no"))
    print("Emparejados: %d | solo referencia: %d | solo candidato: %d"
          % (len(res["pares"]), len(res["solo_ref"]), len(res["solo_cand"])))
    print("Celdas comparadas: %d | coincidencia codigo: %s %% | coincidencia total: %s %% | diferencias: %d"
          % (k["total"], pct(k["ok_cod"], k["total"]), pct(k["ok"], k["total"]), k["difs"]))
    print("Salida: %s" % salida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
