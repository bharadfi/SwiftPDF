"""Builds SwiftPDF's logo and icon files from swift-logo-source.jpg (the owner's own image).

The slate background is keyed out to transparency, the artwork is centred on a square canvas and
the icon set is written:  swift-logo.png (512), ../app-icon/swiftpdf-1024.png, swiftpdf-256.png,
swiftpdf.ico (16-256) and the Linux hicolor PNGs.
Run from this folder:  python make-icons.py
"""
import io
import numpy as np
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "app-icon"

src = Image.open(HERE / "swift-logo-source.jpg").convert("RGB")
a = np.asarray(src).astype(np.float32)
bg = np.median(np.concatenate([a[:20, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3), a[-20:, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)]), axis=0)
dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
alpha = np.clip((dist - 14.0) / 26.0, 0.0, 1.0)
# Un-premultiply the colour against the background so edges do not keep a dark halo.
rgb = np.where(alpha[..., None] > 0.02, (a - bg * (1 - alpha[..., None])) / np.maximum(alpha[..., None], 0.02), a)
rgba = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)
img = Image.fromarray(rgba, "RGBA")
box = img.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()
art = img.crop(box)
side = int(max(art.size) * 1.12)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(art, ((side - art.width) // 2, (side - art.height) // 2), art)


def size(n):
    return canvas.resize((n, n), Image.LANCZOS)


size(512).save(HERE / "swift-logo.png", optimize=True)
size(1024).save(OUT / "swiftpdf-1024.png", optimize=True)
size(256).save(OUT / "swiftpdf-256.png", optimize=True)
size(256).save(OUT / "swiftpdf.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
for n in (16, 24, 32, 48, 64, 128, 256, 512):
    d = OUT / "hicolor" / f"{n}x{n}" / "apps"
    d.mkdir(parents=True, exist_ok=True)
    size(n).save(d / "app.swiftpdf.SwiftPdf.png", optimize=True)
print("wrote", box, side)
