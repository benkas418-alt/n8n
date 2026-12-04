# tablet and laptop screens built from the real app screenshots (no invented UI)
import sys
from PIL import Image, ImageDraw, ImageFilter
T, ICON = sys.argv[1], sys.argv[2]
def shot(name, w, h):
    im = Image.open(f"{T}/{name}.jpg").convert("RGB")
    if name == "mekor":   # the shop banner shows club sponsors: blurred, no big-brand logo on screen
        band = (0, 330, im.width, 640); im.paste(im.crop(band).filter(ImageFilter.GaussianBlur(28)), band[:2])
    ch = round(im.width * h / w)
    return im.crop((0, 0, im.width, ch)).resize((w, h), Image.LANCZOS)
tab = Image.new("RGB", (2048, 1536), (228, 233, 240))
tab.paste(shot("market", 1020, 1536), (0, 0)); tab.paste(shot("rdc", 1020, 1536), (1028, 0))
tab.save(f"{T}/tablet.jpg", quality=93)
lap = Image.new("RGB", (2560, 1600), (245, 248, 251)); d = ImageDraw.Draw(lap)
d.rectangle((0, 0, 2560, 84), fill=(255, 255, 255)); d.line((0, 84, 2560, 84), fill=(222, 228, 236), width=2)
ic = Image.open(ICON).convert("RGBA"); ic = ic.resize((round(ic.width * 52 / ic.height), 52)); lap.paste(ic, (40, 16), ic)
x = 40
for n in ("market", "mekor", "rdc"):
    lap.paste(shot(n, 813, 1480), (x, 104)); x += 813 + 20
lap.save(f"{T}/laptop.jpg", quality=93)
tp = Image.new("RGB", (1660, 2350), (245, 248, 251)); tp.paste(shot("rdc", 1660, 2350), (0, 0)); tp.save(f"{T}/tablet_p.jpg", quality=93)
