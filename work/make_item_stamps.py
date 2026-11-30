# Ink stamps for three keepsakes (feather, brass button, pastel tube): duotone drawing inside the ring of Vi's paw stamp.
import numpy as np, sys
from PIL import Image
G = '/home/tam/agents/vi/games/little-sill'
ring = np.array(Image.open(f'{G}/assets/st_paw.png').convert('RGBA')).astype(float)
h, w = ring.shape[:2]; yy, xx = np.mgrid[:h, :w]
ring[np.hypot(xx - w / 2, yy - h / 2) < w * .405, 3] = 0
INK = {'feather': (84, 110, 122), 'button': (150, 104, 48), 'tube': (70, 118, 158)}
for k, ink in INK.items():
    im = Image.open(f'{G}/assets/k_{k}.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox())
    if k == 'tube' and im.width > im.height: im = im.rotate(0, expand=True)
    s = .62 * w / max(np.hypot(*im.size) * .86, 1); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a = np.array(im).astype(float); lum = a[..., :3] @ [.3, .59, .11]
    m = a[..., 3] > 60; lo, hi = np.percentile(lum[m], [3, 92]); t = np.clip((lum - lo) / (hi - lo), 0, 1)
    out = np.zeros((h, w, 4)); out[..., :3] = ink
    al = (1 - t) ** .8 * 215 + 38
    ox, oy = (w - im.width) // 2, (h - im.height) // 2
    out[oy:oy + im.height, ox:ox + im.width, 3] = al * (a[..., 3] / 255)
    r = ring[..., 3]; out[..., 3] = np.maximum(out[..., 3], r)
    Image.fromarray(out.clip(0, 255).astype('uint8')).save(f'{G}/assets/st_{k}.png')
