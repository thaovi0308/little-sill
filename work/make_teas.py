# Tea colours (Vi 30/11, "pha trà theo ý thích"): recolour the liquid of Vi's tea_top (seen from above) and tea (cup on the desk).
import numpy as np, colorsys
from PIL import Image
G = '/home/tam/agents/vi/games/little-sill/assets'
COL = {'daisy': (238, 184, 74), 'green': (176, 190, 96), 'black': (168, 76, 40), 'lavender': (186, 160, 212), 'ginger': (222, 160, 66),
       'jasmine': (226, 222, 170), 'bpea': (74, 92, 190), 'violet': (150, 92, 186)}
def recol(a, m, c):
    lum = a[..., :3] @ [.3, .59, .11]; ref = np.median(lum[m > .5]); k = (lum / ref)[..., None]
    c = np.array(c, float); base = np.where(k < 1, c * k, c + (255 - c) * np.clip((k - 1) * 1.6, 0, 1))
    return a[..., :3] * (1 - m[..., None]) + base * m[..., None]
top = np.array(Image.open(f'{G}/tea_top.png').convert('RGBA')).astype(float); h, w = top.shape[:2]; yy, xx = np.mgrid[:h, :w]
orange = (top[..., 0] - top[..., 2] > 35) & (np.hypot(xx - w * .475, yy - h * .495) < w * .34)
ys, xs = np.nonzero(orange); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2
mt = np.clip((r + 1 - np.hypot(xx - cx, yy - cy)) / 2, 0, 1)
def stick(im, name, n_pos, size):
    f = Image.open(f'{G}/{name}.png').convert('RGBA'); f = f.crop(f.getbbox())
    for px, py, ang in n_pos:
        g = f.copy(); g.thumbnail((size, size)); g = g.rotate(ang, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(g, (int(cx + px * r - g.width / 2), int(cy + py * r - g.height / 2)))
for k in ('daisy', 'green', 'black', 'lavender', 'ginger'):
    o = top.copy(); o[..., :3] = recol(top, mt, COL[k]); im = Image.fromarray(o.clip(0, 255).astype('uint8'))
    if k == 'daisy': stick(im, 'pf_daisy', [(-.38, -.2, 10), (.3, -.42, 60), (.2, .38, 130)], 74)
    if k == 'lavender': stick(im, 'pf_lavender', [(-.05, .02, -58)], 190)
    im.save(f'{G}/tt_{k}.png')
side = np.array(Image.open(f'{G}/tea.png').convert('RGBA')).astype(float); h, w = side.shape[:2]; yy, xx = np.mgrid[:h, :w]
ex, ey, rx, ry = 106.5, 59, 88.5, 24.5     # liquid ellipse
d = ((xx - ex) / rx) ** 2 + ((yy - ey) / ry) ** 2
ms = np.clip((1.02 - d) / .06, 0, 1)
for k, c in COL.items():
    o = side.copy()
    if k == 'daisy': continue                # Vi's own cup already is the daisy tea
    if k == 'jasmine': o[..., :3] = recol(side, ms, c)      # keep the little flowers
    else:
        sh = 1.06 - .2 * np.clip(d, 0, 1) ** 2 - .10 * np.clip((ey - yy) / ry, 0, 1)
        sh += .16 * np.exp(-(((xx - ex + 30) / 26) ** 2 + ((yy - ey - 8) / 3.2) ** 2)) + .12 * np.exp(-(((xx - ex - 38) / 20) ** 2 + ((yy - ey + 7) / 2.6) ** 2))
        fill = np.clip(np.array(c, float) * sh[..., None], 0, 255)
        o[..., :3] = side[..., :3] * (1 - ms[..., None]) + fill * ms[..., None]
    Image.fromarray(o.clip(0, 255).astype('uint8')).save(f'{G}/tc_{k}.png')
