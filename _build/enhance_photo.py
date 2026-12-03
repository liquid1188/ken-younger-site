"""Enhance Ken's author photo: crop out the blurred padding, Real-ESRGAN x4, blend with a plain
enlargement so skin keeps natural texture, add fine grain and a light sharpen.
Usage: python enhance_photo.py SRC WEIGHTS OUT  (crop box is given as fractions of the square source)"""
import sys, numpy as np, torch
from PIL import Image, ImageFilter
from spandrel import ModelLoader

src, weights, out = sys.argv[1:4]
im = Image.open(src).convert("RGB")
W, H = im.size
box = (round(W * 78 / 600), round(H * 128 / 600), round(W * 522 / 600), round(H * 470 / 600))
inner = im.crop(box)
model = ModelLoader().load_from_file(weights).eval()
x = torch.from_numpy(np.array(inner)).permute(2, 0, 1).float().div(255).unsqueeze(0)
with torch.no_grad():
    y = model(x)
up = Image.fromarray((y.squeeze(0).permute(1, 2, 0).clamp(0, 1).numpy() * 255).round().astype("uint8"))
plain = inner.resize(up.size, Image.LANCZOS)
mix = Image.blend(plain, up, 0.68)
arr = np.asarray(mix).astype(float)
arr += np.random.default_rng(7).normal(0, 2.2, arr.shape[:2])[..., None]
mix = Image.fromarray(arr.clip(0, 255).astype("uint8")).filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))
w, h = mix.size
mix = mix.crop((int(w * .02), 0, int(w * .98), int(h * .975)))
mix.save(out, quality=90, optimize=True, progressive=True)
print(mix.size)
