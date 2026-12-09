"""Ampliacion con grilla rotulada para ubicar caras a mano (uso interno de revision)."""
import sys
from PIL import Image, ImageDraw, ImageFont
def grid(src, box, out, scale=3, step=20):
    im = Image.open(src).convert("RGB").crop(box)
    im = im.resize((im.width*scale, im.height*scale), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
    except Exception: f = None
    x0, y0 = box[0], box[1]
    for x in range((x0//step+1)*step, box[2], step):
        X = (x-x0)*scale; d.line([(X,0),(X,im.height)], fill=(0,255,255), width=1)
        d.rectangle([X+1,1,X+36,17], fill=(0,0,0)); d.text((X+3,2), str(x), fill=(255,255,0), font=f)
    for y in range((y0//step+1)*step, box[3], step):
        Y = (y-y0)*scale; d.line([(0,Y),(im.width,Y)], fill=(0,255,255), width=1)
        d.rectangle([1,Y+1,36,Y+17], fill=(0,0,0)); d.text((3,Y+2), str(y), fill=(255,255,0), font=f)
    im.save(out)
if __name__ == "__main__":
    a = sys.argv
    grid(a[1], tuple(map(int, a[2].split(","))), a[3], int(a[4]) if len(a) > 4 else 3, int(a[5]) if len(a) > 5 else 20)
