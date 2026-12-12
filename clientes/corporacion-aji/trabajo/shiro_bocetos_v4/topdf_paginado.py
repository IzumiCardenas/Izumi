"""PDF liviano de los bocetos: captura de pagina completa (PNG) -> paginas JPEG -> PDF con Pillow.
Uso: python3 topdf_paginado.py captura.png salida.pdf [alto_pagina_px]
Corta cada pagina en la fila mas "lisa" (fondo) cercana al alto objetivo, para no partir piezas."""
import sys, io
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = im.size
target = int(sys.argv[3]) if len(sys.argv) > 3 else round(W * 1.414)
g = np.asarray(im.convert("L"), dtype=np.int16)
rowvar = g.std(axis=1)  # 0 = fila de fondo liso de lado a lado
pages, y = [], 0
while y < H:
    if H - y <= target * 1.2:
        pages.append((y, H)); break
    lo, hi = y + int(target * .55), min(H - 1, y + int(target * 1.2))
    win = rowvar[lo:hi]
    # filas lisas (std < 1.5): la mas cercana al alto objetivo; si no hay, la de menor textura
    smooth = np.where(win < 1.5)[0]
    if len(smooth):
        cut = lo + int(smooth[np.argmin(np.abs(smooth + lo - (y + target)))])
    else:
        cut = lo + int(np.argmin(win))
    pages.append((y, cut)); y = cut
imgs = []
for a, b in pages:
    p = im.crop((0, a, W, b))
    buf = io.BytesIO(); p.save(buf, "JPEG", quality=72, optimize=True, progressive=True)
    imgs.append(Image.open(io.BytesIO(buf.getvalue())))
imgs[0].save(out, "PDF", save_all=True, append_images=imgs[1:], resolution=144)
print(len(pages), "paginas", [b - a for a, b in pages])
