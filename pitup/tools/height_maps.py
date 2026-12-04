# Height map for a closed relief mesh: depth (Depth Anything) times a soft falloff to the silhouette, so front and back meet at the edge.
import sys, numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter
d_dir = sys.argv[1]
for name in sys.argv[2:]:
    im = Image.open(f"{d_dir}/{name}.png"); a = np.array(im.split()[3]) > 128
    d = np.array(Image.open(f"{d_dir}/{name}_d.png")).astype(np.float32) / 65535
    dist = distance_transform_edt(a); R = .06 * max(im.size)   # rounding radius at the edge, 6 % of the size
    fall = np.sqrt(np.clip(dist / R, 0, 1) * (2 - np.clip(dist / R, 0, 1)))   # quarter circle: a rounded edge
    h = gaussian_filter((.35 + .65 * d) * fall, 2) * a
    Image.fromarray((np.clip(h, 0, 1) * 65535).astype(np.uint16)).save(f"{d_dir}/{name}_h.png"); print(name, round(float(h.max()), 2))
