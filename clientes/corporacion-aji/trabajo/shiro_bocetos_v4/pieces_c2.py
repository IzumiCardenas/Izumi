# -*- coding: utf-8 -*-
from parts import *
from pieces_c import box_top, box_prints, struck, tape_roll, cutter

def svg(w, h, body, label, cls="art"):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">{body}</svg>'

def plate(x, y, w, h, angle=0, fill="#FFFDF7", inner=""):
    return (f'<g transform="translate({x},{y}) rotate({angle})"><rect width="{w}" height="{h}" rx="10" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(6,10)"/>'
            f'<rect width="{w}" height="{h}" rx="10" fill="{fill}"/>{inner}</g>')

def interior(W, H):
    return (f'<rect width="{W}" height="{H}" fill="url(#g-kraft-in)"/><rect width="{W}" height="{H}" fill="#000" filter="url(#f-fiber)"/>'
            f'<rect width="{W}" height="{H}" fill="url(#g-light)" opacity=".6"/>')

def parcel(x, y, w, h, word, angle=0, fs=56, tape_col=RED):
    return (f'<g transform="translate({x},{y}) rotate({angle})"><g filter="url(#f-sh)">{kraft(0,0,w,h,8)}</g>'
            f'<rect x="{w*.44:.1f}" y="0" width="{w*.12:.1f}" height="{h}" fill="{tape_col}" opacity=".9"/>'
            f'<rect x="{w*.44:.1f}" y="0" width="{w*.12:.1f}" height="{h}" fill="url(#g-gloss)" opacity=".6"/>'
            f'<rect x="{w*.1:.1f}" y="{h*.56:.1f}" width="{w*.8:.1f}" height="{fs*1.5:.1f}" rx="6" fill="#FFFDF7"/>'
            f'<text x="{w/2:.1f}" y="{h*.56 + fs*1.1:.1f}" text-anchor="middle" class="st" font-size="{fs}" fill="{INK}">{word}</text></g>')

def docena(x, y, s=1.0, angle=0):
    o = f'<g transform="translate({x},{y}) rotate({angle}) scale({s})"><g filter="url(#f-sh)">'
    for r in range(3):
        for c in range(4):
            o += f'<rect x="{c*70}" y="{r*70}" width="66" height="66" rx="5" fill="#E9DFCF"/><rect x="{c*70}" y="{r*70}" width="66" height="66" rx="5" fill="url(#g-boxface)"/><rect x="{c*70+10}" y="{r*70+10}" width="46" height="8" rx="3" fill="{RED}" opacity=".75"/>'
    o += f'</g><rect x="-6" y="96" width="290" height="16" fill="#2F6FB0"/><rect x="128" y="-6" width="16" height="222" fill="#2F6FB0"/><rect x="104" y="80" width="64" height="48" rx="6" fill="#2F6FB0"/></g>'
    return o

def unidad(x, y, s=1.0, angle=0):
    return (f'<g transform="translate({x},{y}) rotate({angle}) scale({s})" filter="url(#f-sh)"><path d="M0 40 h150 l-10 170 h-130z" fill="#F4F1EA"/><path d="M0 40 h150 l-10 170 h-130z" fill="url(#g-boxface)"/>'
            f'<path d="M45 40 q30 -60 60 0" stroke="#9C8F7C" stroke-width="7" fill="none"/><use href="#i-aji" x="55" y="80" width="40" height="80"/></g>')

def subtitle(text, y=1520, W=1080, fs=46):
    w = min(W - 120, len(text) * fs * .52 + 60)
    return (f'<rect x="{(W-w)/2:.1f}" y="{y - fs*1.15:.1f}" width="{w:.1f}" height="{fs*1.6:.1f}" rx="12" fill="#000" opacity=".72"/>'
            f'<text x="{W/2}" y="{y:.1f}" text-anchor="middle" class="sans" font-weight="600" font-size="{fs}" fill="#fff">{text}</text>')

# ======================================================================== CARRUSEL 5 láminas
def carousel():
    W, H = 1080, 1350
    L = []
    # L1 portada: caja cerrada, cinta en cruz, sello
    o = table(W, H) + '<g transform="rotate(-1 540 675)"><g filter="url(#f-sh)">' + box_top(40, 40, 1000, 1270) + '</g>'
    o += tape(-40, 640, 1160, 120, 0, fs=48) + tape(860, -40, 1430, 110, 90, fs=44)
    o += f'<g transform="rotate(-3 180 150)"><rect x="80" y="84" width="190" height="138" rx="12" fill="#FFFDF7"/>{logo(95, 102, 160, tag=False)}</g>'
    o += f'<text x="84" y="276" class="sans" font-weight="700" font-size="42" fill="{INK}" fill-opacity=".85">Logo propuesta</text>'
    o += f'<text class="st" font-size="84" fill="{INK}" fill-opacity=".93"><tspan x="84" y="420">VENDEMOS POR</tspan><tspan x="84" y="504">CAJÓN Y POR DOCENA.</tspan></text>'
    o += f'<text x="90" y="830" class="st" font-size="76" fill="{INK}" fill-opacity=".9" letter-spacing="3">CONTRATAMOS</text>'
    o += stamp(400, 960, 640, 200, -6, text="POR TALENTO.")
    o += plate(410, 1150, 600, 110, -2, inner=f'<text x="34" y="72" class="sans" font-weight="700" font-size="48" fill="{INK}">Desliza para abrir</text><path d="M490 56 h60 m-22 -20 l22 20 l-22 20" stroke="{RED}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    o += '</g>'
    L.append(("L1 · portada", svg(W, H, o, "Lámina 1: caja cerrada con cinta roja en cruz. Vendemos por cajón y por docena. Contratamos POR TALENTO. Desliza para abrir.")))
    # L2 se abre: cúter corta la cinta
    o = table(W, H) + '<g transform="rotate(1 540 675)"><g filter="url(#f-sh)">' + box_top(50, 380, 980, 920, seam="none") + '</g>'
    o += f'<path d="M70 860 Q540 700 1010 860 Q540 1010 70 860Z" fill="#3B2612"/><path d="M120 860 Q540 760 960 860 Q540 950 120 860Z" fill="url(#g-kraft-in)"/>'
    o += f'<rect x="300" y="810" width="300" height="90" rx="6" fill="#D9B887" opacity=".9"/><rect x="360" y="828" width="180" height="40" rx="4" fill="#FFFDF7" opacity=".9"/>'
    o += f'<path d="M70 860 Q540 700 1010 860 L1010 840 Q540 680 70 840Z" fill="#E8C691"/><path d="M70 860 Q540 1010 1010 860 L1010 885 Q540 1040 70 885Z" fill="#A57843"/>'
    o += tape(-30, 846, 470, 110, -10, fs=44) + tape(690, 790, 440, 110, 10, fs=44, offset=120)
    o += cutter(430, 760, 360, 18)
    o += plate(90, 70, 900, 270, -1.5, inner=f'<text x="46" y="110" class="st" font-size="84" fill="{INK}">¿QUÉ LLEGÓ EN ESTA CAJA?</text><text x="48" y="184" class="sans" font-weight="700" font-size="50" fill="{RED_D}">Puestos en Almacén y Ventas.</text><text x="48" y="242" class="sans" font-weight="600" font-size="44" fill="{INK}">Importaciones China AJI</text>')
    L.append(("L2 · se abre", svg(W, H, o, "Lámina 2: un cúter corta la cinta roja y la caja se abre. ¿Qué llegó en esta caja? Puestos en Almacén y Ventas. Importaciones China AJI.")))
    # L3 almacén: paquete CAJÓN + packing list + transpaleta
    o = interior(W, H) + parcel(40, 70, 360, 300, "CAJÓN", -4, fs=60)
    lines = [("Auxiliar de almacén:", 700), ("recibes, cuentas, ubicas", 500), ("y despachas mercadería.", 500),
             ("Encargado(a) de almacén:", 700), ("lideras al equipo y", 500), ("controlas el inventario.", 500)]
    inner = f'<text x="40" y="100" class="st" font-size="62" fill="{RED_D}">POR CAJÓN → ALMACÉN</text><line x1="40" x2="620" y1="140" y2="140" stroke="{INK}" stroke-width="3"/>'
    yy = 210
    for i, (t, fw) in enumerate(lines):
        if i == 3: yy += 26
        inner += f'<text x="40" y="{yy}" class="sans" font-weight="{fw}" font-size="44" fill="{INK}">{t}</text>'; yy += 58
    yy += 30
    inner += f'<text x="40" y="{yy}" class="sans" font-weight="700" font-size="44" fill="{INK}">Con EPP y capacitación</text><text x="40" y="{yy+58}" class="sans" font-weight="700" font-size="44" fill="{INK}">en seguridad</text>' + por_confirmar(330, yy + 56, 50)
    o += plate(400, 300, 660, yy + 110, 2, inner=inner)
    o += f'<g transform="translate(694,282) rotate(2)"><rect x="0" y="0" width="120" height="44" rx="8" fill="#3A3D44"/><path d="M14 0 q46 -70 92 0" stroke="#9CA3AB" stroke-width="8" fill="none"/></g>'
    o += f'<g transform="translate(10,890) scale(1.1)"><use href="#p-aux2" width="350" height="400"/></g>'
    L.append(("L3 · almacén", svg(W, H, o, "Lámina 3: dentro de la caja, paquete CAJÓN y packing list. Por cajón, almacén. Auxiliar de almacén: recibes, cuentas, ubicas y despachas mercadería. Encargado(a) de almacén: lideras al equipo y controlas el inventario. Con EPP y capacitación en seguridad (por confirmar). Al margen, un auxiliar con chaleco y guantes mueve una transpaleta.")))
    # L4 ventas: DOCENA + UNIDAD + ticket
    o = interior(W, H) + docena(60, 60, 1.1, -5) + unidad(800, 40, 1.15, 6)
    tk, th = ticket(150, 370, 800, [
        {"t": "POR DOCENA →", "cls": "st", "fs": 70, "c": INK}, {"t": "VENTAS MAYORISTA", "cls": "st", "fs": 70, "c": RED_D},
        {"t": "Atiendes a negocios que", "fs": 42}, {"t": "compran por cajón y docena.", "fs": 42}, "---",
        {"t": "POR UNIDAD → MOSTRADOR", "cls": "st", "fs": 70, "c": INK},
        {"t": "Atiendes a quien compra", "fs": 42}, {"t": "por unidad en tienda.", "fs": 42}, "---",
        {"t": "¿Sabes chino? Suma.", "fs": 42, "fw": 700}, {"t": "¿No sabes? No es requisito.", "fs": 42, "fw": 700},
    ], angle=-1.5, fs=42)
    o += tk + por_confirmar(800, 370 + th + 50, 50, anchor="end")
    L.append(("L4 · ventas", svg(W, H, o, "Lámina 4: paquete por docena y una bolsa por unidad; sale un ticket térmico. Por docena, ventas mayorista: atiendes a negocios que compran por cajón y docena. Por unidad, mostrador: atiendes a quien compra por unidad en tienda. ¿Sabes chino? Suma. ¿No sabes? No es requisito (por confirmar).")))
    # L5 CTA: etiqueta a toda la lámina
    o = table(W, H) + '<g filter="url(#f-sh)">' + box_top(20, 20, 1040, 1310) + '</g>'
    lab, lh = ship_label(56, 70, 968, [
        dict(k="big", name="DESTINO", val="TÚ", bfs=170, bc=True, bcw=440),
        dict(k="inline", name="SUELDO", val="POR ENCIMA DEL MERCADO", cls="mono", vfs=44, vx=250),
        dict(k="inline", name="DÍAS", val="LUNES A SÁBADO", cls="mono", vfs=44, vx=250),
        dict(k="text", lines=["Te damos todos los detalles", "en la entrevista."], fs=48, fw=600, color="#4A4038"),
        dict(k="text", lines=["HAZ TU PEDIDO… DE TRABAJO"], fs=70, cls="st", color=RED_D),
        dict(k="wa", pre="Escribe AJI-IG al"),
    ], angle=-1, fs=44, code="AJI-IG")
    o += lab
    o += f'<g style="color:{INK}" transform="translate(200,{70+lh+20})"><use href="#i-up" width="64" height="90"/><use href="#i-up" x="80" width="64" height="90"/><text x="170" y="70" class="st" font-size="70" fill="{INK}">ESTE LADO ARRIBA ↑</text></g>'
    L.append(("L5 · CTA", svg(W, H, o, "Lámina 5: etiqueta de despacho a toda la lámina. Destino: TÚ. Sueldo por encima del mercado. Lunes a sábado. Te damos todos los detalles en la entrevista. Haz tu pedido… de trabajo: escribe AJI-IG al WhatsApp 966 378 988. Código de barras AJI-IG. ESTE LADO ARRIBA, flecha hacia el WhatsApp.")))
    return L

# ======================================================================== HISTORIAS 9:16
def stories():
    W, H = 1080, 1920
    S = []
    # H1 cúter corta la cinta (macro)
    o = kraft(0, 0, W, H) + f'<rect width="{W}" height="{H}" fill="url(#g-light)" opacity=".7"/>'
    o += f'<rect x="0" y="960" width="{W}" height="8" fill="#5A3D1E" opacity=".5"/>'
    o += tape(-40, 980, 560, 300, -4, fs=110) + tape(600, 950, 560, 300, 6, fs=110, offset=300)
    o += f'<path d="M540 820 l-30 160 l40 -60 l-10 200" stroke="#3B2612" stroke-width="10" fill="none" opacity=".5"/>'
    o += cutter(330, 760, 620, 28)
    o += plate(110, 360, 860, 300, -2, inner=f'<text x="50" y="130" class="st" font-size="106" fill="{INK}">¿QUÉ LLEGÓ HOY</text><text x="50" y="246" class="st" font-size="106" fill="{RED_D}">AL ALMACÉN?</text>')
    o += plate(290, 1360, 500, 120, 3, inner=f'<text x="40" y="78" class="sans" font-weight="700" font-size="50" fill="{INK}">Toca para abrir</text><path d="M400 60 h50 m-20 -20 l20 20 l-20 20" stroke="{RED}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    S.append(("H1 · Toca para abrir", svg(W, H, o, "Historia 1: un cúter corta la cinta roja de una caja. ¿Qué llegó hoy al almacén? Sticker: Toca para abrir.")))
    # H2 caja abierta + quiz
    o = interior(W, H) + parcel(70, 780, 300, 250, "CAJÓN", -5, fs=54) + docena(400, 770, .9, 3) + unidad(810, 750, 1.05, -4)
    o += plate(80, 300, 920, 430, -1, inner=f'<text x="44" y="88" class="sans" font-weight="700" font-size="52" fill="{INK}">Por cajón, por docena</text>'
                                            f'<text x="44" y="160" class="sans" font-weight="700" font-size="52" fill="{INK}">y por unidad… y ahora, por</text>'
                                            f'<text x="44" y="290" class="st" font-size="130" fill="{RED}">TALENTO.</text>'
                                            f'<text x="44" y="380" class="sans" font-weight="700" font-size="50" fill="{INK}">Buscamos Ventas y Almacén.</text>')
    q = f'<rect width="820" height="560" rx="34" fill="#fff"/><path d="M0 34 Q0 0 34 0 H786 Q820 0 820 34 V120 H0Z" fill="{RED}"/><text x="410" y="80" text-anchor="middle" class="sans" font-weight="700" font-size="50" fill="#fff">¿CÓMO VENDE AJI?</text>'
    for i, t in enumerate(["Por cajón", "Por docena", "Por unidad", "¡Las tres!"]):
        q += f'<rect x="40" y="{150 + i*100}" width="740" height="80" rx="40" fill="#F1EEE8"/><circle cx="82" cy="{190 + i*100}" r="26" fill="#fff" stroke="#BDB6AA" stroke-width="3"/><text x="82" y="{205 + i*100}" text-anchor="middle" class="sans" font-weight="700" font-size="42" fill="{INK}">{"ABCD"[i]}</text><text x="130" y="{206 + i*100}" class="sans" font-weight="700" font-size="46" fill="{INK}">{t}</text>'
    o += f'<g transform="translate(130,1060) rotate(-2)"><rect width="820" height="560" rx="34" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(6,12)"/>{q}</g>'
    S.append(("H2 · Quiz", svg(W, H, o, "Historia 2: caja abierta con paquetes CAJÓN, DOCENA y UNIDAD. Por cajón, por docena y por unidad… y ahora, por TALENTO. Buscamos Ventas y Almacén. Quiz: ¿Cómo vende AJI? Por cajón, por docena, por unidad o ¡las tres!")))
    # H3 etiqueta a pantalla completa + sticker de enlace
    o = table(W, H) + '<g filter="url(#f-sh)">' + box_top(30, 60, 1020, 1800) + '</g>'
    o += tape(-40, 250, 1200, 130, -6, fs=52)
    lab, lh = ship_label(80, 330, 920, [
        dict(k="big", name="DESTINO", val="TÚ", bfs=230, bc=True, bcw=420),
        dict(k="field", name="SUELDO", val=["POR ENCIMA", "DEL MERCADO"], cls="st", vfs=96, fw=900),
        dict(k="field", name="DÍAS", val=["LUNES A SÁBADO"], cls="st", vfs=96, fw=900),
        dict(k="text", lines=["Te damos todos los detalles", "en la entrevista."], fs=50, fw=600, color="#4A4038"),
    ], angle=1.5, fs=46, code="AJI-IG")
    o += lab
    o += f'<g transform="translate(140,{330+lh+70}) rotate(-3)"><rect width="800" height="130" rx="30" fill="#000" opacity=".3" filter="url(#f-soft2)" transform="translate(5,10)"/><rect width="800" height="130" rx="30" fill="#fff"/><use href="#i-link" x="40" y="33" width="64" height="64" style="color:#2B6CB0"/><text x="128" y="84" class="sans" font-weight="700" font-size="48" fill="#2B6CB0">HAZ TU PEDIDO… DE TRABAJO</text></g>'
    S.append(("H3 · Enlace", svg(W, H, o, "Historia 3: etiqueta de despacho a pantalla completa. Destino: TÚ. Sueldo por encima del mercado. Lunes a sábado. Te damos todos los detalles en la entrevista. Sticker de enlace a WhatsApp: Haz tu pedido… de trabajo.")))
    return S

# ======================================================================== REEL: 7 escenas
SCENES = [
    (0, 3, "0–3 s", "POR CAJÓN…", "«Por cajón…»"),
    (3, 6, "3–6 s", "…POR DOCENA…", "«…por docena…»"),
    (6, 9, "6–9 s", "…Y POR TALENTO.", "«…y por talento. Así contratamos en Importaciones China AJI.»"),
    (9, 15, "9–15 s", "POR CAJÓN → ALMACÉN", "«¿Lo tuyo es el orden? Te esperamos en almacén.»"),
    (15, 21, "15–21 s", "VENTAS MAYORISTA · MOSTRADOR", "«¿Lo tuyo es vender? Mayorista o mostrador.»"),
    (21, 25, "21–25 s", "SUELDO POR ENCIMA DEL MERCADO", "«Sueldo por encima del mercado, de lunes a sábado.»"),
    (25, 30, "25–30 s", "HAZ TU PEDIDO… DE TRABAJO", "«Haz tu pedido… de trabajo. Escríbenos hoy.»"),
]

def onscreen(lines, y=360, W=1080, fs=104, bg="#FFFDF7", color=INK, angle=-2):
    h = fs * 1.15 * len(lines) + fs * .5
    t = "".join(f'<text x="{W/2 - 60}" y="{fs*1.05 + i*fs*1.15:.1f}" text-anchor="middle" class="st" font-size="{fs}" fill="{c}">{s}</text>' for i, (s, c) in enumerate(lines))
    return f'<g transform="translate(60,{y}) rotate({angle} 480 0)"><rect width="{W-120}" height="{h:.1f}" rx="12" fill="#000" opacity=".35" filter="url(#f-soft2)" transform="translate(6,12)"/><rect width="{W-120}" height="{h:.1f}" rx="12" fill="{bg}"/>{t}</g>'

def aisle(W, H):
    o = f'<rect width="{W}" height="{H}" fill="url(#g-aisle)"/>'
    for side in (0, 1):
        x0 = 0 if side == 0 else W - 300
        o += f'<rect x="{x0 + 20}" y="300" width="24" height="1200" fill="#2F6FB0"/><rect x="{x0 + 256}" y="300" width="24" height="1200" fill="#2F6FB0"/>'
        for k, yy in enumerate((520, 860, 1200)):
            o += f'<rect x="{x0}" y="{yy}" width="300" height="26" fill="#E36C1E"/>'
            for j in range(3):
                o += f'<rect x="{x0 + 30 + j*80}" y="{yy - 130 + (j%2)*20}" width="72" height="{130 - (j%2)*20}" fill="#C99A62"/><rect x="{x0 + 30 + j*80}" y="{yy - 130 + (j%2)*20}" width="72" height="{130 - (j%2)*20}" fill="url(#g-boxface)"/><rect x="{x0 + 62 + j*80}" y="{yy - 130 + (j%2)*20}" width="8" height="{130 - (j%2)*20}" fill="{RED}" opacity=".85"/>'
    o += f'<path d="M300 1500 L780 1500 L1080 1920 L0 1920Z" fill="#6E675C"/><path d="M330 1500 L390 1920 M750 1500 L690 1920" stroke="#F2C230" stroke-width="16"/>'
    return o

def shop(W, H):
    o = f'<rect width="{W}" height="{H}" fill="#EDE3D2"/>'
    for yy in (420, 700, 980):
        o += f'<rect x="60" y="{yy}" width="960" height="20" fill="#8C6A44"/>'
        for j in range(8):
            c = ["#C99A62", "#F4F1EA", RED, "#2F6FB0", "#E9B320"][(j + yy // 10) % 5]
            o += f'<rect x="{80 + j*118}" y="{yy - 150 + (j%3)*20}" width="96" height="{150 - (j%3)*20}" rx="6" fill="{c}"/><rect x="{80 + j*118}" y="{yy - 150 + (j%3)*20}" width="96" height="{150 - (j%3)*20}" rx="6" fill="url(#g-boxface)"/>'
    o += f'<rect x="0" y="1360" width="{W}" height="560" fill="url(#g-counter)"/><rect x="0" y="1340" width="{W}" height="36" fill="#8C6A44"/>'
    return o

def reel_scenes():
    W, H = 1080, 1920
    out = []
    # S1
    o = table(W, H) + f'<g class="anim drop">' + '<g filter="url(#f-sh)">' + box_top(160, 760, 760, 620) + '</g>' + tape(140, 1070, 800, 110, 0, fs=50) + '</g>'
    o += onscreen([("POR CAJÓN…", INK)])
    out.append(o)
    # S2
    o = table(W, H) + '<g transform="translate(-180,40) scale(.9)"><g filter="url(#f-sh)">' + box_top(160, 760, 760, 620) + '</g>' + tape(140, 1070, 800, 110, 0, fs=50) + '</g>'
    o += f'<g class="anim drop2">{docena(640, 900, 1.25, 8)}</g>'
    o += onscreen([("…POR DOCENA…", INK)])
    out.append(o)
    # S3
    o = table(W, H) + '<g filter="url(#f-sh)">' + box_top(60, 640, 960, 900) + '</g>' + tape(40, 860, 1000, 110, 0, fs=46)
    o += f'<g class="anim slam">{stamp(540, 1200, 720, 250, -7)}</g>'
    o += onscreen([("…Y POR TALENTO.", RED_D)])
    out.append(o)
    # S4
    o = aisle(W, H)
    o += '<g transform="translate(-30,860) scale(1.6)"><use href="#p-aux1" width="200" height="400"/></g>'
    o += '<g transform="translate(250,980) scale(1.4)"><use href="#p-aux2" width="350" height="400"/></g>'
    o += '<g transform="translate(760,900) scale(1.55)"><use href="#p-enc" width="200" height="400"/></g>'
    o += onscreen([("POR CAJÓN →", INK), ("ALMACÉN", RED_D), ("Auxiliar · Encargado(a)", INK)], fs=96)
    out.append(o)
    # S5
    o = shop(W, H)
    o += '<g transform="translate(40,800) scale(1.85)"><use href="#p-ven" width="200" height="400"/></g>'
    o += '<g transform="translate(520,800) scale(1.85)"><use href="#p-mos" width="220" height="400"/></g>'
    o += f'<rect x="0" y="1440" width="{W}" height="480" fill="url(#g-counter)"/><rect x="0" y="1420" width="{W}" height="36" fill="#8C6A44"/>'
    o += onscreen([("POR DOCENA →", INK), ("VENTAS MAYORISTA", RED_D), ("POR UNIDAD →", INK), ("MOSTRADOR", RED_D)], fs=92, y=330)
    out.append(o)
    # S6
    o = table(W, H)
    tk, th = ticket(170, 360, 740, [
        {"t": "PEDIDO: 1 PUESTO", "cls": "st", "fs": 80, "c": INK, "a": "start"}, "---",
        {"t": "SUELDO POR ENCIMA", "cls": "st", "fs": 80, "c": RED_D}, {"t": "DEL MERCADO", "cls": "st", "fs": 80, "c": RED_D},
        "---",
        {"t": "LUNES A SÁBADO", "cls": "st", "fs": 80, "c": INK}, "---",
        {"t": "Te damos todos los detalles", "cls": "sans", "fs": 46, "fw": 600}, {"t": "en la entrevista.", "cls": "sans", "fs": 46, "fw": 600},
    ], fs=52)
    o += f'<g class="anim print">{tk}</g>'
    o += f'<g filter="url(#f-sh)"><rect x="110" y="{360+th-20}" width="860" height="320" rx="40" fill="#2A2D33"/><rect x="150" y="{360+th+10}" width="780" height="40" rx="20" fill="#121316"/><circle cx="880" cy="{360+th+180}" r="22" fill="#3FA535"/><rect x="170" y="{360+th+150}" width="300" height="60" rx="12" fill="#3A3E46"/></g>'
    out.append(o)
    # S7
    o = table(W, H) + '<g filter="url(#f-sh)">' + box_top(60, 300, 960, 1060) + '</g>' + tape(40, 820, 1000, 110, 0, fs=46)
    lab, lh = ship_label(130, 380, 820, [
        dict(k="big", name="DESTINO", val="TÚ", bfs=190, bc=True, bcw=360),
        dict(k="text", lines=["HAZ TU PEDIDO…", "DE TRABAJO"], fs=84, cls="st", color=RED_D),
        dict(k="wa", pre="Escribe AJI-TT al"),
    ], angle=-2, fs=46, code="AJI-TT", peel=False)
    o += f'<g class="anim slap">{lab}</g>'
    o += (f'<g transform="translate(640,1250) rotate(8)" filter="url(#f-sh)"><rect width="330" height="560" rx="44" fill="#16171A"/><rect x="16" y="16" width="298" height="528" rx="32" fill="#EFEAE2"/>'
          f'<rect x="16" y="16" width="298" height="96" rx="32" fill="#0B6B57"/><use href="#lg-fav-word" x="36" y="40" width="50" height="50"/><text x="100" y="86" class="sans" font-weight="700" font-size="46" fill="#fff">AJI</text>'
          f'<rect x="40" y="150" width="240" height="70" rx="14" fill="#fff"/><rect x="110" y="250" width="180" height="60" rx="14" fill="#D9FDD3"/></g>')
    out.append(o)
    return out

# ======================================================================== VOLANTE A5 (1050 × 1490)
def volante_front_symbol():
    W, H = 1050, 1490
    o = [f'<symbol id="vol-front" viewBox="0 0 {W} {H}">', kraft(0, 0, W, H), f'<rect width="{W}" height="{H}" fill="url(#g-light2)"/>']
    o.append(tape(330, -60, 620, 104, 68, fs=48))
    o.append(f'<g transform="translate(60,60)">{logo(0, 0, 150, tag=False)}</g><text x="60" y="210" class="sans" font-weight="700" font-size="34" fill="{INK}" fill-opacity=".85">Logo propuesta</text>')
    o.append(f'<text class="st" font-size="76" fill="{INK}" text-anchor="end"><tspan x="990" y="110">VENDEMOS POR</tspan><tspan x="990" y="186">CAJÓN Y POR</tspan><tspan x="990" y="262">DOCENA.</tspan></text>')
    o.append(struck(66, 300, ["POR CAJÓN", "POR DOCENA"], 46))
    o.append(stamp(210, 380, 320, 112, -7))
    lab, lh = ship_label(50, 450, 950, [
        dict(k="big", name="DESTINO", val="TÚ", bfs=150, bc=False),
        dict(k="text", lines=["Puestos en Almacén y Ventas", "Sueldo por encima del mercado", "Lunes a sábado"], fs=46),
        dict(k="text", lines=[DETALLE], fs=36, fw=600, color="#4A4038"),
        dict(k="qr", size=340, lines=[("ESCANEA Y", "st", 66), ("ESCRIBE", "st", 66), ("AJI-QR", "mono", 56, RED_D), ("WhatsApp", "sans", 42), ("966 378 988", "mono", 50)]),
        dict(k="space", h=20),
    ], angle=0, fs=42, code="AJI-QR")
    o.append(lab)
    o.append('</symbol>')
    print("vol label", lh, 450 + lh)
    return "".join(o)

def volante_back():
    W, H = 1050, 1490
    o = kraft(0, 0, W, H) + f'<rect width="{W}" height="{H}" fill="url(#g-light2)"/>'
    tk, th = ticket(95, 60, 860, [
        {"t": "DETALLE DEL PEDIDO", "cls": "st", "fs": 76, "c": INK, "a": "middle"}, "---",
        "· Auxiliar de almacén", "· Encargado(a) de almacén", "· Asesor(a) de ventas mayorista", "· Vendedor(a) de mostrador", "---",
        {"t": "Sueldo: por encima del mercado", "fw": 700}, {"t": "Días: lunes a sábado", "fw": 700}, "---",
        {"t": "Te damos todos los detalles", "a": "middle"}, {"t": "en la entrevista.", "a": "middle"}, "---",
        {"t": "HAZ TU PEDIDO… DE TRABAJO", "cls": "st", "fs": 64, "c": RED_D, "a": "middle"},
        {"t": "WhatsApp: 966 378 988", "fs": 46, "fw": 700, "a": "middle"},
        {"t": "Importaciones China AJI", "fs": 42, "a": "middle"},
    ], fs=41)
    print("ticket back", th)
    return o + tk
