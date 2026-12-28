#!/usr/bin/env python3
"""Dibuixa la imatge de la pràctica guiada 3 (doc 99): tres cercles que es creuen, amb un punt daurat al centre.
Ús: python3 -I tools/dibuixa-practica-3.py   (cal Playwright i /usr/bin/google-chrome)
Escriu a src/img/practicas/: las-tres-historias-1200.webp, -600.webp (targeta 3:2) i -og.jpg (1200x630, per compartir).
Colors del doc: #01315b, #c9764f i #557e4c a l'0,6 d'opacitat; punt #e2c668; fons #e1e9f1."""
import io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "src" / "img" / "practicas"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "las-tres-historias"


def svg(w, h, k, cy):
    """k = escala dels cercles; cy = centre vertical de la figura."""
    R, d = 230 * k, 100 * k
    cx = w / 2
    pts = [(cx, cy - d * 0.95), (cx - d, cy + d * 0.78), (cx + d, cy + d * 0.78)]
    cols = ["#01315b", "#c9764f", "#557e4c"]
    c = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R:.1f}" fill="{col}" fill-opacity="0.6"/>' for (x, y), col in zip(pts, cols))
    cyc = sum(p[1] for p in pts) / 3
    dot = f'<circle cx="{cx:.1f}" cy="{cyc:.1f}" r="{26 * k:.1f}" fill="#e2c668" stroke="#ffffff" stroke-width="{5 * k:.1f}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#e1e9f1"/>{c}{dot}</svg>'


def shot(page, w, h, k, cy):
    page.set_viewport_size({"width": w, "height": h})
    page.set_content(f'<html><body style="margin:0">{svg(w, h, k, cy)}</body></html>')
    return Image.open(io.BytesIO(page.screenshot(type="png", clip={"x": 0, "y": 0, "width": w, "height": h}))).convert("RGB")


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page()
    card = shot(pg, 1200, 800, 1.0, 430)
    og = shot(pg, 1200, 630, 0.80, 325)
    b.close()

card.save(OUT / f"{BASE}-1200.webp", "WEBP", quality=82, method=6)
card.resize((600, 400), Image.LANCZOS).save(OUT / f"{BASE}-600.webp", "WEBP", quality=82, method=6)
og.save(OUT / f"{BASE}-og.jpg", "JPEG", quality=88, optimize=True, progressive=True)
print("fet")
