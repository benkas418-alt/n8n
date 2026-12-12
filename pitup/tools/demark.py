# Remove a watermark from a clip by rebuilding the pixels under it (no blur, no box).
# The founder has the creators' consent; he asked that their watermarks be rebuilt, not blurred (12 Dec.).
# 1) inside the given box, find the watermark pixels: bright, low-saturation, and present on most frames (static overlay);
# 2) grow that mask a little and rebuild it on every frame with OpenCV inpainting (Telea), from the pixels around it.
# usage: python3 -I demark.py in.mp4 out.mp4 x y w h [min_V=185] [presence=0.6]
import sys, subprocess, numpy as np, cv2
src, dst = sys.argv[1], sys.argv[2]
x, y, w, h = map(int, sys.argv[3:7])
VMIN = int(sys.argv[7]) if len(sys.argv) > 7 else 185
PRES = float(sys.argv[8]) if len(sys.argv) > 8 else 0.6
cap = cv2.VideoCapture(src); fps = cap.get(5); W, H = int(cap.get(3)), int(cap.get(4))
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
hits = np.zeros((h, w), np.float32)
for f in frames:
    hsv = cv2.cvtColor(f[y:y + h, x:x + w], cv2.COLOR_BGR2HSV)
    hits += ((hsv[..., 2] >= VMIN) & (hsv[..., 1] <= 70)).astype(np.float32)
core = (hits / max(len(frames), 1) >= PRES).astype(np.uint8) * 255
mask = np.zeros((H, W), np.uint8)
mask[y:y + h, x:x + w] = cv2.dilate(core, np.ones((9, 9), np.uint8), iterations=2)
print("masked pixels:", int((mask > 0).sum()), "frames:", len(frames))
cv2.imwrite(dst + ".mask.png", mask)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
for f in frames:
    enc.stdin.write(cv2.inpaint(f, mask, 7, cv2.INPAINT_TELEA).tobytes())
enc.stdin.close(); enc.wait()
