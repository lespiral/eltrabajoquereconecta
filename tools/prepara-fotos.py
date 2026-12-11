#!/usr/bin/env python3
"""Converteix les fotos del doc 90 (Drive › Imatges per a la web) a webp amb srcset a src/img/fotos/ i escriu data/images.json.
Ús: python3 -I tools/prepara-fotos.py <carpeta-amb-els-jpg-descarregats>  (cada fitxer s'identifica pel nom original, veure NOMS)."""
import json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "img" / "fotos"
# nom net → (fitxer original del Drive, amplades)
HEAD = [480, 720, 960, 1600]
CARD = [480, 720]
OFFER = [480, 900]  # doc 91: targetes de «Propuestas» (≈900 px, ≤120 KB)
NOMS = {
    "park-path": ("Person_standing_at_park_path_427aa0ee_2K.jpg", HEAD),
    "river-bench": ("Person_sitting_by_river_d7b19248_2K.jpg", HEAD),
    "women-walking": ("curs-cura-collectiva_dones.jpg", HEAD),
    "park-bench": ("portada_parc.jpg", HEAD),
    "farm-track": ("Person_walking_at_farm_track_2174653c_2K.jpg", CARD),
    "article-sostenir": ("elara-articles-sostenir-el-mon.jpg", CARD),
    "article-facilito": ("elara-articles-facilito-tqr.jpg", CARD),
    "cafe-terrace": ("Person_sitting_at_café_terrace_c238e7c7_2K.jpg", CARD),
    "bus-stop": ("People_waiting_at_bus_stop_c9566236_2K.jpg", CARD),
    "offer-room": ("People_sitting_in_community_room_56dc123b_2K.jpg", OFFER),
    "offer-coffee": ("Four_people_having_coffee_break_ce716df7_2K.jpg", OFFER),
    "offer-talk": ("People_having_serious_conversation_7e57b461_2K.jpg", OFFER),
}
src = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
info = {}
for name, (orig, widths) in NOMS.items():
    im = Image.open(src / orig).convert("RGB")
    W, H = im.size
    got = []
    for w in widths:
        if w > W:
            continue
        h = round(H * w / W)
        im.resize((w, h), Image.LANCZOS).save(OUT / f"{name}-{w}.webp", "WEBP", quality=74, method=6)
        got.append(w)
    info[name] = {"widths": got, "ratio": [W, H]}
(ROOT / "data" / "images.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print({k: v["widths"] for k, v in info.items()})
