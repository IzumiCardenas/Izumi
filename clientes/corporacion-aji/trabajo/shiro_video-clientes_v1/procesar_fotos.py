# -*- coding: utf-8 -*-
"""Shiro - Preparacion de fotos reales del local para video 9:16 (Corporacion AJI).

Uso:  python3 procesar_fotos.py
Lee:  ../../insumos/video-clientes_referencias/0[1-7]_*.jpg
Escribe: ./fotos/  (carpeta excluida de git: contiene personas reales)

Privacidad (Ley N.° 29733): TODA cara reconocible se pixela + desenfoca sobre la imagen
original ANTES de recortar/ampliar (irreversible). Las zonas se marcaron a mano revisando
ampliaciones con grilla (zoomgrid.py); OpenCV de este entorno no trae detectores de caras.
"""
import os
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageOps, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "..", "..", "insumos", "video-clientes_referencias"))
OUT = os.path.join(HERE, "fotos")
W, H = 1080, 1920

# --- zonas de cara (x1, y1, x2, y2) en coordenadas de la foto ORIGINAL -----------------
FACES = {
    "01_local_4.jpg": [  # transeuntes (calle)
        (195, 192, 262, 232), (335, 205, 362, 235), (355, 210, 378, 238), (370, 190, 405, 235),
        (395, 212, 418, 238), (418, 212, 440, 240), (440, 200, 500, 245), (495, 205, 525, 235),
        (530, 205, 570, 250), (575, 210, 600, 240), (600, 208, 680, 240), (675, 212, 702, 245),
        (690, 225, 725, 262), (708, 215, 735, 245), (745, 205, 780, 245), (775, 250, 800, 285),
        (795, 215, 835, 260), (845, 222, 880, 265), (885, 235, 925, 275), (935, 240, 970, 275),
        (935, 260, 970, 300), (958, 240, 990, 280), (980, 220, 1010, 260), (1010, 232, 1042, 268),
        (1015, 250, 1050, 290), (1035, 235, 1065, 268), (1055, 245, 1090, 280), (1075, 248, 1110, 285),
        (1135, 215, 1225, 300), (1225, 265, 1260, 305), (1280, 268, 1315, 305), (1315, 262, 1350, 300),
        (1325, 268, 1375, 320),
    ],
    "02_local_5.jpg": [],  # sin personas visibles (verificado a 2x)
    "03_local_6.jpg": [  # trabajadores zona 201
        (370, 575, 430, 640), (395, 705, 505, 800), (980, 700, 1045, 780),
    ],
    "04_local_7.jpg": [  # trabajadores zona 201
        (265, 465, 320, 550), (330, 650, 470, 760), (620, 275, 665, 330), (790, 275, 835, 320),
        (835, 280, 875, 330), (870, 285, 915, 335), (985, 325, 1040, 390), (1110, 400, 1180, 475),
        (1170, 445, 1245, 535), (1280, 560, 1355, 645), (1245, 635, 1335, 720),
    ],
    "05_local_8.jpg": [(515, 845, 560, 900)],
    "06_local_9.jpg": [(595, 725, 650, 800), (262, 740, 310, 800), (225, 755, 275, 810), (205, 690, 290, 745)],
    "07_local_10.jpg": [],  # sin personas visibles (verificado)
}

# --- carteles con precio no verificado (pedido de Neko): solo desenfoque fuerte, rectangular
PRICE_SIGNS = {
    "02_local_5.jpg": [(655, 762, 728, 808)],
    "05_local_8.jpg": [(812, 990, 965, 1100)],
}

def blur_boxes(im, boxes, r=14):
    im = im.copy()
    for (x1, y1, x2, y2) in boxes:
        reg = im.crop((x1, y1, x2, y2))
        reg = reg.resize((max(1, reg.width // 10), max(1, reg.height // 10)), Image.BILINEAR).resize(reg.size, Image.BILINEAR)
        im.paste(reg.filter(ImageFilter.GaussianBlur(r)), (x1, y1))
    return im

# --- recortes 9:16 (x, y, w, h) en la foto original -----------------------------------
CROPS = {
    "01a_calle-carga":    ("01_local_4.jpg", (400, 0, 366, 650)),
    "01b_calle-multitud": ("01_local_4.jpg", (610, 0, 366, 650)),   # termina en x=976, antes de la bolsa de terceros
    "02_primer-piso-pasillo": ("02_local_5.jpg", (150, 0, 900, 1600)),
    "03_escalera-201":    ("03_local_6.jpg", (150, 0, 900, 1600)),
    "04_zona-mayorista-201": ("04_local_7.jpg", (560, 0, 675, 1200)),
    "04b_estantes-201":   ("04_local_7.jpg", (405, 150, 340, 605)),  # recorte de estantes (preferido por Neko); ampliacion 3,2x

    "05_letrero-aji":     ("05_local_8.jpg", (220, 0, 900, 1600)),
    "06_ingreso-mayor-2do-piso": ("06_local_9.jpg", (100, 0, 900, 1600)),
    "07_almacen":         ("07_local_10.jpg", (450, 0, 675, 1200)),
}

def anonymize(im, boxes, block=7):
    im = im.copy()
    for (x1, y1, x2, y2) in boxes:
        pad = int(max(x2 - x1, y2 - y1) * .12)
        x1, y1 = max(0, x1 - pad), max(0, y1 - pad)
        x2, y2 = min(im.width, x2 + pad), min(im.height, y2 + pad)
        reg = im.crop((x1, y1, x2, y2))
        bw, bh = max(1, (x2 - x1) // block), max(1, (y2 - y1) // block)
        pix = reg.resize((bw, bh), Image.BILINEAR).resize(reg.size, Image.NEAREST)
        pix = pix.filter(ImageFilter.GaussianBlur(block * .6))
        mask = Image.new("L", reg.size, 0)
        ImageDraw.Draw(mask).ellipse((0, 0, reg.width - 1, reg.height - 1), fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(max(1, block * .35)))
        reg.paste(pix, (0, 0), mask)
        im.paste(reg, (x1, y1))
    return im

def grade(im):
    """Correccion suave y comun: balance de grises parcial (35 %), contraste +6 %, saturacion +8 %, calidez leve."""
    st = ImageStat.Stat(im)
    r, g, b = st.mean
    m = (r + g + b) / 3
    k = .35
    lut = []
    for ch_mean in (r, g, b):
        f = 1 + k * (m / ch_mean - 1)
        lut.extend(min(255, int(i * f)) for i in range(256))
    im = im.point(lut)
    warm = [min(255, int(i * 1.015)) for i in range(256)] + list(range(256)) + [int(i * .985) for i in range(256)]
    im = im.point(warm)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.08)
    return im

def to_916(im, box):
    x, y, w, h = box
    c = im.crop((x, y, x + w, y + h)).resize((W, H), Image.LANCZOS)
    return c.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))

def main():
    os.makedirs(OUT, exist_ok=True)
    cache = {}
    for name, (src, box) in CROPS.items():
        if src not in cache:
            im = Image.open(os.path.join(SRC, src)).convert("RGB")
            im = ImageOps.exif_transpose(im)
            im = blur_boxes(im, PRICE_SIGNS.get(src, []))
            cache[src] = grade(anonymize(im, FACES[src]))
        to_916(cache[src], box).save(os.path.join(OUT, f"{name}_1080x1920.jpg"), quality=93, subsampling=0)

    # 01: fuente para paneo horizontal (alto 1920) hasta x=990, sin la bolsa de terceros
    pano = cache["01_local_4.jpg"]
    strip = pano.crop((0, 0, 990, 650))
    sw = round(990 * H / 650)
    strip.resize((sw, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)).save(
        os.path.join(OUT, f"01p_calle-paneo-fuente_{sw}x{H}.jpg"), quality=92, subsampling=0)

    # 01c: panoramica enmarcada (x 0-990, sin la bolsa de terceros) sobre fondo desenfocado
    full = pano.crop((0, 0, 990, 650))
    bg = full.resize((round(990 * H / 650), H), Image.LANCZOS)
    bx = (bg.width - W) // 2
    bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(.62)
    band = full.resize((W, round(650 * W / 990)), Image.LANCZOS)
    bg.paste(band, (0, (H - band.height) // 2))
    bg.save(os.path.join(OUT, "01c_calle-panoramica-enmarcada_1080x1920.jpg"), quality=93, subsampling=0)

if __name__ == "__main__":
    main()
