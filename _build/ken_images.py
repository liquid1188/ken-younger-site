"""Process the files Ken emailed (Dec 3, 2026) into site images. HEIC files are converted with sips first."""
import os, subprocess
from PIL import Image, ImageOps
SRC = os.path.expanduser("~/Downloads")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img")


def heic(name):
    jpg = f"/tmp/{name}.jpg"
    subprocess.run(["sips", "-s", "format", "jpeg", os.path.join(SRC, name + ".heic"), "--out", jpg], check=True, capture_output=True)
    return ImageOps.exif_transpose(Image.open(jpg))


def save(im, name, w, q=82):
    im = im.convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name), quality=q, optimize=True, progressive=True)
    print(name, im.size)


op = lambda n: Image.open(os.path.join(SRC, n))
wrap = op("IMG_7009.jpeg"); W, H = wrap.size
save(wrap.crop((int(W * 0.5195), 0, W, H)), "the-final-turn-cover.jpg", 1250, 88)
save(op("IMG_7112.jpeg"), "el-giro-final-cover.jpg", 1250, 88)
save(op("IMG_7109.jpeg"), "hero-road.jpg", 2400, 78)
save(op("IMG_6914.jpeg").crop((90, 290, 1615, 1945)), "race-airman-1969.jpg", 1000)
s = heic("IMG_6946"); w, h = s.size
save(s.crop((int(w * .19), int(h * .08), int(w * .82), int(h * .83))), "race-phan-rang-1969.jpg", 1000)
save(op("IMG_6909.png").rotate(90, expand=True), "race-crash-1969.jpg", 1200)
save(op("2DE6390B-520A-4B54-BC74-B1E45C2E59BB.png"), "race-airmen-1969.jpg", 1200)
r = heic("IMG_6942"); w, h = r.size
save(r.crop((int(w * .16), int(h * .095), int(w * .86), int(h * .62))), "race-runner-1983.jpg", 1100)
save(op("IMG_6802.png"), "race-bottles.jpg", 900)
save(op("IMG_6800.png"), "race-nightstand.jpg", 900)
jc = op("1E980043-FA48-46EB-9DD5-0DBD479F3B48.png"); w, h = jc.size
save(jc.crop((10, 10, int(w * .494), h - 10)), "race-jesus-child.jpg", 900)
save(jc.crop((int(w * .506), 10, w - 10, h - 10)), "race-crucifixion.jpg", 900)
save(op("IMG_7056.png"), "race-madonna.jpg", 800)
