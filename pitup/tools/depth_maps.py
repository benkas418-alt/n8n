# Depth map for each cutout (Depth Anything V2 Small, Apache-2.0), saved as 16-bit PNG next to a copy of the RGBA image.
import sys, numpy as np, torch
from PIL import Image
from transformers import pipeline
out = sys.argv[1]; files = sys.argv[2:]
pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
for f in files:
    im = Image.open(f).convert("RGBA"); name = f.split("/")[-1][:-4]
    rgb = Image.new("RGB", im.size, (235, 235, 235)); rgb.paste(im, mask=im.split()[3])
    d = np.array(pipe(rgb)["predicted_depth"].squeeze().numpy() if hasattr(pipe(rgb)["predicted_depth"], "numpy") else pipe(rgb)["depth"], dtype=np.float32)
    d = np.array(Image.fromarray(d).resize(im.size, Image.BICUBIC)); a = np.array(im.split()[3]) > 128
    lo, hi = np.percentile(d[a], 2), np.percentile(d[a], 98); d = np.clip((d - lo) / (hi - lo), 0, 1); d[~a] = 0
    Image.fromarray((d * 65535).astype(np.uint16)).save(f"{out}/{name}_d.png"); im.save(f"{out}/{name}.png")
    print(name, im.size)
