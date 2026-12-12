# -*- coding: utf-8 -*-
"""Componentes SVG reutilizables para los bocetos v3 (Shiro). Sin datos de otros clientes."""
import math, itertools
import segno
import barcode as pybarcode

RED = "#D62828"; RED_D = "#A81E1E"; KRAFT = "#C99A62"; INK = "#231F1C"; LABEL = "#FBF6EC"
THERMAL = "#F7F7F5"; YELLOW = "#FFD23F"; GREEN = "#3FA535"; CREAM = "#FBF5EC"

_uid = itertools.count(1)
def uid(p="u"):
    return f"{p}{next(_uid)}"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------------------------------------------------------------- QR real
def qr_svg(x, y, size, url="https://wa.me/51966378988", dark=INK, light="#FFFFFF", quiet=4):
    q = segno.make(url, error="m", micro=False)
    m = [list(r) for r in q.matrix]
    n = len(m)
    d = []
    for yy, row in enumerate(m):
        xx = 0
        while xx < n:
            if row[xx]:
                s = xx
                while xx < n and row[xx]:
                    xx += 1
                d.append(f"M{s+quiet} {yy+quiet}h{xx-s}v1h-{xx-s}z")
            else:
                xx += 1
    tot = n + 2 * quiet
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 {tot} {tot}" shape-rendering="crispEdges" '
            f'role="img" aria-label="Código QR a WhatsApp 966 378 988"><rect width="{tot}" height="{tot}" fill="{light}"/>'
            f'<path d="{"".join(d)}" fill="{dark}"/></svg>')

# ---------------------------------------------------------------- Code 128 real
def barcode(x, y, w, h, code, label=True, fs=40, color=INK):
    b = pybarcode.get("code128", code)
    mods = b.build()[0]
    n = len(mods)
    mw = w / n
    d = []
    i = 0
    while i < n:
        if mods[i] == "1":
            s = i
            while i < n and mods[i] == "1":
                i += 1
            d.append(f"M{x + s*mw:.2f} {y}h{(i-s)*mw:.2f}v{h}h{-(i-s)*mw:.2f}z")
        else:
            i += 1
    out = f'<path d="{"".join(d)}" fill="{color}"/>'
    if label:
        out += f'<text x="{x + w/2}" y="{y + h + fs*1.05}" text-anchor="middle" class="mono" font-weight="700" font-size="{fs}" letter-spacing="{fs*0.12:.1f}" fill="{color}">{code}</text>'
    return out

# ---------------------------------------------------------------- cinta de embalaje
def zig_ends(L, w, tooth=9):
    n = max(3, int(w // 13))
    step = w / n
    top = -w / 2
    pts = [f"M0 {top}", f"L{L} {top}"]
    for k in range(n):
        y1 = top + step * (k + .5); y2 = top + step * (k + 1)
        pts.append(f"L{L + (tooth if k % 2 == 0 else -tooth*.4)} {y1:.1f}")
        pts.append(f"L{L} {y2:.1f}")
    pts.append(f"L0 {w/2}")
    for k in range(n):
        y1 = w / 2 - step * (k + .5); y2 = w / 2 - step * (k + 1)
        pts.append(f"L{-(tooth if k % 2 == 0 else -tooth*.4)} {y1:.1f}")
        pts.append(f"L0 {y2:.1f}")
    return " ".join(pts) + " Z"

def tape(x, y, L, w, angle, text="IMPORTACIONES CHINA AJI · ", fill=RED, fs=None, op=.9,
         tcolor="#FFFFFF", tclass="tape-t", shadow=True, wrinkles=True, offset=0):
    """Cinta adhesiva impresa, en coordenadas locales horizontales. (x,y) = inicio, centro del ancho."""
    fs = fs or w * .44
    cid = uid("tc")
    path = zig_ends(L, w)
    rep = int(L / (len(text) * fs * .55)) + 3
    txt = esc(text * rep)
    wr = ""
    if wrinkles:
        for k, px in enumerate(range(int(L * .13), int(L), int(max(L / 7, 60)))):
            dx = (k % 3 - 1) * w * .35
            wr += (f'<path d="M{px} {-w/2} q{dx*.3:.1f} {w*.5:.1f} {dx:.1f} {w}" stroke="#fff" stroke-opacity=".28" stroke-width="{w*.035:.1f}" fill="none"/>'
                   f'<path d="M{px+w*.05:.1f} {-w/2} q{dx*.3:.1f} {w*.5:.1f} {dx:.1f} {w}" stroke="#000" stroke-opacity=".14" stroke-width="{w*.03:.1f}" fill="none"/>')
    sh = f'<path d="{path}" transform="translate({w*.06:.1f},{w*.09:.1f})" fill="#000" opacity=".22" filter="url(#f-soft)"/>' if shadow else ""
    return (f'<g transform="translate({x},{y}) rotate({angle})">{sh}'
            f'<clipPath id="{cid}"><path d="{path}"/></clipPath>'
            f'<path d="{path}" fill="{fill}" fill-opacity="{op}"/>'
            f'<g clip-path="url(#{cid})">'
            f'<text x="{-offset}" y="{fs*.36:.1f}" class="{tclass}" font-size="{fs:.1f}" fill="{tcolor}" fill-opacity=".95">{txt}</text>'
            f'<rect x="-20" y="{-w/2}" width="{L+40}" height="{w}" fill="url(#g-gloss)"/>{wr}'
            f'<rect x="-20" y="{-w/2}" width="{L+40}" height="{w*.07:.1f}" fill="#fff" opacity=".35"/>'
            f'</g></g>')

def clear_tape(x, y, L, w, angle):
    path = zig_ends(L, w, 6)
    return (f'<g transform="translate({x},{y}) rotate({angle})"><path d="{path}" fill="#F4F1E8" fill-opacity=".42" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>'
            f'<rect x="0" y="{-w/2}" width="{L}" height="{w*.3:.1f}" fill="#fff" opacity=".25"/></g>')

# ---------------------------------------------------------------- superficies
def kraft(x, y, w, h, rx=0, grad="g-kraft", extra="", fiber=True):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#{grad})" {extra}/>'
    if fiber:
        r += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="#000" filter="url(#f-fiber)"/>'
    return r

def kraft_path(d, grad="g-kraft", fiber=True):
    r = f'<path d="{d}" fill="url(#{grad})"/>'
    if fiber:
        r += f'<path d="{d}" fill="#000" filter="url(#f-fiber)"/>'
    return r

def table(w, h):
    return (f'<rect width="{w}" height="{h}" fill="#4A4540"/>'
            f'<rect width="{w}" height="{h}" fill="#000" filter="url(#f-concrete)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#g-light)"/>')

# ---------------------------------------------------------------- sello de goma
def stamp(cx, cy, w, h, angle, text="POR TALENTO", fs=None, sub=None):
    fs = fs or h * .52
    sub_t = ""
    if sub:
        sub_t = f'<text x="0" y="{-h*.24:.1f}" text-anchor="middle" class="sans" font-weight="700" font-size="{h*.16:.1f}" letter-spacing="{h*.03:.1f}" fill="{RED}">{sub}</text>'
        ty = h * .27
    else:
        ty = fs * .36
    return (f'<g transform="translate({cx},{cy}) rotate({angle})" style="mix-blend-mode:multiply">'
            f'<g filter="url(#f-ink)">'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{h*.08:.1f}" fill="none" stroke="{RED}" stroke-width="{h*.075:.1f}"/>'
            f'<rect x="{-w/2 + h*.11:.1f}" y="{-h/2 + h*.11:.1f}" width="{w - h*.22:.1f}" height="{h*.78:.1f}" rx="{h*.04:.1f}" fill="none" stroke="{RED}" stroke-width="{h*.03:.1f}"/>'
            f'{sub_t}<text x="0" y="{ty:.1f}" text-anchor="middle" class="st" font-size="{fs:.1f}" fill="{RED}" textLength="{w*.84:.1f}" lengthAdjust="spacingAndGlyphs">{text}</text>'
            f'</g></g>')

# ---------------------------------------------------------------- chips
def validar(x, y, fs=40, text="VALIDAR", anchor="start"):
    wch = len(text) * fs * .6 + fs * .9
    xx = x if anchor == "start" else x - wch
    return (f'<g><rect x="{xx:.1f}" y="{y - fs*.95:.1f}" width="{wch:.1f}" height="{fs*1.32:.1f}" rx="{fs*.2:.1f}" fill="#FFFFFF" stroke="{INK}" stroke-width="{fs*.06:.1f}" stroke-dasharray="{fs*.22:.1f} {fs*.14:.1f}"/>'
            f'<text x="{xx + fs*.45:.1f}" y="{y:.1f}" class="mono" font-weight="700" font-size="{fs}" fill="{INK}">{text}</text></g>')

def por_confirmar(x, y, fs=40, anchor="start"):
    """Marca discreta (v4) para frases a confirmar: pastilla gris cálido, borde punteado, sin rojo."""
    t = "por confirmar"
    f = fs * .58
    wch = len(t) * f * .56 + f * 1.3
    xx = x if anchor == "start" else x - wch
    return (f'<g class="pc-svg"><rect x="{xx:.1f}" y="{y - f*1.05:.1f}" width="{wch:.1f}" height="{f*1.45:.1f}" rx="{f*.72:.1f}" fill="#F3EEE6" stroke="#9C8F84" stroke-width="{max(1.2, f*.06):.1f}" stroke-dasharray="{f*.12:.1f} {f*.14:.1f}"/>'
            f'<text x="{xx + f*.65:.1f}" y="{y - f*.05:.1f}" class="sans" font-weight="600" font-size="{f:.1f}" fill="#6B5F55">{t}</text></g>')

DETALLE = "Te damos todos los detalles en la entrevista."

def mono_w(text, fs):
    return len(text) * fs * .6

# ---------------------------------------------------------------- logo propuesta (wordmark, dirección b)
def logo(x, y, w, tag=True, inv=False, tagfs=None):
    h = w * 84 / 117
    style = ' style="--lg-ink:#fff;--lg-chili:#fff;--lg-cal:#fff;--lg-top:#fff;--lg-gap:#D62828"' if inv else ""
    t = ""
    if tag:
        tagfs = tagfs or w * .2
        tc = "#fff" if inv else INK
        t = (f'<g transform="translate({x + w + tagfs*.5:.1f},{y + h*.5:.1f})"><rect x="0" y="{-tagfs*.85:.1f}" width="{tagfs*5.4:.1f}" height="{tagfs*1.5:.1f}" rx="{tagfs*.75:.1f}" fill="none" stroke="{tc}" stroke-width="{tagfs*.07:.1f}" stroke-dasharray="{tagfs*.25:.1f} {tagfs*.15:.1f}"/>'
             f'<text x="{tagfs*2.7:.1f}" y="{tagfs*.18:.1f}" text-anchor="middle" class="sans" font-weight="700" font-size="{tagfs}" fill="{tc}" letter-spacing="{tagfs*.04:.1f}">Logo propuesta</text></g>')
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="0 -15 117 84"{style}><use href="#lg-word"/></svg>{t}'

# ---------------------------------------------------------------- etiqueta de despacho
def ship_label(x, y, W, rows, angle=0, head="ETIQUETA DE DESPACHO", code="AJI-FB", fs=40, peel=True, logo_in=True):
    """rows: lista de dicts. Devuelve (svg, alto)."""
    pad = fs * .7
    hb = fs * 1.9
    cy = hb + pad * .4
    body = []
    rule = lambda yy: f'<line x1="{pad}" x2="{W-pad}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{INK}" stroke-width="{fs*.06:.1f}"/>'
    for r in rows:
        k = r.get("k", "field")
        if k == "field":
            cy += fs * 1.25
            body.append(f'<text x="{pad}" y="{cy:.1f}" class="sans lbl" font-size="{fs*.95:.1f}">{r["name"]}</text>')
            vfs = r.get("vfs", fs)
            for i, line in enumerate(r["val"] if isinstance(r["val"], list) else [r["val"]]):
                cy += vfs * 1.18
                body.append(f'<text x="{pad}" y="{cy:.1f}" class="{r.get("cls","mono")}" font-weight="{r.get("fw",700)}" font-size="{vfs}" fill="{r.get("color",INK)}">{line}</text>')
            if r.get("validar"):
                lastw = mono_w(re_strip(line), vfs) if r.get("cls", "mono") == "mono" else r.get("vw", 300)
                body.append(validar(pad + lastw + fs * .5, cy, fs))
            cy += fs * .55
            body.append(rule(cy))
        elif k == "inline":
            vfs = r.get("vfs", fs)
            cy += max(fs, vfs) * 1.25
            body.append(f'<text x="{pad}" y="{cy:.1f}" class="sans lbl" font-size="{fs*.95:.1f}">{r["name"]}</text>')
            vx = r.get("vx", pad + len(r["name"]) * fs * .62 + fs * .5)
            body.append(f'<text x="{vx:.1f}" y="{cy:.1f}" class="{r.get("cls","sans")}" font-weight="{r.get("fw",700)}" font-size="{vfs}" fill="{r.get("color",INK)}">{r["val"]}</text>')
            if r.get("validar"):
                body.append(validar(vx + mono_w(re_strip(r["val"]), vfs) + fs * .4, cy, fs))
            for extra in r.get("more", []):
                cy += vfs * 1.2
                body.append(f'<text x="{vx:.1f}" y="{cy:.1f}" class="{extra.get("cls","mono")}" font-weight="700" font-size="{vfs}" fill="{INK}">{extra["t"]}</text>')
                if extra.get("validar"):
                    body.append(validar(vx + mono_w(re_strip(extra["t"]), vfs) + fs * .4, cy, fs))
            cy += fs * .55
            body.append(rule(cy))
        elif k == "wabar":
            cy += fs * .5
            bh = fs * 2.8
            ww = (W - 2 * pad) * r.get("frac", .6)
            body.append(f'<rect x="{pad}" y="{cy:.1f}" width="{ww:.1f}" height="{bh:.1f}" rx="{fs*.3:.1f}" fill="{RED}"/>')
            body.append(f'<use href="#i-chat" x="{pad + fs*.35:.1f}" y="{cy + bh*.24:.1f}" width="{bh*.52:.1f}" height="{bh*.52:.1f}" style="color:#fff"/>')
            tx = pad + fs * .55 + bh * .52 + fs * .2
            body.append(f'<text x="{tx:.1f}" y="{cy + bh*.4:.1f}" class="sans" font-weight="700" font-size="{fs*.95:.1f}" fill="#fff">{r.get("pre","WhatsApp")}</text>')
            nfs = min(fs * 1.35, (pad + ww - tx - fs*.3) / (11 * .6))
            body.append(f'<text x="{tx:.1f}" y="{cy + bh*.84:.1f}" class="mono" font-weight="700" font-size="{nfs:.1f}" fill="#fff">966 378 988</text>')
            bx = pad + ww + fs * .6
            bw = W - pad - bx
            body.append(barcode(bx, cy, bw, bh - fs * 1.15, code, fs=fs * .92))
            cy += bh
        elif k == "big":
            cy += fs * .2
            bfs = r.get("bfs", fs * 3.2)
            body.append(f'<text x="{pad}" y="{cy + fs*1.15:.1f}" class="sans lbl" font-size="{fs*.95:.1f}">{r["name"]}</text>')
            body.append(f'<text x="{W - pad}" y="{cy + bfs*.86:.1f}" text-anchor="end" class="st" font-size="{bfs:.1f}" fill="{RED}">{r["val"]}</text>')
            if r.get("bc"):
                bw = r.get("bcw", (W - 2*pad) * .5)
                bch = bfs * .98 - fs * 1.45 - fs * 1.3
                body.append(barcode(pad, cy + fs*1.5, bw, bch - fs*.1, code, fs=fs))
            if r.get("note"):
                body.append(f'<text x="{pad}" y="{cy + bfs*.8:.1f}" class="sans" font-weight="600" font-style="italic" font-size="{fs:.1f}" fill="{INK}">{r["note"]}</text>')
            cy += bfs * .98
            body.append(rule(cy))
        elif k == "pair":
            cy += fs * 1.25
            half = (W - 2 * pad) / 2
            body.append(f'<text x="{pad}" y="{cy:.1f}" class="sans lbl" font-size="{fs*.95:.1f}">{r["n1"]}</text>')
            body.append(f'<text x="{pad + half + fs*.4:.1f}" y="{cy:.1f}" class="sans lbl" font-size="{fs*.95:.1f}">{r["n2"]}</text>')
            cy += fs * 1.2
            body.append(f'<text x="{pad}" y="{cy:.1f}" class="mono" font-weight="700" font-size="{fs}" fill="{INK}">{r["v1"]}</text>')
            body.append(f'<text x="{pad + half + fs*.4:.1f}" y="{cy:.1f}" class="mono" font-weight="700" font-size="{fs}" fill="{INK}">{r["v2"]}</text>')
            if r.get("validar2"):
                body.append(validar(pad + half + fs * .8 + mono_w(r["v2"], fs), cy, fs))
            body.append(f'<line x1="{pad + half:.1f}" x2="{pad + half:.1f}" y1="{cy - fs*2.6:.1f}" y2="{cy + fs*.55:.1f}" stroke="{INK}" stroke-width="{fs*.06:.1f}"/>')
            cy += fs * .55
            body.append(rule(cy))
        elif k == "wa":
            cy += fs * .5
            bh = fs * 3.1
            bw_ = W - 2 * pad - (fs * 1.2 if peel else 0)
            body.append(f'<rect x="{pad}" y="{cy:.1f}" width="{bw_:.1f}" height="{bh:.1f}" rx="{fs*.3:.1f}" fill="{RED}"/>')
            body.append(f'<use href="#i-chat" x="{pad + fs*.4:.1f}" y="{cy + bh*.22:.1f}" width="{bh*.56:.1f}" height="{bh*.56:.1f}" style="color:#fff"/>')
            tx = pad + fs * .7 + bh * .56
            body.append(f'<text x="{tx:.1f}" y="{cy + bh*.37:.1f}" class="sans" font-weight="700" font-size="{fs*.95:.1f}" fill="#fff">{r.get("pre","Haz tu pedido… de trabajo:")}</text>')
            avail = pad + bw_ - tx - fs * .3
            nfs = min(fs * 1.3, (avail - fs * 4.9) / 6.6)
            body.append(f'<text x="{tx:.1f}" y="{cy + bh*.84:.1f}" fill="#fff"><tspan class="sans" font-weight="700" font-size="{fs*.95:.1f}">WhatsApp </tspan><tspan class="mono" font-weight="700" font-size="{nfs:.1f}">966 378 988</tspan></text>')
            cy += bh
        elif k == "text":
            for line in r["lines"]:
                cy += r.get("fs", fs) * 1.22
                body.append(f'<text x="{r.get("x", pad)}" y="{cy:.1f}" class="{r.get("cls","sans")}" font-weight="{r.get("fw",700)}" font-size="{r.get("fs",fs)}" fill="{r.get("color",INK)}"{r.get("attr","")}>{line}</text>')
            cy += fs * .35
        elif k == "qr":
            cy += fs * .6
            qs = r["size"]
            body.append(qr_svg(pad, cy, qs))
            tx = pad + qs + fs * .6
            yy = cy + fs * 1.1
            for line in r["lines"]:
                body.append(f'<text x="{tx:.1f}" y="{yy:.1f}" class="{line[1]}" font-weight="700" font-size="{line[2]}" fill="{line[3] if len(line)>3 else INK}">{line[0]}</text>')
                yy += line[2] * 1.25
            cy += qs
        elif k == "barcode":
            cy += fs * .7
            bw = r.get("bw", W * .62)
            bh = r.get("bh", fs * 2.2)
            body.append(barcode(pad, cy, bw, bh, code, fs=fs * .95))
            body.append(f'<use href="#i-aji" x="{W - pad - fs*1.5:.1f}" y="{cy - fs*.2:.1f}" width="{fs*1.5:.1f}" height="{fs*3:.1f}"/>')
            cy += bh + fs * 1.4
        elif k == "space":
            cy += r.get("h", fs)
    H = cy + pad * 1.1
    # forma con esquina despegada
    c = fs * 1.6 if peel else 0
    rr = fs * .35
    shape = (f"M{rr} 0 H{W-rr} Q{W} 0 {W} {rr} V{H-c} L{W-c} {H} H{rr} Q0 {H} 0 {H-rr} V{rr} Q0 0 {rr} 0 Z")
    hid = uid("lb")
    head_svg = (f'<clipPath id="{hid}"><path d="{shape}"/></clipPath>'
                f'<g clip-path="url(#{hid})"><rect width="{W}" height="{hb:.1f}" fill="{INK}"/></g>'
                f'<text x="{pad}" y="{hb*.64:.1f}" class="sans" font-weight="700" font-size="{fs:.1f}" letter-spacing="{fs*.08:.1f}" fill="#fff">{head}</text>')
    if logo_in:
        pass
    peel_svg = ""
    if peel:
        peel_svg = (f'<path d="M{W-c} {H} L{W} {H-c} L{W-c*1.08:.1f} {H-c*1.08:.1f} Z" fill="url(#g-peel)"/>'
                    f'<path d="M{W-c} {H} L{W-c*1.08:.1f} {H-c*1.08:.1f} L{W} {H-c}" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="2"/>')
    svg = (f'<g transform="translate({x},{y}) rotate({angle})">'
           f'<path d="{shape}" fill="#000" opacity=".35" transform="translate({fs*.25:.1f},{fs*.4:.1f})" filter="url(#f-soft)"/>'
           f'<path d="{shape}" fill="url(#g-label)"/>{head_svg}{"".join(body)}{peel_svg}</g>')
    return svg, H

def re_strip(s):
    import re
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")

# ---------------------------------------------------------------- ticket térmico
def ticket(x, y, W, lines, angle=0, fs=40, curl=True):
    pad = fs * .8
    cy = pad * 1.1
    body = []
    for ln in lines:
        if ln == "---":
            cy += fs * .7
            body.append(f'<line x1="{pad}" x2="{W-pad}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="#3A3A3A" stroke-width="{fs*.06:.1f}" stroke-dasharray="{fs*.25:.1f} {fs*.18:.1f}"/>')
            cy += fs * .3
            continue
        if isinstance(ln, str):
            ln = {"t": ln}
        lfs = ln.get("fs", fs)
        cy += lfs * 1.3
        anchor = ln.get("a", "start")
        xx = pad if anchor == "start" else (W / 2 if anchor == "middle" else W - pad)
        body.append(f'<text x="{xx:.1f}" y="{cy:.1f}" text-anchor="{anchor}" class="{ln.get("cls","mono")}" font-weight="{ln.get("fw",600)}" font-size="{lfs}" fill="{ln.get("c","#2B2B2B")}">{ln["t"]}</text>')
        if ln.get("validar"):
            body.append(validar(xx + mono_w(re_strip(ln["t"]), lfs) + fs * .4, cy, max(fs * .9, 41)))
    H = cy + pad * 1.2
    tooth = fs * .45
    n = int(W / tooth)
    tw = W / n
    top = "".join(f"L{(i+.5)*tw:.1f} {-tooth*.55:.1f} L{(i+1)*tw:.1f} 0 " for i in range(n))
    bot = "".join(f"L{W-(i+.5)*tw:.1f} {H+tooth*.55:.1f} L{W-(i+1)*tw:.1f} {H} " for i in range(n))
    d = f"M0 0 {top} L{W} {H} {bot} Z"
    return (f'<g transform="translate({x},{y}) rotate({angle})">'
            f'<path d="{d}" fill="#000" opacity=".3" transform="translate({fs*.3:.1f},{fs*.45:.1f})" filter="url(#f-soft)"/>'
            f'<path d="{d}" fill="url(#g-thermal)"/>{"".join(body)}</g>'), H

# ---------------------------------------------------------------- caja 3D (concepto B)
def box3d(x, y, w, h, d, word=None, fs=60, tape_on=True, open_top=False, shade=0):
    dy = d * .55
    top = f"M{x} {y} L{x+d} {y-dy} L{x+w+d} {y-dy} L{x+w} {y} Z"
    side = f"M{x+w} {y} L{x+w+d} {y-dy} L{x+w+d} {y+h-dy} L{x+w} {y+h} Z"
    f1 = ["#D8B583", "#CFA872", "#C79E66"][shade]
    out = (f'<path d="{side}" fill="#A87B47"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f1}"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#g-boxface)"/>')
    if open_top:
        out += (f'<path d="M{x} {y} L{x+d} {y-dy} L{x+w+d} {y-dy} L{x+w} {y} Z" fill="#6E4C28"/>'
                f'<path d="M{x} {y} L{x-w*.12:.1f} {y-h*.42:.1f} L{x+d*.4:.1f} {y-dy-h*.38:.1f} L{x+d} {y-dy} Z" fill="#D9B887"/>'
                f'<path d="M{x+w} {y} L{x+w+w*.14:.1f} {y-h*.36:.1f} L{x+w+d+w*.1:.1f} {y-dy-h*.32:.1f} L{x+w+d} {y-dy} Z" fill="#B58A55"/>')
    else:
        out += f'<path d="{top}" fill="#E4C597"/>'
        if tape_on:
            out += f'<path d="M{x+w*.45} {y} L{x+w*.45+d} {y-dy} L{x+w*.55+d} {y-dy} L{x+w*.55} {y} Z" fill="{RED}" fill-opacity=".92"/>'
    if tape_on and not open_top:
        out += f'<rect x="{x+w*.45}" y="{y}" width="{w*.1}" height="{h*.32}" fill="{RED}" fill-opacity=".92"/><path d="M{x+w*.45} {y+h*.32} l{w*.025} {h*.03} l{w*.025} -{h*.03} l{w*.025} {h*.03} l{w*.025} -{h*.03}" fill="{RED}"/>'
    if word:
        out += f'<text x="{x+w/2}" y="{y+h*.72:.1f}" text-anchor="middle" class="nun" font-size="{fs}" fill="{INK}" textLength="{min(w*.86, len(word)*fs*.62):.1f}" lengthAdjust="spacingAndGlyphs">{word}</text>'
    out += f'<path d="M{x} {y+h} H{x+w} L{x+w+d} {y+h-dy}" stroke="#7A5530" stroke-width="3" fill="none" opacity=".5"/>'
    return out

# ---------------------------------------------------------------- personas
def person(kind, x=0, y=0, s=1.0):
    P = PEOPLE[kind]
    return f'<g transform="translate({x},{y}) scale({s})"><use href="#p-{kind}"/></g>'

def _arm(path_sleeve, path_fore, hand, shirt, skin, glove, sw=24, fw=17):
    return (f'<path d="{path_sleeve}" stroke="{shirt}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
            f'<path d="{path_fore}" stroke="{skin}" stroke-width="{fw}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<circle cx="{hand[0]}" cy="{hand[1]}" r="11" fill="{glove or skin}"/>'
            + (f'<path d="M{hand[0]-9} {hand[1]-3} h18" stroke="#000" stroke-opacity=".18" stroke-width="3"/>' if glove else ""))

def person_symbol(kind):
    P = PEOPLE[kind]
    sk, sh, hair = P["skin"], P["shade"], P["hair"]
    shirt, pants, vest, glove, shoes = P["shirt"], P["pants"], P.get("vest"), P.get("glove"), P.get("shoes", "#2A2A2E")
    vw = P.get("vw", 200)
    parts = [f'<ellipse cx="100" cy="384" rx="62" ry="9" fill="#000" opacity=".2"/>']
    # piernas
    parts.append(f'<rect x="74" y="236" width="24" height="136" rx="9" fill="{pants}"/><rect x="102" y="236" width="24" height="136" rx="9" fill="{pants}"/>')
    parts.append(f'<path d="M98 240 V372" stroke="#000" stroke-opacity=".18" stroke-width="3"/>')
    # botas de seguridad / zapatos
    if P.get("boots", True):
        parts.append(f'<path d="M60 372 q0 -12 14 -12 h26 v20 h-40z" fill="{shoes}"/><path d="M140 372 q0 -12 -14 -12 h-26 v20 h40z" fill="{shoes}"/>'
                     f'<rect x="58" y="378" width="44" height="6" rx="3" fill="#111"/><rect x="98" y="378" width="44" height="6" rx="3" fill="#111"/>'
                     f'<path d="M62 370 q2 -8 12 -9" stroke="#E8B23A" stroke-width="4" fill="none"/><path d="M138 370 q-2 -8 -12 -9" stroke="#E8B23A" stroke-width="4" fill="none"/>')
    else:
        parts.append(f'<path d="M64 374 q0 -10 12 -10 h24 v14 h-36z" fill="{shoes}"/><path d="M136 374 q0 -10 -12 -10 h-24 v14 h36z" fill="{shoes}"/>')
    # brazo trasero (izquierdo) según pose
    pose = P["pose"]
    arms_back, arms_front, prop_back, prop_front = "", "", "", ""
    if pose == "box":
        arms_back = _arm("M66 150 L56 196", "M56 196 L66 222", (66, 222), shirt, sk, glove) + _arm("M134 150 L144 196", "M144 196 L134 222", (134, 222), shirt, sk, glove)
        prop_front = (f'<rect x="56" y="176" width="88" height="64" rx="3" fill="#C99A62"/><rect x="56" y="176" width="88" height="64" rx="3" fill="url(#g-boxface)"/>'
                      f'<rect x="95" y="176" width="10" height="64" fill="{RED}" opacity=".92"/><rect x="62" y="206" width="26" height="18" rx="2" fill="#FBF6EC"/>'
                      f'<path d="M65 212 h18 M65 218 h12" stroke="{INK}" stroke-width="2"/>'
                      f'<circle cx="60" cy="214" r="11" fill="{glove or sk}"/><circle cx="140" cy="214" r="11" fill="{glove or sk}"/>')
    elif pose == "tablet":
        arms_back = _arm("M66 150 L60 200", "M60 200 L62 240", (62, 242), shirt, sk, glove)
        prop_front = (f'<g transform="rotate(-8 120 186)"><rect x="98" y="160" width="48" height="62" rx="6" fill="#2A2D33"/><rect x="103" y="166" width="38" height="50" rx="2" fill="#DCEBF3"/>'
                      f'<path d="M108 176 h26 M108 184 h20 M108 192 h26 M108 200 h14" stroke="#5A6B78" stroke-width="3"/></g>'
                      + _arm("M134 150 L148 194", "M148 194 L126 202", (124, 202), shirt, sk, glove))
    elif pose == "bag":
        arms_back = _arm("M66 150 L60 200", "M60 200 L62 240", (62, 242), shirt, sk, glove)
        prop_front = (_arm("M134 150 L158 184", "M158 184 L182 194", (184, 194), shirt, sk, glove) +
                      f'<path d="M176 204 q8 -18 16 0" stroke="#7A5530" stroke-width="3" fill="none"/><path d="M168 204 h40 l-4 52 h-32z" fill="#C99A62"/><path d="M168 204 h40 l-4 52 h-32z" fill="url(#g-boxface)"/>'
                      f'<use href="#i-aji" x="180" y="214" width="14" height="28"/>')
    elif pose == "jack":
        arms_back = _arm("M66 150 L60 200", "M60 200 L62 240", (62, 242), shirt, sk, glove)
        prop_back = (f'<path d="M168 222 L214 330" stroke="#2A2D33" stroke-width="9" stroke-linecap="round"/><path d="M156 214 h26" stroke="#2A2D33" stroke-width="10" stroke-linecap="round"/>'
                     f'<rect x="204" y="318" width="30" height="48" rx="5" fill="{RED}"/><rect x="204" y="350" width="138" height="14" rx="3" fill="#5A5F66"/>'
                     f'<rect x="234" y="300" width="100" height="50" fill="#C99A62"/><rect x="234" y="300" width="100" height="50" fill="url(#g-boxface)"/><rect x="278" y="300" width="10" height="50" fill="{RED}" opacity=".9"/>'
                     f'<circle cx="222" cy="372" r="11" fill="#1E1E22"/><circle cx="330" cy="372" r="8" fill="#1E1E22"/>')
        prop_front = _arm("M134 150 L148 196", "M148 196 L166 216", (166, 216), shirt, sk, glove)
    elif pose == "phone":
        arms_back = _arm("M66 150 L60 200", "M60 200 L64 236", (64, 238), shirt, sk, glove) + f'<rect x="44" y="232" width="34" height="44" rx="3" fill="{RED}"/><path d="M50 244 h22 M50 252 h22 M50 260 h16" stroke="#fff" stroke-width="2.5"/>'
        prop_front = (f'<rect x="112" y="154" width="22" height="38" rx="4" fill="#1E1E22"/><rect x="115" y="158" width="16" height="28" rx="2" fill="#9FD3B5"/>'
                      + _arm("M134 150 L150 194", "M150 194 L130 182", (128, 182), shirt, sk, glove))
    parts.append(arms_back + prop_back)
    # torso
    parts.append(f'<path d="M62 142 Q100 128 138 142 L134 246 Q100 254 66 246 Z" fill="{shirt}"/>')
    if P.get("polo_logo"):
        parts.append(f'<path d="M88 134 L100 152 L112 134" fill="none" stroke="#fff" stroke-width="4"/><g transform="translate(112 164)"><use href="#lg-fav-word" width="18" height="18"/></g>')
    if P.get("lanyard"):
        parts.append(f'<path d="M86 136 L100 182 L114 136" fill="none" stroke="{RED}" stroke-width="5"/><rect x="90" y="180" width="20" height="26" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    if vest:
        parts.append(f'<path d="M63 143 Q78 135 90 134 L91 248 Q78 248 67 244 Z" fill="{vest}"/><path d="M137 143 Q122 135 110 134 L109 248 Q122 248 133 244 Z" fill="{vest}"/>'
                     f'<rect x="64" y="196" width="27" height="11" fill="#E4E8EB" stroke="#9AA3AA" stroke-width="1.5"/><rect x="109" y="196" width="27" height="11" fill="#E4E8EB" stroke="#9AA3AA" stroke-width="1.5"/>'
                     f'<rect x="65" y="222" width="26" height="11" fill="#E4E8EB" stroke="#9AA3AA" stroke-width="1.5"/><rect x="109" y="222" width="26" height="11" fill="#E4E8EB" stroke="#9AA3AA" stroke-width="1.5"/>'
                     f'<rect x="113" y="160" width="16" height="10" rx="2" fill="#fff" opacity=".85"/>')
    # cuello y cabeza
    parts.append(f'<rect x="90" y="116" width="20" height="24" rx="6" fill="{sh}"/>')
    parts.append(P.get("hair_back", ""))
    parts.append(f'<ellipse cx="70" cy="96" rx="6" ry="9" fill="{sh}"/><ellipse cx="130" cy="96" rx="6" ry="9" fill="{sh}"/>')
    parts.append(f'<ellipse cx="100" cy="90" rx="30" ry="34" fill="{sk}"/>')
    parts.append(P.get("ear_extra", ""))
    # cara
    br = P.get("brow", "#2A1D17")
    parts.append(f'<ellipse cx="89" cy="94" rx="3.4" ry="4.2" fill="{INK}"/><ellipse cx="111" cy="94" rx="3.4" ry="4.2" fill="{INK}"/>'
                 f'<circle cx="90.2" cy="92.6" r="1.1" fill="#fff"/><circle cx="112.2" cy="92.6" r="1.1" fill="#fff"/>'
                 f'<path d="{P.get("brows","M82 84 q7 -5 13 -1 M105 83 q6 -4 13 1")}" stroke="{br}" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
                 f'<path d="M100 97 q-4 8 1 10" stroke="{sh}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
                 f'<path d="{P.get("mouth","M91 111 q9 7 18 0")}" stroke="#6E2B26" stroke-width="2.8" stroke-linecap="round" fill="{P.get("mouth_fill","none")}"/>'
                 f'<circle cx="82" cy="106" r="5" fill="#E0786B" opacity=".22"/><circle cx="118" cy="106" r="5" fill="#E0786B" opacity=".22"/>')
    parts.append(P.get("face_extra", ""))
    parts.append(P["hair"])
    parts.append(arms_front + prop_front)
    return f'<symbol id="p-{kind}" viewBox="0 0 {vw} 400" overflow="visible">{"".join(parts)}</symbol>'

PEOPLE = {
    # Auxiliar de almacén: mujer, piel oscura, moño afro, chaleco naranja, guantes, botas, carga cerca del cuerpo
    "aux1": dict(skin="#6B4226", shade="#56331C", shirt="#1F4E5F", pants="#2B3442", vest="#F26B1D", glove="#3A6EA5", pose="box",
                 hair_back='<circle cx="100" cy="50" r="22" fill="#1A1210"/>',
                 hair='<path d="M70 94 Q66 58 100 56 Q134 58 130 94 Q126 72 104 70 Q86 70 78 78 Q72 84 70 94Z" fill="#1A1210"/><circle cx="68" cy="108" r="3" fill="#E8B23A"/><circle cx="132" cy="108" r="3" fill="#E8B23A"/>',
                 brow="#1A1210", mouth="M90 110 q10 9 20 0 Z", mouth_fill="#fff"),
    # Auxiliar de almacén: hombre joven, piel clara, transpaleta
    "aux2": dict(skin="#F1CBA4", shade="#D9A97E", shirt="#59636E", pants="#2B3442", vest="#F26B1D", glove="#E8B23A", pose="jack", vw=350,
                 hair='<path d="M70 86 Q68 54 98 52 Q118 50 126 60 L134 56 L128 66 Q132 74 130 86 Q124 72 112 70 L106 62 L102 70 Q84 68 76 76 Z" fill="#3B2A20"/>',
                 brow="#3B2A20", brows="M82 85 q7 -3 13 0 M105 85 q6 -3 13 0", mouth="M93 111 q7 5 14 -1"),
    # Encargado de almacén: hombre mayor, canas, lentes, bigote, chaleco amarillo, tablet
    "enc": dict(skin="#C68A5E", shade="#A8714A", shirt="#DCE6EE", pants="#6E6250", vest="#C9DA3A", glove="#6F7780", pose="tablet",
                hair='<path d="M70 92 Q68 72 76 66 Q72 80 74 92Z M130 92 Q132 72 124 66 Q128 80 126 92Z" fill="#C9C6C0"/><path d="M78 66 Q100 54 122 66 Q100 60 78 66Z" fill="#C9C6C0"/>',
                face_extra='<rect x="79" y="86" width="18" height="15" rx="5" fill="none" stroke="#231F1C" stroke-width="2.6"/><rect x="103" y="86" width="18" height="15" rx="5" fill="none" stroke="#231F1C" stroke-width="2.6"/><path d="M97 92 h6" stroke="#231F1C" stroke-width="2.6"/><path d="M88 106 q12 -6 24 0 q-12 4 -24 0Z" fill="#D8D5CF"/>',
                brow="#BDBAB4", brows="M81 82 q8 -3 15 0 M104 82 q8 -3 15 0", mouth="M93 113 q7 4 14 0"),
    # Asesor de ventas mayorista: hombre, piel marrón oscura, barba, lanyard, celular y libreta de pedidos
    "ven": dict(skin="#8A5A3B", shade="#704529", shirt="#F4F1EA", pants="#2F3A4A", pose="phone", lanyard=True, boots=False, shoes="#4A3426",
                hair='<path d="M70 86 Q70 54 100 54 Q130 54 130 86 Q128 66 100 64 Q72 66 70 86Z" fill="#141010"/><path d="M71 92 Q72 124 100 126 Q128 124 129 92 Q124 108 116 112 Q100 104 84 112 Q76 108 71 92Z" fill="#141010"/>',
                brow="#141010", mouth="M92 113 q8 5 16 0", face_extra=""),
    # Vendedora de mostrador: mujer, piel trigueña, cola de caballo, polo rojo AJI
    "mos": dict(skin="#B47A4E", shade="#965F38", shirt=RED, pants="#24262B", pose="bag", polo_logo=True, boots=False, vw=220, shoes="#24262B",
                hair_back='<path d="M126 72 Q150 90 140 138 Q134 150 128 142 Q138 110 122 84Z" fill="#15110F"/>',
                hair='<path d="M69 96 Q64 54 100 54 Q134 54 131 92 Q120 70 98 70 Q88 78 72 80 Z" fill="#15110F"/><path d="M84 66 Q96 76 116 70" stroke="#2C2420" stroke-width="2" fill="none"/>',
                brow="#15110F", mouth="M90 110 q10 9 20 0 Z", mouth_fill="#fff"),
}

PEOPLE_INFO = {
    "aux1": ("Auxiliar de almacén", "Chaleco de alta visibilidad, guantes, zapatos de seguridad; carga pegada al cuerpo."),
    "aux2": ("Auxiliar de almacén", "Transpaleta manual: empuja con los brazos, espalda recta, guantes y zapatos de seguridad."),
    "enc": ("Encargado(a) de almacén", "Tablet de inventario, chaleco y guantes; lidera al equipo."),
    "ven": ("Asesor(a) de ventas mayorista", "Libreta de pedidos y celular: atiende a negocios que compran por cajón y docena."),
    "mos": ("Vendedor(a) de mostrador", "Polo de marca; entrega una compra por unidad."),
}

# ---------------------------------------------------------------- mano (A y B)
def hand(x, y, s, angle, skin="#B47A4E", sleeve="#1F4E5F", glove=None):
    c = glove or skin
    return (f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">'
            f'<rect x="-150" y="-34" width="150" height="68" rx="10" fill="{sleeve}"/>'
            f'<rect x="-10" y="-38" width="22" height="76" rx="8" fill="#fff" opacity=".18"/>'
            f'<path d="M0 -30 Q40 -40 70 -32 L70 32 Q40 40 0 30 Z" fill="{c}"/>'
            f'<rect x="62" y="-34" width="62" height="17" rx="8.5" fill="{c}"/><rect x="66" y="-15" width="70" height="17" rx="8.5" fill="{c}"/>'
            f'<rect x="64" y="4" width="64" height="17" rx="8.5" fill="{c}"/><rect x="60" y="22" width="50" height="15" rx="7.5" fill="{c}"/>'
            f'<path d="M24 -30 Q44 -62 70 -58 Q78 -56 72 -48 Q54 -44 46 -26 Z" fill="{c}"/>'
            f'<path d="M70 -17 h40 M74 2 h48 M70 21 h40" stroke="#000" stroke-opacity=".14" stroke-width="2.5"/></g>')
