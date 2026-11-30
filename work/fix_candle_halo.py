# Soft warm halo for the lit candle: the hard white blob baked around the flame becomes a see-through glow (Vi 30/11).
import numpy as np
from PIL import Image
from scipy.ndimage import label, gaussian_filter
G = '/home/tam/agents/vi/games/little-sill'
a = np.array(Image.open(f'{G}/src/candle_on_hard_halo.png').convert('RGBA')).astype(float)
h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]
open_ = ((a[..., 3] < 20) | (a[..., :3].min(2) > 150)) & (yy < 104)
open_ &= ~((yy > 62) & (xx > 14) & (xx < w - 14))       # the jar's mouth stays
lab, _ = label(open_); halo = lab == lab[0, 0]
halo = halo & (yy < 104)
for l in set(np.unique(lab[0])) - {0}: halo |= lab == l
halo |= (a[..., 3] < 20)
halo |= (yy > 48) & (yy < 70) & ((xx < 12) | (xx > w - 8))
halo |= (yy >= 70) & (yy < 104) & ((xx < 9) | (xx > w - 10)) & (a[..., :3].min(2) > 170)
# corners beside the jar's mouth: outside the rim ellipse / neck
halo |= (yy < 74) & (yy > 50) & (((xx - 64) / 50.5) ** 2 + ((yy - 73) / 12) ** 2 > 1) & ~((abs(xx - 65) < 13) & (yy < 70))
halo |= (yy >= 74) & (yy < 92) & ((xx < 14) | (xx > 116)) & (a[..., :3].min(2) > 170)
m = gaussian_filter(halo.astype(float), .7)
r = np.hypot(xx - 65, (yy - 58)) / 64
g = np.clip(1 - r, 0, 1) ** 1.3 * 205 * (yy < 110)
out = a.copy()
out[..., :3] = a[..., :3] * (1 - m[..., None]) + np.array([255, 218, 140]) * m[..., None]
out[..., 3] = a[..., 3] * (1 - m) + g * m
Image.fromarray(out.clip(0, 255).astype('uint8')).save(f'{G}/assets/candle_on.png')
