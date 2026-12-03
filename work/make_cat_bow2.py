# Vi 03/12: Bánh Quy in "Nơ đỏ" wore the bow AND the blue bandana (her drawing in cat_acc.jpg), which looked odd.
# Rebuild cat_sit_bow / cat_sleep_bow from the bell-collar drawings with Vi's red bow (acc_bow) tied over the bell.
# Run after work/cut_cat_acc.py + work/cut_cat_bell2.py (they would write the old bandana versions back).
import numpy as np, cv2
from PIL import Image
A = 'assets/'
bow = Image.open(A + 'acc_bow.png').convert('RGBA')
def tie(src, out, cx, cy, w, bell):
    im = Image.open(A + src).convert('RGBA')
    a = np.array(im); m = np.zeros(a.shape[:2], np.uint8)   # paint the bell out first (an ellipse x0,y0,x1,y1), the bow sits on the collar
    x0, y0, x1, y1 = bell; cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 255, -1)
    a[..., :3] = cv2.inpaint(np.ascontiguousarray(a[..., :3]), m, 5, cv2.INPAINT_TELEA)
    a[..., 3] = cv2.inpaint(np.ascontiguousarray(a[..., 3]), m, 5, cv2.INPAINT_TELEA); im = Image.fromarray(a)
    b = bow.resize((w, round(bow.height * w / bow.width)), Image.LANCZOS)
    im.alpha_composite(b, (round(cx - b.width / 2), round(cy - b.height * .42)))
    im.save(A + out); print(out, im.size)
tie('cat_sit_bell2.png', 'cat_sit_bow.png', 50, 96, 54, (36, 99, 64, 128))
tie('cat_sleep_bell.png', 'cat_sleep_bow.png', 296, 466, 150, (268, 452, 350, 560))

# icon for the tray's default choice (Bánh Quy's own blue bandana): the bandana cut out of cat_sit by colour
im = np.array(Image.open(A + 'cat_sit.png').convert('RGBA')).astype(int)
r, g, b, al = (im[..., i] for i in range(4))
m = ((b >= r - 6) & (al > 60)).astype(np.uint8)
m[:95] = 0; m[250:] = 0
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m); keep = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
m = cv2.dilate((lab == keep).astype(np.uint8), np.ones((3, 3), np.uint8))
out = im.copy(); out[..., 3] = np.where(m > 0, al, 0)
ic = Image.fromarray(out.astype(np.uint8)); ic = ic.crop(ic.getbbox()); ic.save(A + 'acc_bandana.png'); print('acc_bandana', ic.size)
