# -*- coding: utf-8 -*-
from parts import *
from pieces_c2 import svg, plate, subtitle

def cartulina(x, y, w, h, angle=0):
    return (f'<g transform="translate({x},{y}) rotate({angle})"><rect width="{w}" height="{h}" fill="#000" opacity=".35" filter="url(#f-soft)" transform="translate(10,18)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#g-yellow)"/><rect width="{w}" height="{h}" fill="#000" filter="url(#f-grain)"/></g>')

def shutter(W, H):
    return (f'<g filter="url(#f-blur)"><rect width="{W}" height="{H}" fill="url(#p-rib)"/></g><rect width="{W}" height="{H}" fill="url(#g-light)"/>')

def ya(x, y, fs, angle=-6, color=INK, ul=RED, text="YA"):
    w = len(text) * fs * .62
    return (f'<g transform="translate({x},{y}) rotate({angle})"><text class="mk" font-size="{fs}" fill="{color}">{text}</text>'
            f'<path d="M-6 {fs*.2:.1f} q{w*.5:.1f} {-fs*.1:.1f} {w+12:.1f} {fs*.04:.1f}" stroke="{ul}" stroke-width="{fs*.09:.1f}" stroke-linecap="round" fill="none" filter="url(#f-marker)"/>'
            f'<path d="M4 {fs*.36:.1f} q{w*.5:.1f} {-fs*.08:.1f} {w-6:.1f} {fs*.03:.1f}" stroke="{ul}" stroke-width="{fs*.08:.1f}" stroke-linecap="round" fill="none" filter="url(#f-marker)"/></g>')

BUSCA = "¡SE BUSCA! · "

# ======================================================================== A · ¡Chamba YA!
def a_post():
    W, H = 1080, 1350
    o = cartulina(0, 0, W, H)
    o += f'<g>{logo(60, 40, 150, tag=False)}<text x="230" y="110" class="sans" font-weight="700" font-size="40" fill="{INK}">Logo propuesta</text></g>'
    o += tape(-120, 150, 1400, 140, 27, text=BUSCA, fs=64, tclass="tape-a")
    o += tape(-120, 790, 1400, 140, -27, text=BUSCA, fs=64, tclass="tape-a", offset=200)
    o += plate(200, 270, 680, 390, -4, inner=f'<text x="340" y="190" text-anchor="middle" class="an" font-size="180" fill="{INK}">¡CHAMBA</text>') + ya(400, 600, 190, -8, text="YA!")
    # hoja limpia con los datos
    inner = (f'<use href="#i-cart" x="36" y="36" width="80" height="80" style="color:{RED}"/><text x="136" y="96" class="an" font-size="66" fill="{INK}">VENTAS</text>'
             f'<text x="136" y="152" class="sans" font-weight="600" font-size="42" fill="{INK}">asesor(a) mayorista · mostrador</text>'
             f'<use href="#i-box" x="36" y="186" width="80" height="80" style="color:{RED}"/><text x="136" y="246" class="an" font-size="66" fill="{INK}">ALMACÉN</text>'
             f'<text x="136" y="302" class="sans" font-weight="600" font-size="42" fill="{INK}">auxiliar · encargado(a)</text>'
             f'<line x1="36" x2="884" y1="332" y2="332" stroke="{INK}" stroke-width="3"/>'
             f'<text x="36" y="392" class="sans" font-weight="700" font-size="50" fill="{INK}">Sueldo por encima del mercado</text>'
             f'<text x="36" y="446" class="sans" font-weight="700" font-size="44" fill="{INK}">Lunes a sábado</text>'
             f'<text x="36" y="492" class="sans" font-weight="600" font-size="35" fill="#4A4038">Te damos todos los detalles en la entrevista.</text>'
             f'<rect x="36" y="514" width="848" height="100" rx="14" fill="{RED}"/><use href="#i-chat" x="60" y="530" width="68" height="68" style="color:#fff"/>'
             f'<text x="150" y="590" fill="#fff"><tspan class="sans" font-weight="700" font-size="46">WhatsApp </tspan><tspan class="an" font-size="70">966 378 988</tspan></text>')
    o += plate(80, 700, 920, 630, 1.2, inner=inner)
    o += clear_tape(60, 712, 140, 50, -35) + clear_tape(900, 700, 140, 50, 35)
    return svg(W, H, o, "Concepto A, post 4:5: dos cintas rojas ¡SE BUSCA! cruzadas en X sobre cartulina amarilla; en el cruce, ¡CHAMBA YA! con YA escrito a plumón y subrayado dos veces. Debajo, hoja limpia: Ventas (asesor(a) mayorista, mostrador), Almacén (auxiliar, encargado(a)), sueldo por encima del mercado, lunes a sábado, te damos todos los detalles en la entrevista, WhatsApp 966 378 988.")

def a_story():
    W, H = 1080, 1920
    o = shutter(W, H)
    o += cartulina(90, 300, 900, 1180, -2)
    o += clear_tape(60, 330, 170, 56, -38) + clear_tape(870, 300, 170, 56, 38)
    o += f'<text x="540" y="470" text-anchor="middle" class="an" font-size="112" fill="{INK}" transform="rotate(-2 540 470)">¿BUSCAS CHAMBA?</text>'
    o += f'<text x="150" y="610" class="sans" font-weight="700" font-size="62" fill="{INK}" transform="rotate(-2 540 600)">La hay, y es</text>' + ya(560, 625, 150, -8)
    o += tape(-60, 860, 1220, 150, -7, text=BUSCA, fs=68, tclass="tape-a")
    inner = (f'<text x="40" y="84" class="sans" font-weight="700" font-size="54" fill="{INK}">Ventas y Almacén en</text>'
             f'<text x="40" y="150" class="sans" font-weight="700" font-size="54" fill="{INK}">Importaciones China AJI.</text>'
             f'<text x="40" y="236" class="sans" font-weight="700" font-size="54" fill="{RED_D}">Sueldo por encima</text><text x="40" y="302" class="sans" font-weight="700" font-size="54" fill="{RED_D}">del mercado.</text>')
    o += plate(150, 1000, 780, 340, -1.5, inner=inner)
    o += f'<g transform="translate(250,1400) rotate(-3)"><rect width="580" height="130" rx="30" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(5,10)"/><rect width="580" height="130" rx="30" fill="#fff"/><use href="#i-link" x="40" y="33" width="64" height="64" style="color:#2B6CB0"/><text x="130" y="86" class="sans" font-weight="700" font-size="54" fill="#2B6CB0">ESCRÍBENOS →</text></g>'
    return svg(W, H, o, "Concepto A, historia 9:16: cortina metálica desenfocada con cartulina amarilla pegada con cinta. ¿BUSCAS CHAMBA? La hay, y es YA. Cinta roja ¡SE BUSCA! cruza el tercio central. Ventas y Almacén en Importaciones China AJI. Sueldo por encima del mercado. Sticker: Escríbenos, enlace a WhatsApp.")

def a_hook():
    W, H = 1080, 1920
    o = shutter(W, H) + cartulina(-40, 520, 1160, 1000, 3)
    o += tape(-80, 1040, 760, 170, -18, text=BUSCA, fs=74, tclass="tape-a")
    o += hand(560, 980, 2.1, 160, skin="#9A6440", sleeve="#1F4E5F")
    o += f'<g filter="url(#f-sh)"><circle cx="830" cy="1430" r="150" fill="{RED}"/><circle cx="830" cy="1430" r="150" fill="url(#g-gloss)"/><circle cx="830" cy="1430" r="90" fill="#C9A26E"/><circle cx="830" cy="1430" r="70" fill="#5A5048"/></g>'
    o += onscreen_dark(["¿BUSCAS CHAMBA?"], 330)
    o += subtitle("«¿Buscas chamba? Esto se pegó hoy.»", 1590)
    return svg(W, H, o, "Concepto A, gancho de reel 0 a 3 segundos: una mano pega una cinta roja sobre una cartulina en la puerta. Texto: ¿BUSCAS CHAMBA? Subtítulo: ¿Buscas chamba? Esto se pegó hoy.")

def onscreen_dark(lines, y, W=1080, fs=116, cls="an"):
    h = fs * 1.2 * len(lines) + fs * .45
    t = "".join(f'<text x="{W/2 - 60}" y="{fs*1.05 + i*fs*1.2:.1f}" text-anchor="middle" class="{cls}" font-size="{fs}" fill="#fff">{s}</text>' for i, s in enumerate(lines))
    return f'<g transform="translate(60,{y}) rotate(-2 480 0)"><rect width="{W-120}" height="{h:.1f}" rx="10" fill="{INK}"/>{t}</g>'

# ======================================================================== B · Crece con AJI
def plant(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0 0 C-6 -60 10 -120 0 -190" stroke="#2E7D27" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 -60 C-50 -70 -90 -110 -96 -150 C-50 -140 -14 -110 0 -60Z" fill="#3FA535"/><path d="M0 -60 C-40 -80 -70 -110 -96 -150" stroke="#2E7D27" stroke-width="3" fill="none"/>'
            f'<path d="M2 -110 C50 -120 92 -160 100 -200 C54 -192 16 -160 2 -110Z" fill="#4DB843"/><path d="M2 -110 C40 -130 76 -170 100 -200" stroke="#2E7D27" stroke-width="3" fill="none"/>'
            f'<g transform="translate(-6,-196)"><circle cx="0" cy="0" r="9" fill="#F2C230"/>' + "".join(f'<ellipse cx="0" cy="-16" rx="8" ry="14" fill="#fff" transform="rotate({a})"/>' for a in range(0, 360, 72)) + '<circle r="7" fill="#F2C230"/></g>'
            f'<g transform="translate(20,-150) rotate(-20)"><use href="#i-aji" width="70" height="140"/></g></g>')

def b_post():
    W, H = 1080, 1350
    o = f'<rect width="{W}" height="{H}" fill="url(#g-cream)"/>'
    for i in range(6):
        o += f'<use href="#i-up" x="{740 - i*130}" y="{80 + i*40}" width="40" height="56" style="color:#E7D9C2"/>'
    o += f'{logo(60, 50, 150, tag=False)}<text x="230" y="120" class="sans" font-weight="700" font-size="40" fill="{INK}">Logo propuesta</text>'
    o += f'<text x="60" y="262" class="nun" font-size="120" fill="{INK}">Crece</text><text x="60" y="372" class="nun" font-size="120" fill="{RED}">con AJI</text>'
    w, h, d = 236, 196, 60
    words = ["RECIBES", "ORDENAS", "DESPACHAS", "VENDES"]
    base = 1300
    for c in range(4):
        x = 30 + c * w
        for r in range(c + 1):
            yy = base - (r + 1) * h
            top = (r == c)
            o += box3d(x, yy, w - 4, h - 4, d, word=words[c] if top else None, fs=50, tape_on=top, open_top=(top and c == 3), shade=(r + c) % 3)
    o += plant(30 + 3 * w + 118, base - 4 * h - 10, 1.25)
    inner = (f'<text x="30" y="66" class="sans" font-weight="700" font-size="42" fill="{INK}">Ventas y Almacén en</text>'
             f'<text x="30" y="118" class="sans" font-weight="700" font-size="42" fill="{INK}">Importaciones</text><text x="30" y="170" class="sans" font-weight="700" font-size="42" fill="{INK}">China AJI</text>'
             f'<text x="30" y="242" class="sans" font-weight="700" font-size="44" fill="{RED_D}">Sueldo por encima</text><text x="30" y="294" class="sans" font-weight="700" font-size="44" fill="{RED_D}">del mercado</text>'
             f'<text x="30" y="362" class="sans" font-weight="600" font-size="42" fill="{INK}">Postula: WhatsApp</text><text x="30" y="424" class="mono" font-weight="700" font-size="54" fill="{INK}">966 378 988</text>')
    o += plate(46, 400, 466, 456, 0, fill="#FFFDF7", inner=inner)
    return svg(W, H, o, "Concepto B, post 4:5: escalera de cajas kraft que sube de izquierda a derecha: RECIBES, ORDENAS, DESPACHAS, VENDES; de la caja más alta brota una planta de ají. Titular: Crece con AJI. Ventas y Almacén en Importaciones China AJI. Sueldo por encima del mercado. Postula: WhatsApp 966 378 988.")

def b_story():
    W, H = 1080, 1920
    o = f'<rect width="{W}" height="{H}" fill="url(#g-cream)"/>'
    o += f'<text x="80" y="420" class="nun" font-size="104" fill="{INK}">Cada caja</text><text x="80" y="536" class="nun" font-size="104" fill="{RED}">es un escalón.</text>'
    w, h, d = 300, 210, 70
    o += box3d(200, 1380, w, h, d, word="RECIBES", fs=60) + box3d(200, 1170, w, h, d, word="ORDENAS", fs=60) + box3d(200, 960, w, h, d, word="DESPACHAS", fs=60)
    o += f'<g transform="rotate(10 760 760)">{box3d(620, 700, w, h, d, word="VENDES", fs=60)}</g>'
    o += f'<path d="M640 980 v90 M700 1000 v110 M760 990 v80" stroke="#C9B79A" stroke-width="10" stroke-linecap="round"/>'
    inner = (f'<text x="36" y="72" class="sans" font-weight="700" font-size="50" fill="{INK}">Aprende el negocio</text><text x="36" y="134" class="sans" font-weight="700" font-size="50" fill="{INK}">de la importación en</text>'
             f'<text x="36" y="196" class="sans" font-weight="700" font-size="50" fill="{INK}">Ventas o Almacén.</text>')
    o += plate(80, 600, 560, 230, -1, inner=inner)
    o += f'<g transform="translate(560,1460) rotate(-3)"><rect width="460" height="120" rx="30" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(5,10)"/><rect width="460" height="120" rx="30" fill="#fff"/><use href="#i-link" x="34" y="30" width="60" height="60" style="color:#2B6CB0"/><text x="112" y="80" class="sans" font-weight="700" font-size="48" fill="#2B6CB0">POSTULA AQUÍ</text></g>'
    return svg(W, H, o, "Concepto B, historia 9:16: tres cajas apiladas (RECIBES, ORDENAS, DESPACHAS) y una cuarta, VENDES, cayendo encima. Cada caja es un escalón. Aprende el negocio de la importación en Ventas o Almacén. Sticker: Postula aquí, enlace a WhatsApp.")

def b_hook():
    W, H = 1080, 1920
    o = f'<rect width="{W}" height="{H}" fill="url(#g-cream)"/><rect y="1500" width="{W}" height="420" fill="#D9C7AE"/>'
    w, h, d = 232, 180, 56
    for i, wd in enumerate(["RECIBES", "ORDENAS", "DESPACHAS"]):
        for r in range(i + 1):
            o += box3d(50 + i * w, 1500 - (r + 1) * h, w - 4, h - 4, d, word=wd if r == i else None, fs=48, tape_on=(r == i), shade=(r + i) % 3)
    o += f'<g transform="rotate(-6 860 840)">{box3d(746, 800, w - 4, h - 4, d, word="VENDES", fs=48)}</g>'
    o += f'<path d="M800 1010 v60 M860 1000 v80 M920 1010 v60" stroke="#C9B79A" stroke-width="9" stroke-linecap="round"/>'
    o += hand(1110, 880, 1.25, 180, skin="#C68A5E", sleeve="#59636E", glove="#E8B23A")
    o += f'<g transform="translate(60,330) rotate(-2 480 0)"><rect width="960" height="280" rx="10" fill="#FFFDF7" stroke="{INK}" stroke-width="4"/><text x="480" y="120" text-anchor="middle" class="nun" font-size="100" fill="{INK}">CADA CAJA</text><text x="480" y="236" text-anchor="middle" class="nun" font-size="100" fill="{RED}">ES UN ESCALÓN</text></g>'
    o += subtitle("«Aquí el negocio se aprende caja por caja.»", 1610)
    return svg(W, H, o, "Concepto B, gancho de reel 0 a 3 segundos: una mano con guante coloca la cuarta caja, VENDES, sobre la escalera RECIBES, ORDENAS, DESPACHAS. Texto: CADA CAJA ES UN ESCALÓN. Subtítulo: Aquí el negocio se aprende caja por caja.")
