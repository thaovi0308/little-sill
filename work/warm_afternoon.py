"""Warm 'late afternoon sun' grade for a season day view (Vi 03/12: winter Chiều nắng looked like a misty morning).
Less haze (contrast + dehaze), golden light from the upper left, peach sky near the horizon."""
import numpy as np
from PIL import Image

def warm_afternoon(img, k=1.0):
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255
    h, w = a.shape[:2]
    # dehaze: pull the milky floor down and stretch
    lo = np.percentile(a, 2, axis=(0, 1)); hi = np.percentile(a, 99.5, axis=(0, 1))
    a = np.clip((a - lo * 0.85 * k) / (hi - lo * 0.85 * k), 0, 1)
    # gentle S-curve for depth
    a = a + 0.18 * k * (a - a ** 2) * (2 * a - 1) * -1 + 0.0
    a = np.clip(0.5 + (a - 0.5) * (1 + 0.12 * k), 0, 1)
    # golden light: soft-light blend of a warm gradient, strongest top-left
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.clip(1.15 - (xx / w * 0.55 + yy / h * 0.75), 0, 1)[..., None]
    warm = np.array([1.0, 0.70, 0.38], np.float32)
    over = 0.5 + (warm - 0.5) * g * 0.9 * k
    soft = np.where(over < 0.5, 2 * a * over + a ** 2 * (1 - 2 * over), 2 * a * (1 - over) + np.sqrt(a) * (2 * over - 1))
    a = a * (1 - 0.75 * k) + soft * 0.75 * k
    # sky and distant haze (bright, low saturation): sunlit peach/gold instead of misty blue
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4); lum = a.mean(2)
    haze = (np.clip((lum - 0.45) / 0.4, 0, 1) * np.clip(1 - sat / 0.45, 0, 1))[..., None]
    sky = np.clip(1 - yy / (h * 0.55), 0, 1)[..., None]            # upper part: sky gets a top-down glow
    glow = np.array([1.0, 0.86, 0.66], np.float32) * (0.92 + 0.08 * lum[..., None])
    a = a * (1 - haze * 0.55 * k) + glow * haze * 0.55 * k
    peach = np.array([0.98, 0.80, 0.62], np.float32)
    a = a * (1 - sky * haze * 0.25 * k) + peach * sky * haze * 0.25 * k
    # overall warm white balance + a touch more colour
    a = a * np.array([1.06, 1.0, 0.88]) ** k
    grey = a.mean(2, keepdims=True); a = grey + (a - grey) * (1 + 0.15 * k)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

if __name__ == '__main__':
    import sys
    warm_afternoon(Image.open(sys.argv[1])).save(sys.argv[2], quality=92)
