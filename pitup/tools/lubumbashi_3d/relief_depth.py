# Estimate a relative depth map for a cut-out product photo (Depth Anything V2 small, ONNX).
# usage: python depth.py in.png out_depth.png   -> 16-bit depth, near = bright, masked by the photo alpha
import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
MODEL = "/tmp/claude-0/s/190715635837/scratchpad/depth/da2s.onnx"
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
W, H = im.size
rgb = Image.new("RGB", im.size, (128, 128, 128)); rgb.paste(im, mask=im.split()[3])
S = 518
x = np.asarray(rgb.resize((S, S), Image.BICUBIC), np.float32) / 255.0
x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
x = x.transpose(2, 0, 1)[None].astype(np.float32)
sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])
d = sess.run(None, {sess.get_inputs()[0].name: x})[0].squeeze()
d = np.asarray(Image.fromarray(d.astype(np.float32)).resize((W, H), Image.BICUBIC))
a = np.asarray(im.split()[3], np.float32) / 255.0
m = a > 0.5
lo, hi = np.percentile(d[m], 2), np.percentile(d[m], 98)
d = np.clip((d - lo) / (hi - lo + 1e-6), 0, 1)
# soften the edge so the silhouette rolls back instead of ending in a wall
edge = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(W, H) / 60)), np.float32) / 255
d = d * 0.75 + 0.25
d = d * np.clip(edge * 1.6 - 0.3, 0, 1) * a
Image.fromarray((d * 65535).astype(np.uint16)).save(dst)
print("ok", dst, W, H)
