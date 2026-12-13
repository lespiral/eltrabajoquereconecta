#!/usr/bin/env python3
"""Prepara les imatges de les pràctiques guiades (docs 96 i 97) a src/img/practicas/.
Ús: python3 -I tools/prepara-practica.py <foto.jpg> [nom-base]
   - pràctica 1 (doc 96): Woman_waiting_at_bus_stop_7feaa811.jpg  → nom-base «elegir-la-vida» (per defecte)
   - pràctica 2 (doc 97): Woman_holding_phone_in_kitchen_3e1b2350.jpg → nom-base «con-los-ojos-abiertos»
(Drive › Elara Social › Claude IA - Web en castellà de Camins d'Esperança [Activa] › Imatges per a la web.)
- Targeta de Recursos: 3:2 (1200x800 i 600x400, WebP), retallada centrada en la dona (centre horitzontal al 49 % de l'amplada).
- Imatge per compartir (og:image): 1200x630, JPEG; amplada completa, retall vertical centrat."""
import sys
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "src" / "img" / "practicas"
OUT.mkdir(parents=True, exist_ok=True)
im = Image.open(sys.argv[1]).convert("RGB")
W, H = im.size
BASE = sys.argv[2] if len(sys.argv) > 2 else "elegir-la-vida"
CX = 0.49 * W
# 3:2, alçada completa
cw = round(H * 3 / 2)
left = min(max(round(CX - cw / 2), 0), W - cw)
card = im.crop((left, 0, left + cw, H))
for w in (1200, 600):
    card.resize((w, round(w * 2 / 3)), Image.LANCZOS).save(OUT / f"{BASE}-{w}.webp", "WEBP", quality=72, method=6)
# og: 1200x630, amplada completa
oh = round(W * 630 / 1200)
top = (H - oh) // 2
im.crop((0, top, W, top + oh)).resize((1200, 630), Image.LANCZOS).save(OUT / f"{BASE}-og.jpg", "JPEG", quality=84, optimize=True, progressive=True)
print("fet", W, H, "retall targeta x", left, "-", left + cw, "; og y", top, "-", top + oh)
