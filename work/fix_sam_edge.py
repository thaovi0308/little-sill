# Vi's glass of nước sâm was cropped on its left rim: rebuild that edge from the mirrored right side (Vi's sheet touched the border).
import numpy as np, sys
from PIL import Image
G = '/home/tam/agents/vi/games/little-sill'
im = Image.open(f'{G}/src/sea_sam_cut.png').convert('RGBA'); w, h = im.size
a = np.array(im); rows = a[int(h * .82):int(h * .93), :, 3] > 120
xs = np.nonzero(rows.any(0))[0]; c = (xs.min() + xs.max()) / 2
P = max(0, int(round((w - 1 - c) - c))); W = w + P
flip = np.array(im.transpose(Image.FLIP_LEFT_RIGHT))
base = Image.new('RGBA', (W, h)); base.paste(im, (P, 0))
m = Image.new('RGBA', (W, h)); m.paste(im.transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
k = np.clip((P + 3 - np.arange(W)) / 6, 0, 1)[None, :, None]
top = np.ones((h, 1, 1))
k = k * top
out = np.array(base).astype(float) * (1 - k) + np.array(m).astype(float) * k
Image.fromarray(out.clip(0, 255).astype('uint8')).save(f'{G}/assets/sea_sam.png'); print(w, h, c, P)
o = Image.open(f'{G}/assets/sea_sam.png'); bg = Image.new('RGBA', o.size, (200, 190, 170, 255)); bg.alpha_composite(o); bg.save(sys.argv[1])
