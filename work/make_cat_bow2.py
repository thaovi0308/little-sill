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
