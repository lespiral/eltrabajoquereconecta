#!/usr/bin/env python3
"""Imatges per compartir (og:image, 1200x630) de cada pràctica i cada article, ES i CA (doc 104).
Composició de les dels apunts: panell blau #01315b a l'esquerra (etiqueta, ratlla daurada, títol, logo + marca + secció) i foto a la dreta.
Tipografia: Montserrat (títol 800, resta 700) i Lato 700, les de la web (src/fonts).
Llegeix data/site.json i data/ca/site.json (targetes de resources.practices i resources.articles): l'etiqueta és la de la targeta,
el títol és el de la pàgina, la foto és la de la targeta i el punt de focus és el camp «focus» (p. ex. "57% 50%").
Escriu src/img/compartir/<id>-<llengua>.jpg (menys de 300 KB). CONTINGUT NOU: afegeix la targeta a site.json i torna a executar l'script;
després posa "og": {"file": "compartir/<id>-<llengua>.jpg", "alt": "..."} a la pàgina o a l'article.
Ús: python3 -I tools/genera-og-targeta.py     (cal Playwright, /usr/bin/google-chrome i Pillow)"""
import json, io, base64, html
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "img" / "compartir"; OUT.mkdir(parents=True, exist_ok=True)
PH_W = 610   # amplada de la foto (≈ 590 px; un pèl més perquè a «Las tres historias» es vegin sencers l'home i les dues veïnes)
LANGS = {"es": (ROOT/"data", "El Trabajo que Reconecta", "Recursos · Prácticas", "Recursos · Artículos"),
         "ca": (ROOT/"data"/"ca", "El Treball que Reconnecta", "Recursos · Pràctiques", "Recursos · Articles")}

def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))

def photo_data_uri(img, focus):
    im = Image.open(img).convert("RGB"); W, H = im.size
    w = round(H * PH_W / 630); fx = float(focus.split("%")[0]) / 100
    x0 = min(max(round(fx * W - w / 2), 0), W - w)
    im = im.crop((x0, 0, x0 + w, H)).resize((PH_W, 630), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=92); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

HTML = """<html><head><meta charset="utf-8"><style>
@font-face{font-family:M;src:url(file://%(f)s/montserrat-800.woff);font-weight:800}
@font-face{font-family:M;src:url(file://%(f)s/montserrat-700.woff);font-weight:700}
@font-face{font-family:L;src:url(file://%(f)s/lato-700.woff);font-weight:700}
body{margin:0;width:1200px;height:630px;background:#01315b;position:relative;overflow:hidden}
.ph{position:absolute;right:0;top:0;width:%(pw)dpx;height:630px;background:url(%(img)s) center/cover}
.t{position:absolute;left:52px;top:56px;width:%(tw)dpx;color:#fff}
.k{font:700 19px/1.4 M;letter-spacing:.06em;color:#cfe0d2;text-transform:uppercase}
.bar{width:72px;height:5px;background:#e2c668;margin:24px 0 32px}
h1{font:800 %(fs)dpx/1.16 M;margin:0;letter-spacing:-.01em}
.b{position:absolute;left:52px;bottom:44px;display:flex;align-items:center;gap:18px;color:#fff}
.b img{width:54px;height:54px;border-radius:50%%;background:#fff;padding:9px;box-sizing:border-box}
.b b{font:700 23px/1.2 M;display:block}.b span{font:700 18px/1.4 L;color:#cfe0d2}
</style></head><body><div class=ph></div><div class=t><div class=k>%(k)s</div><div class=bar></div><h1>%(t)s</h1></div>
<div class=b><img src="file://%(logo)s"><div><b>%(brand)s</b><span>%(s)s</span></div></div></body></html>"""

def items():
    for lang, (d, brand, sp, sa) in LANGS.items():
        site = load(d / "site.json")["resources"]
        for it in site["practices"]["items"]:
            page = load(d / "pages" / f"{it['page']}.json")
            yield lang, it["page"], it["label"], page["title"], ROOT/"src"/"img"/f"{it['photo']['src']}-{it['photo']['widths'][-1]}.webp", it["photo"].get("focus", "50% 50%"), brand, sp
        for it in site["articles"]["items"]:
            art = load(d / "articles" / f"{it['article']}.json")
            yield lang, it["article"], it["label"], art["title"], ROOT/"src"/"img"/"articles"/f"{load(ROOT/'data'/'articles'/(it['article']+'.json'))['image']['file']}.jpg", it.get("focus", "50% 50%"), brand, sa

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1200, "height": 630}); tmp = OUT / "_tmp.html"
    for lang, ident, label, title, img, focus, brand, sub in items():
        n = len(title); fs = 50 if n < 40 else 42 if n < 60 else 36
        tmp.write_text(HTML % dict(f=str(ROOT/"src"/"fonts"), pw=PH_W, tw=1200-PH_W-90, img=photo_data_uri(img, focus), k=html.escape(label), t=html.escape(title),
                       s=html.escape(sub), brand=html.escape(brand), fs=fs, logo=str(ROOT/"src"/"img"/"logo-icona.png")), encoding="utf-8")
        pg.goto("file://" + str(tmp)); pg.wait_for_timeout(500)
        png = pg.screenshot(type="png"); im = Image.open(io.BytesIO(png)).convert("RGB")
        for q in (88, 84, 80, 76, 72):
            im.save(OUT / f"{ident}-{lang}.jpg", "JPEG", quality=q, optimize=True, progressive=True)
            if (OUT / f"{ident}-{lang}.jpg").stat().st_size < 290_000: break
        print(f"{ident}-{lang}.jpg", (OUT / f"{ident}-{lang}.jpg").stat().st_size // 1024, "KB q", q)
    tmp.unlink(); b.close()
