# Soft glow for the lit string lights: pale halo -> see-through warm light (Vi 30/11, same idea as fix_candle_halo.py).
import numpy as np
from PIL import Image
from scipy.ndimage import label, gaussian_filter, distance_transform_edt, binary_fill_holes, binary_dilation
G = '/home/tam/agents/vi/games/little-sill'
a = np.array(Image.open(f'{G}/src/ga_bulbs_on_hard_halo.png').convert('RGBA')).astype(float)
a[:14, 150:220, 3] = 0       # stray crumb of the next drawing
P = 30; a = np.pad(a, ((0, P), (0, 0), (0, 0)))
mn = a[..., :3].min(2)
free = (a[..., 3] < 40) | (mn > 175)
lab, n = label(free)
ids = set(np.unique(lab[(a[..., 3] < 40)])) - {0}
halo = np.isin(lab, list(ids))
m = gaussian_filter(halo.astype(float), .7)
lit = (~halo) & (a[..., 0] > 225) & (a[..., 2] < 225)       # the warm bulbs themselves
glow = gaussian_filter(lit.astype(float), 13); glow = np.clip(glow / glow.max() * 1.25, 0, 1) * 190
out = a.copy()
out[..., :3] = a[..., :3] * (1 - m[..., None]) + np.array([255, 214, 130]) * m[..., None]
out[..., 3] = a[..., 3] * (1 - m) + glow * m
out = out[:-P]
Image.fromarray(out.clip(0, 255).astype('uint8')).save(f'{G}/assets/ga_bulbs_on.png')
bg = Image.new('RGBA', out.shape[1::-1], (30, 60, 110, 255)); bg.alpha_composite(Image.open(f'{G}/assets/ga_bulbs_on.png'))
import sys; bg.resize((bg.width * 2, bg.height * 2)).save(sys.argv[1])
