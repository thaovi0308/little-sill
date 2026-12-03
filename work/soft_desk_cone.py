# Vi 03/12: the light cone under the green desk lamp (bookshop_desk) had hard, cut-off edges and read like a sheet of paper.
# Fade the cone's alpha softly away from the lamp axis and towards its edges. Source kept in src/bookshop_desk_orig.png.
import numpy as np, cv2
from PIL import Image
im = np.array(Image.open('src/bookshop_desk_orig.png').convert('RGBA')).astype(float)
H, W = im.shape[:2]; r, g, b, a = (im[..., i] for i in range(4))
yy, xx = np.mgrid[0:H, 0:W]
cone = (r > 185) & (g > 180) & (b < r - 12) & (yy < 132) & (yy > 42) & (xx < 215) & (a > 0)
cone = cv2.morphologyEx(cone.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
half = 18 + (yy - 28).clip(0) * 0.62
w = (1 - ((xx - 92) / half) ** 2).clip(0, 1) ** 0.9 * 0.85
w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), 6)
na = a.copy(); na[cone] = a[cone] * w[cone]
na = np.where(cone, cv2.GaussianBlur(na.astype(np.float32), (0, 0), 2.5), na)
im[..., 3] = na
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save('assets/bookshop_desk.png'); print('cone px', cone.sum())
