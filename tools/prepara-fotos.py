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
OFFER = [640, 1280]  # doc 93: targetes de «Propuestas» (640 i 1280 px)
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
    "offer-taller": ("Adults_sitting_in_community_room_75786065.jpg", OFFER),
    "offer-grupo": ("Adults_attending_therapy_group_m…_ec98c734.jpg", OFFER),  # el nom del Drive porta el punt suspensiu literal
    "offer-individual": ("Two_adults_sitting_in_therapy_94dd84c7.jpg", OFFER),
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
