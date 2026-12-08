"""Build step: fetch the hero photo and produce images/hero.jpg + images/hero-clean.jpg (turbines removed).
Usage: python3 make_images.py <out_dir> [local_source_image]"""
import sys, io, os, urllib.request
import numpy as np
from PIL import Image
from scipy import ndimage as nd

SRC_URL = "https://cdn.prod.website-files.com/67f47e9d32c964656aa14d8f/682beb2819f01de6e0590975_f64005b1-e0d5-46f8-97ac-e41d5de7fccd.webp"
out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
if len(sys.argv) > 2:
    img = Image.open(sys.argv[2]).convert("RGB")
else:
    req = urllib.request.Request(SRC_URL, headers={"User-Agent": "Mozilla/5.0"})
    img = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")
img = img.resize((1080, 718)) if img.size != (1080, 718) else img
im = np.asarray(img).astype(np.float32)

# 1) median-based removal of thin dark structures inside turbine regions
lum = im.mean(axis=2)
bg = np.stack([nd.median_filter(im[..., c], size=(9, 41)) for c in range(3)], -1)
bg2 = np.stack([nd.median_filter(im[..., c], size=(41, 9)) for c in range(3)], -1)
best = np.where((bg.mean(2) > bg2.mean(2))[..., None], bg, bg2)
mask = lum < best.mean(2) - 10
region = np.zeros_like(mask)
for x0, y0, x1, y1 in [(290, 170, 520, 676), (455, 480, 650, 676), (530, 560, 640, 676), (30, 585, 80, 676)]:
    region[y0:y1, x0:x1] = True
mask &= region
mask = nd.binary_dilation(mask, iterations=2) & region
c1 = im.copy(); c1[mask] = best[mask]
blr = np.stack([nd.gaussian_filter(c1[..., c], 2) for c in range(3)], -1)
m2 = nd.binary_dilation(mask, iterations=2)
c1[m2] = blr[m2]
c1 = np.round(c1.clip(0, 255))

# 2) interpolate across towers and the nacelle
src = c1.copy(); out = c1.copy()
def hinterp(x0, x1, y0, y1, pad=5):
    a = x0 - pad; b = x1 + pad
    for y in range(y0, y1):
        L = src[y, a - 2:a + 1].mean(0); R = src[y, b:b + 3].mean(0)
        for x in range(a + 1, b):
            t = (x - a) / (b - a); out[y, x] = L * (1 - t) + R * t
for x0, x1, y0, y1 in [(447, 465, 395, 672), (527, 540, 512, 672), (566, 575, 560, 672), (583, 595, 580, 672), (600, 608, 590, 672), (52, 58, 590, 672)]:
    hinterp(x0, x1, y0, y1)
def vinterp(x0, x1, y0, y1, pad=4):
    a = y0 - pad; b = y1 + pad
    for x in range(x0, x1):
        T = src[a - 2:a + 1, x].mean(0); B = out[b:b + 3, x].mean(0)
        for y in range(a + 1, b):
            t = (y - a) / (b - a); out[y, x] = T * (1 - t) + B * t
vinterp(436, 490, 355, 400)
m = np.zeros(out.shape[:2], bool)
for x0, x1, y0, y1 in [(440, 472, 350, 672), (520, 547, 505, 672), (559, 615, 555, 672), (45, 65, 585, 672)]:
    m[y0:y1, x0:x1] = True
bl = np.stack([nd.gaussian_filter(out[..., c], 1.0) for c in range(3)], -1)
out[m] = bl[m]

img.save(os.path.join(out_dir, "hero.jpg"), quality=80, optimize=True, progressive=True)
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(os.path.join(out_dir, "hero-clean.jpg"), quality=80, optimize=True, progressive=True)
print("images written to", out_dir)
