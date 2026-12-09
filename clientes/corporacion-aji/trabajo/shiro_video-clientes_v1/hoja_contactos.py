"""Hoja de contactos de las fotos procesadas (revision interna)."""
import os, glob
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "fotos")
fs = sorted(f for f in glob.glob(os.path.join(D, "*_1080x1920.jpg")))
tw, th, cols, lab = 270, 480, 5, 44
rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (tw + 16) + 16, rows * (th + lab + 16) + 70), (35, 31, 28))
d = ImageDraw.Draw(sheet)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
d.text((16, 18), "Corporacion AJI - fotos reales 9:16 procesadas (caras anonimizadas) - uso interno", fill=(255, 255, 255), font=ImageFont.truetype(B, 22))
f2 = ImageFont.truetype(B, 15)
for i, f in enumerate(fs):
    r, c = divmod(i, cols); x = 16 + c * (tw + 16); y = 70 + r * (th + lab + 16)
    sheet.paste(Image.open(f).resize((tw, th), Image.LANCZOS), (x, y))
    d.text((x, y + th + 6), os.path.basename(f).replace("_1080x1920.jpg", ""), fill=(250, 220, 120), font=f2)
out = os.path.join(D, "hoja-contactos_fotos_v1.png"); sheet.save(out); print(out, sheet.size)
