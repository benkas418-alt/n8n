"""D146: pack the rendered mascot frames into WebP sprite sheets for the sign-in page.

Usage: python3 pack_sheets.py <frames_dir> <out_dir> [height]
<frames_dir> holds idle/, drop/, recover/ and win/ with 000.png, 001.png, ...
All frames share one crop (the union of every clip), so the player never jumps.
Writes <clip>.webp (frames left to right, top to bottom) and mascot.json.
"""

import json
import sys
from pathlib import Path

from PIL import Image

CLIPS = ("idle", "drop", "recover", "win")
COLS = 8


def clean(im):
    """Drop the faint haze the shadow catcher leaves over the whole floor; keep the real shadow."""
    a = im.getchannel("A").point(lambda v: 0 if v < 26 else v)
    im.putalpha(a)
    return im


def main() -> None:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    height = int(sys.argv[3]) if len(sys.argv) > 3 else 360
    frames = {c: [clean(Image.open(p).convert("RGBA")) for p in sorted((src / c).glob("*.png"))] for c in CLIPS}
    box = None
    for imgs in frames.values():
        for im in imgs:
            b = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
            if b:
                box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    pad = 6
    w0, h0 = frames["idle"][0].size
    box = (max(0, box[0] - pad), max(0, box[1] - pad), min(w0, box[2] + pad), min(h0, box[3] + pad))
    scale = height / (box[3] - box[1])
    fw, fh = round((box[2] - box[0]) * scale), height
    out.mkdir(parents=True, exist_ok=True)
    meta = {"w": fw, "h": fh, "cols": COLS, "fps": 24, "clips": {}}
    total = 0
    for c, imgs in frames.items():
        rows = -(-len(imgs) // COLS)
        sheet = Image.new("RGBA", (fw * COLS, fh * rows), (0, 0, 0, 0))
        for i, im in enumerate(imgs):
            sheet.alpha_composite(im.crop(box).resize((fw, fh), Image.LANCZOS), ((i % COLS) * fw, (i // COLS) * fh))
        path = out / f"{c}.webp"
        sheet.save(path, "WEBP", quality=72, alpha_quality=60, method=6)
        meta["clips"][c] = {"n": len(imgs), "file": f"mascot/{c}.webp"}
        total += path.stat().st_size
        print(f"{c}: {len(imgs)} frames, {path.stat().st_size // 1024} KB")
    (out / "mascot.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(f"frame {fw}x{fh}, total {total // 1024} KB")


if __name__ == "__main__":
    main()
