# Rebuild the parts of the PitUp "signature" logo animation (the arrow slides into the P), 13 Dec.
# The first logo_split.py lived in the scratchpad and was lost; this version is kept in the repo.
# From the white icon (800 x 900, the arrow is the empty shape inside the P) it writes, on a 1500 x 1900 canvas:
#   p_solid.png     the P with the arrow filled in (the page cuts the arrow out of it with a moving CSS mask)
#   arrow_white.png the arrow alone, white
#   mask_out.png    white outside the P: the arrow is drawn white only there, while it is still outside the P
#   icon_final.png  the finished logo at the same place: swap it in when the arrow lands, so no thin edge stays
#                   where the two moving masks meet
# usage: python3 logo_split2.py <icon_white.png> <out dir>
import sys, os
import numpy as np
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
CW, CH, SC, OX, OY = 1500, 1900, 1.3, 230, 180      # canvas, icon scale, icon offset on the canvas

ic = Image.open(src).convert("RGBA")
ic = ic.resize((round(ic.width * SC), round(ic.height * SC)), Image.LANCZOS)
# the arrow = the empty part of the icon inside a generous zone (head box + shaft), closed by the line
# (0,900)-(290,636) that shuts the P stem; alpha is kept so the edges stay smooth
ZONES = [[(140, 140), (600, 140), (600, 590), (140, 590)], [(330, 255), (0, 900), (290, 636), (520, 330)]]
am = Image.new("L", ic.size, 0); d = ImageDraw.Draw(am)
for z in ZONES: d.polygon([(x * SC, y * SC) for x, y in z], fill=255)
zone = np.array(am).astype(np.float32) / 255
ia = np.array(ic)[:, :, 3].astype(np.float32) / 255
arrow = zone * (1 - ia)
solid = np.maximum(ia, zone)

def canvas(alpha):
    c = Image.new("RGBA", (CW, CH), (255, 255, 255, 0))
    a = Image.fromarray((alpha * 255 + .5).astype(np.uint8))
    c.paste(Image.new("RGBA", ic.size, (255, 255, 255, 255)), (OX, OY), a)
    return c

canvas(solid).save(f"{out}/p_solid.png")
canvas(arrow).save(f"{out}/arrow_white.png")
full = np.zeros((CH, CW), np.float32); full[OY:OY + ic.height, OX:OX + ic.width] = solid
mo = Image.new("RGBA", (CW, CH), (255, 255, 255, 0)); mo.putalpha(Image.fromarray(((1 - full) * 255 + .5).astype(np.uint8)))
mo.save(f"{out}/mask_out.png")
canvas(ia).save(f"{out}/icon_final.png")
print("ok", ic.size)
