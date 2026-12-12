# -*- coding: utf-8 -*-
from parts import *

def struck(x, y, words, fs, gap=1.05, color=INK):
    out = ""
    for i, w in enumerate(words):
        yy = y + i * fs * gap
        wl = len(w) * fs * .5
        out += f'<text x="{x}" y="{yy:.1f}" class="st" font-size="{fs}" fill="{color}" fill-opacity=".62">{w}</text>'
        out += (f'<path d="M{x - fs*.1:.1f} {yy - fs*.33:.1f} q{wl*.5:.1f} {-fs*.08:.1f} {wl + fs*.15:.1f} {fs*.05:.1f}" stroke="{RED}" stroke-width="{fs*.13:.1f}" '
                f'stroke-linecap="round" fill="none" filter="url(#f-marker)" opacity=".95"/>')
    return out

def box_top(x, y, w, h, seam="h", prints=True, fs=26, rx=10):
    """Caja kraft vista cenital: solapas, canto corrugado, impresiones de embalaje."""
    o = kraft(x, y, w, h, rx)
    # pared/canto (grosor del cartón)
    o += f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" rx="{rx*.6}" fill="none" stroke="#7B5630" stroke-opacity=".35" stroke-width="3"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#g-light2)"/>'
    if seam == "h":
        sy = y + h / 2
        o += (f'<rect x="{x+8}" y="{sy-3}" width="{w-16}" height="6" fill="#5A3D1E" opacity=".55"/>'
              f'<rect x="{x+8}" y="{sy-3}" width="{w-16}" height="6" fill="url(#p-flute)" opacity=".7"/>'
              f'<rect x="{x+8}" y="{sy+3}" width="{w-16}" height="3" fill="#fff" opacity=".22"/>'
              f'<rect x="{x+8}" y="{sy-8}" width="{w-16}" height="5" fill="#000" opacity=".08"/>')
    else:
        sx = x + w / 2
        o += (f'<rect x="{sx-3}" y="{y+8}" width="6" height="{h-16}" fill="#5A3D1E" opacity=".55"/>'
              f'<rect x="{sx+3}" y="{y+8}" width="3" height="{h-16}" fill="#fff" opacity=".22"/>')
    return o

def box_prints(x, y, fs=26, color=INK, stack=False):
    if stack:
        return (f'<g opacity=".8" style="color:{color}">'
                f'<use href="#i-up" x="{x}" y="{y}" width="{fs*1.3:.1f}" height="{fs*1.8:.1f}"/><use href="#i-up" x="{x+fs*1.5:.1f}" y="{y}" width="{fs*1.3:.1f}" height="{fs*1.8:.1f}"/>'
                f'<text x="{x+fs*3.4:.1f}" y="{y + fs*1.4:.1f}" class="sans" font-weight="700" font-size="{fs}" letter-spacing="{fs*.06:.1f}" fill="{color}">ESTE LADO ARRIBA</text>'
                f'<rect x="{x:.1f}" y="{y + fs*2.4:.1f}" width="{fs*2.6:.1f}" height="{fs*2.4:.1f}" fill="none" stroke="{color}" stroke-width="{fs*.12:.1f}"/>'
                f'<use href="#i-aji" x="{x + fs*.7:.1f}" y="{y + fs*2.55:.1f}" width="{fs*1.2:.1f}" height="{fs*2.1:.1f}" style="filter:grayscale(1) brightness(.3)"/>'
                f'<text x="{x+fs*3.4:.1f}" y="{y + fs*4:.1f}" class="sans" font-weight="700" font-size="{fs}" letter-spacing="{fs*.06:.1f}" fill="{color}">MANEJAR CON TALENTO</text></g>')
    """«ESTE LADO ARRIBA» + «MANEJAR CON TALENTO» impresos en la caja (tinta 1 color)."""
    return (f'<g opacity=".8" style="color:{color}">'
            f'<use href="#i-up" x="{x}" y="{y}" width="{fs*1.3:.1f}" height="{fs*1.8:.1f}"/><use href="#i-up" x="{x+fs*1.5:.1f}" y="{y}" width="{fs*1.3:.1f}" height="{fs*1.8:.1f}"/>'
            f'<text x="{x}" y="{y + fs*2.9:.1f}" class="sans" font-weight="700" font-size="{fs}" letter-spacing="{fs*.06:.1f}" fill="{color}">ESTE LADO ARRIBA</text>'
            f'<rect x="{x + fs*11:.1f}" y="{y - fs*.2:.1f}" width="{fs*2.2:.1f}" height="{fs*2.4:.1f}" fill="none" stroke="{color}" stroke-width="{fs*.12:.1f}"/>'
            f'<use href="#i-aji" x="{x + fs*11.5:.1f}" y="{y:.1f}" width="{fs*1.2:.1f}" height="{fs*2.1:.1f}" style="filter:grayscale(1) brightness(.3)"/>'
            f'<text x="{x + fs*11:.1f}" y="{y + fs*2.9:.1f}" class="sans" font-weight="700" font-size="{fs}" letter-spacing="{fs*.06:.1f}" fill="{color}">MANEJAR CON TALENTO</text>'
            f'</g>')

def tape_roll(cx, cy, r):
    return (f'<g filter="url(#f-sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g-gloss)" opacity=".7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.62:.1f}" fill="#C9A26E"/><circle cx="{cx}" cy="{cy}" r="{r*.5:.1f}" fill="#4A4540"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.85:.1f}" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="3"/></g>')

def cutter(x, y, w, angle):
    return f'<g transform="translate({x},{y}) rotate({angle})" filter="url(#f-sh)"><use href="#i-cutter" width="{w}" height="{w*.3:.1f}"/></g>'

# ======================================================================== HERO (portada, horizontal)
def hero():
    W, H = 1200, 860
    o = [f'<svg class="art" viewBox="0 0 {W} {H}" role="img" aria-label="Pieza estrella del concepto C: caja kraft vista desde arriba, cinta roja AJI en diagonal, etiqueta de despacho con DESTINO: TÚ, sueldo por encima del mercado, lunes a sábado, te damos todos los detalles en la entrevista, WhatsApp 966 378 988 y código AJI-FB; sello rojo POR TALENTO sobre POR CAJÓN y POR DOCENA tachados.">']
    o.append(table(W, H))
    o.append(tape_roll(1168, 40, 92))
    o.append(cutter(-30, 830, 300, -14))
    o.append('<g transform="rotate(-2.2 600 430)"><g filter="url(#f-sh)">')
    o.append(box_top(100, 64, 1000, 740))
    o.append('</g>')
    # titular rotulado (esténcil) sobre el cartón
    o.append(f'<text class="st" font-size="70" fill="{INK}" fill-opacity=".92"><tspan x="140" y="178">VENDEMOS</tspan><tspan x="140" y="248">POR CAJÓN Y</tspan><tspan x="140" y="318">POR DOCENA.</tspan></text>')
    o.append(f'<text x="142" y="430" class="st" font-size="44" fill="{INK}" fill-opacity=".85" letter-spacing="2">CONTRATAMOS</text>')
    o.append(struck(150, 488, ["POR CAJÓN", "POR DOCENA"], 54))
    o.append(stamp(300, 590, 370, 136, -8))
    o.append(box_prints(150, 682, 24, stack=True))
    # cinta diagonal (pasa por debajo de la etiqueta)
    o.append(tape(400, -60, 1250, 112, 47, fs=40))
    lab, lh = ship_label(500, 112, 570, [
        dict(k="inline", name="REMITE", val="Importaciones China AJI", vfs=30),
        dict(k="big", name="DESTINO", val="TÚ", bfs=150, bc=True),
        dict(k="inline", name="CONTENIDO", val="1 puesto en Ventas o Almacén", vfs=26),
        dict(k="inline", name="SUELDO", val="POR ENCIMA DEL MERCADO", cls="mono", vfs=29),
        dict(k="inline", name="DÍAS", val="LUNES A SÁBADO", cls="mono", vfs=29),
        dict(k="text", lines=["Te damos todos los detalles", "en la entrevista."], fs=27, fw=600, color="#4A4038"),
        dict(k="wa"),
    ], angle=2.2, fs=29, code="AJI-FB")
    o.append(lab)
    o.append(logo(140, 86 - 66 + 0, 0, tag=False) if False else "")
    o.append('</g>')
    o.append('</svg>')
    return "".join(o)

# ======================================================================== POST 4:5 (símbolo reutilizable)
def c_post_symbol():
    W, H = 1080, 1350
    o = [f'<symbol id="c-post" viewBox="0 0 {W} {H}">']
    o.append(table(W, H))
    o.append('<g transform="rotate(-1.4 540 675)"><g filter="url(#f-sh)">')
    o.append(box_top(40, 36, 1000, 1280))
    o.append('</g>')
    o.append(tape(372, -60, 700, 100, 71, fs=46))
    o.append(f'<g transform="rotate(-3 180 150)"><rect x="80" y="76" width="190" height="138" rx="12" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(5,8)"/><rect x="80" y="76" width="190" height="138" rx="12" fill="#FFFDF7"/>{logo(95, 94, 160, tag=False)}</g>')
    o.append(f'<text x="84" y="266" class="sans" font-weight="700" font-size="40" fill="{INK}" fill-opacity=".85">Logo propuesta</text>')
    o.append(struck(92, 330, ["POR CAJÓN", "POR DOCENA"], 50))
    o.append(stamp(236, 420, 330, 116, -7))
    o.append(f'<text class="st" font-size="76" fill="{INK}" fill-opacity=".93" text-anchor="end"><tspan x="1000" y="136">VENDEMOS POR</tspan><tspan x="1000" y="212">CAJÓN Y POR</tspan><tspan x="1000" y="288">DOCENA.</tspan></text>')
    lab, lh = ship_label(66, 470, 948, [
        dict(k="inline", name="REMITE", val="Importaciones China AJI", vfs=44),
        dict(k="big", name="DESTINO", val="TÚ", bfs=150, bc=True, bcw=420),
        dict(k="inline", name="CONTENIDO", val="1 puesto en Ventas o Almacén", vfs=42, vx=318),
        dict(k="inline", name="SUELDO", val="POR ENCIMA DEL MERCADO", cls="mono", vfs=42, vx=318),
        dict(k="inline", name="DÍAS", val="LUNES A SÁBADO", cls="mono", vfs=42, vx=318),
        dict(k="text", lines=[DETALLE], fs=38, fw=600, color="#4A4038"),
        dict(k="wa"),
    ], angle=1.0, fs=42, code="AJI-FB")
    o.append(lab)
    o.append('</g></symbol>')
    print("post label h", lh, 478+lh)
    return "".join(o)
