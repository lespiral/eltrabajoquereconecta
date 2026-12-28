#!/usr/bin/env python3
"""Genera la web estàtica d'El Trabajo que Reconecta a la carpeta docs/.

Ús:  python3 build.py          (PREVIEW=1 per deixar passar les marques [Per confirmar] en una vista prèvia local)

Mateixa filosofia que les webs d'Elara i de Camins (dades en JSON, plantilles Jinja, un sol full d'estils),
però aquí la llengua base és el CASTELLÀ (a l'arrel) i el català va sota /ca/.

- data/site.json: nom, adreça pública, menú, contacte, peu i textos de la interfície (castellà).
  data/ca/site.json només porta el que canvia en català.
- data/pages/<nom>.json: una pàgina per fitxer. La versió catalana és data/ca/pages/<nom>.json (el mateix nom de fitxer
  les vincula; cada llengua té el seu "slug"). L'inici és la pàgina amb "home": true (slug buit).
- data/articles/<nom>.json i data/practices/<nom>.json: una peça per fitxer, amb la seva pàgina. Només es publiquen
  les que porten "approved": true (les ha aprovat l'Aleix).
- data/site.json, "publish": {"url", "index"}: l'adreça pública i si la web ha de sortir als cercadors.
  Variable d'entorn SITE_URL per canviar l'adreça en una vista prèvia (p. ex. https://lespiral.github.io/eltrabajoquereconecta/).
"""
import json, os, re, shutil, sys, time, unicodedata
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xesc
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape

ROOT = Path(__file__).resolve().parent
DATA, SRC, OUT = ROOT / "data", ROOT / "src", ROOT / "docs"
PENDENT = re.compile(r"\[(?:PENDENT|PENDIENTE|Per confirmar)[^\]]*\]")
SECTION_TYPES = {"text", "cards", "steps", "note", "cta", "list", "articles", "profile", "stages", "loop", "origin", "compare", "quote", "moves", "elara", "caminos", "resources", "resgrid", "offers", "mirada", "team", "contact", "apunts"}
COLLECTIONS = {"articles": "article", "practices": "practice"}
errors, warnings = [], []


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


BOLD = re.compile(r"\*\*(.+?)\*\*")
ITAL = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
MARK = re.compile(r"==(.+?)==")


def bold(v):
    """**text** → negreta, *text* → cursiva i ==text== → frase subratllada (<mark class="clau">), a qualsevol text (recorre llistes i diccionaris)."""
    if isinstance(v, str):
        if "*" not in v and "==" not in v:
            return v
        return Markup(MARK.sub(r'<mark class="clau">\1</mark>', ITAL.sub(r"<em>\1</em>", BOLD.sub(r"<strong>\1</strong>", str(escape(v))))))
    if isinstance(v, list):
        return [bold(x) for x in v]
    if isinstance(v, dict):
        return {k: (bold(x) if k not in ("id", "type", "href", "style", "slug") else x) for k, x in v.items()}
    return v


LINK = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")


def inline(v):
    """Text d'un article: [text](adreça) → enllaç, a més de la cursiva i la negreta."""
    if not LINK.search(v):
        return bold(v)
    t = LINK.sub(r'<a href="\2" rel="noopener">\1</a>', str(escape(v)))
    return Markup(ITAL.sub(r"<em>\1</em>", BOLD.sub(r"<strong>\1</strong>", t)))


def merge(base, over):
    out = dict(base)
    for k, v in over.items():
        out[k] = merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
    return out


def read(f):
    return json.loads(f.read_text(encoding="utf-8"))


site0 = read(DATA / "site.json")
SITE_URL = (os.environ.get("SITE_URL") or site0["publish"]["url"]).rstrip("/") + "/"
NOINDEX = not site0["publish"].get("index", False)
BASE = urlparse(SITE_URL).path or "/"

# Llengües: la primera és la base (a l'arrel); les altres, sota el seu prefix. x-default → la base.
LANGS = {
    "es": {"prefix": "", "data": DATA, "locale": "es_ES", "short": "ES", "name": "Castellano"},
    "ca": {"prefix": "ca/", "data": DATA / "ca", "locale": "ca_ES", "short": "CA", "name": "Català"},
}
BASE_LANG = next(iter(LANGS))
LANGS = {k: v for k, v in LANGS.items() if k == BASE_LANG or (v["data"] / "site.json").exists()}

MESES = {
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "ca": ["gener", "febrer", "març", "abril", "maig", "juny", "juliol", "agost", "setembre", "octubre", "novembre", "desembre"],
}


def fecha_larga(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    mes = MESES[lang][m - 1]
    if lang == "ca":
        return f"{d} {'d’' if mes[0] in 'ao' else 'de '}{mes} de {y}"
    return f"{d} de {mes} de {y}"


def prepare_sections(sections, where):
    ids = []
    for i, s in enumerate(sections or []):
        t = s.get("type")
        if t not in SECTION_TYPES:
            errors.append(f"{where}: la secció {i + 1} té un tipus desconegut ({t!r}). Tipus possibles: {', '.join(sorted(SECTION_TYPES))}")
            continue
        s["id"] = s.get("id") or (slugify(s["title"]) if s.get("title") else f"seccion-{i + 1}")
        ids.append(s["id"])
        for k in list(s):
            if k not in ("id", "type", "style"):
                s[k] = bold(s[k])
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errors.append(f"{where}: seccions amb el mateix id {sorted(dup)}")
    return sections or []


def load_lang(lang):
    d = LANGS[lang]["data"]
    site = site0 if lang == BASE_LANG else merge(site0, read(d / "site.json"))
    pages = {}
    for f in sorted((d / "pages").glob("*.json")):
        p = read(f)
        p["stem"] = f.stem
        p["file"] = str(f.relative_to(ROOT))
        if p.get("home"):
            p["slug"] = ""
        else:
            p.setdefault("slug", f.stem)
        p["sections"] = prepare_sections(p.get("sections"), p["file"])
        pages[f.stem] = p
    items = {c: {} for c in COLLECTIONS}
    for c in COLLECTIONS:
        for f in sorted((d / c).glob("*.json")) if (d / c).exists() else []:
            a = read(f)
            a["stem"], a["file"], a["coll"] = f.stem, str(f.relative_to(ROOT)), c
            a.setdefault("slug", f.stem)
            if not a.get("approved"):
                warnings.append(f"{a['file']}: no es publica (falta \"approved\": true, l'aprovació de l'Aleix)")
                continue
            validate_item(a)
            items[c][f.stem] = a
    return site, pages, items


def validate_item(a):
    w = a["file"]
    for k in ("title", "description", "body"):
        if not a.get(k):
            errors.append(f"{w}: falta «{k}»")
    if a["coll"] == "articles":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(a.get("date", ""))):
            errors.append(f"{w}: «date» ha de ser AAAA-MM-DD")
    else:  # pràctica guiada: font i atribució, durada, etapa de l'Espiral, advertiment sensible al trauma i pas següent
        for k in ("duration", "source", "attribution", "warning", "next_step"):
            if not a.get(k):
                errors.append(f"{w}: una pràctica guiada ha de portar «{k}»")
        if a.get("stage") not in (1, 2, 3, 4):
            errors.append(f"{w}: «stage» ha de ser 1, 2, 3 o 4 (etapa de l'Espiral)")
    a["body"] = [inline(b) if isinstance(b, str) else ({"sign": inline(b["sign"])} if "sign" in b else b) for b in a.get("body", [])]
    for b in a["body"]:
        if isinstance(b, dict) and "figure" in b:
            b["figure"]["caption"] = inline(b["figure"]["caption"])
    a["words"] = sum(len(b.split()) for b in a["body"] if isinstance(b, str))


IMAGES = read(DATA / "images.json")   # fotos (tools/prepara-fotos.py): amplades disponibles i proporció
raw = {lang: load_lang(lang) for lang in LANGS}
if errors:
    print("No s'ha generat la web. Cal arreglar:", *("- " + e for e in errors), sep="\n")
    sys.exit(1)


def url_path(lang, coll, a):
    """Camí d'una pàgina sense barra final: castellà a l'arrel, català sota ca/."""
    pre = LANGS[lang]["prefix"]
    if coll == "pages":
        return (pre + a["slug"]).strip("/")
    seg = raw[lang][0]["collections"][coll]["slug"]
    return f"{pre}{seg}/{a['slug']}"


def library_path(lang):
    return (LANGS[lang]["prefix"] + raw[lang][0]["library"]["slug"]).strip("/")


def alternates(lang, kind, stem):
    out = []
    for l, L in LANGS.items():
        coll = "pages" if kind in ("pages", "home") else kind
        src = raw[l][1] if coll == "pages" else raw[l][2][coll]
        ok = stem in src
        path = url_path(l, coll, src[stem]) if ok else ""
        out.append({"lang": l, "short": L["short"], "name": L["name"], "current": l == lang, "missing": not ok, "path": path + "/" if path else ""})
    return out


class Ctx:
    pass


def make_env(lang):
    env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
    env.filters["rich"] = bold

    def linkify(text, links, aroot, pp):
        """Text pla amb enllaços interns a trossos concrets (FAQ de la pràctica); el text visible no canvia: és el mateix del JSON-LD."""
        out = str(escape(text))
        for l in links or []:
            href = l["href"] if l.get("href") else aroot + (pp[l["page"]] + (("#" + l["anchor"]) if l.get("anchor") else ""))
            t = str(escape(l["text"]))
            if t not in out:
                errors.append(f"linkify: no trobo «{l['text']}» a «{text[:40]}…»")
                continue
            out = out.replace(t, f'<a href="{escape(href)}">{t}</a>', 1)
        return Markup(out)
    env.filters["linkify"] = linkify
    return env


ENVS = {l: make_env(l) for l in LANGS}
# Enllaços als articles reals (per a les targetes de Recursos): stem → títol i adreça
ART_LINKS = {l: {} for l in LANGS}
PAGES = []          # (url, {lang: url}) per al sitemap
SEEN = {}           # (lang, title) i (lang, description) → fitxer, per detectar duplicats
OUT_PAGES = []      # per a llms.txt
REDIRECTS = []      # (adreça antiga, adreça nova)
pending = 0


def nav_for(lang):
    site, pages, items = raw[lang]
    nav = []
    for n in site["nav"]:
        if n["page"] in pages:
            p = pages[n["page"]]
            path = url_path(lang, "pages", p)
            nav.append({"title": p.get("nav_title") or p["title"], "path": path + "/" if path else "", "key": n["page"]})
    return nav


def pagepaths(lang):
    """stem → camí (amb barra final) de cada pàgina, per als enllaços entre pàgines."""
    pages = raw[lang][1]
    return {k: (url_path(lang, "pages", p) + "/").lstrip("/") for k, p in pages.items()}


def legal_for(lang):
    site, pages, items = raw[lang]
    pp = pagepaths(lang)
    return [{"title": pages[k].get("legal_title") or pages[k]["title"], "path": pp[k]} for k in site["footer"].get("legal", []) if k in pages]


def jsonld_for(lang, site, kind, obj, canonical, title, description, stem=None):
    logo = {"@type": "ImageObject", "url": SITE_URL + "assets/img/logo-icona.png", "width": 320, "height": 320}
    org = {"@type": "Organization", "@id": SITE_URL + "#organization", "name": site["name"], "url": SITE_URL, "logo": logo}
    if site.get("contact", {}).get("email"):
        org["email"] = site["contact"]["email"]
    # Aleix com a entitat única (mateix @id en castellà i en català); la seva pàgina és «quien-soy»
    me_id = SITE_URL + pagepaths(BASE_LANG).get("quien-soy", "") + "#aleix"
    me_url = SITE_URL + pagepaths(lang).get("quien-soy", "")
    person = {"@type": "Person", "@id": me_id, "name": site["author"], "url": me_url}
    out = []
    if kind == "home":
        out.append({"@context": "https://schema.org", "@graph": [
            {"@type": "WebSite", "@id": SITE_URL + "#website", "name": site["name"], "url": SITE_URL, "inLanguage": lang, "description": site["description"],
             "publisher": {"@id": SITE_URL + "#organization"}}, org]})
        return out
    if obj.get("jsonld") == "practice":
        # Pràctica guiada (doc 96): Article + BreadcrumbList + FAQPage; només amb el que es veu a la pàgina (la FAQ és la mateixa, paraula per paraula)
        P = obj["practice"]
        g = {"@context": "https://schema.org", "@type": "Article", "headline": obj.get("h1") or title, "description": description, "inLanguage": lang,
             "author": person, "publisher": org, "mainEntityOfPage": canonical, "datePublished": obj["published"], "dateModified": obj["modified"],
             "image": SITE_URL + "assets/img/" + obj["og"]["file"]}
        home = raw[lang][1]["inicio"].get("nav_title") or site["name"]
        crumbs = [(home, SITE_URL + LANGS[lang]["prefix"]), (site["library"]["title"], SITE_URL + library_path(lang) + "/"), (obj.get("h1") or title, canonical)]
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in P["faq"]["items"]]}
        return [g, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}, faq]
    if kind in ("articles", "practices"):
        g = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": description, "inLanguage": lang,
             "author": person, "publisher": org, "mainEntityOfPage": canonical}
        if obj.get("date"):
            g["datePublished"] = obj["date"]
        if obj.get("image"):
            g["image"] = SITE_URL + f"assets/img/articles/{obj['image']['file']}.jpg"
        out.append(g)
    elif stem == "quien-soy":
        out.append({"@context": "https://schema.org", "@type": "ProfilePage", "name": title, "description": description, "inLanguage": lang, "url": canonical,
                    "isPartOf": {"@id": SITE_URL + "#website"},
                    "mainEntity": {"@type": "Person", "@id": me_id, "name": site["author"], "url": canonical, "description": description}})
    else:
        out.append({"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": description, "inLanguage": lang, "url": canonical, "isPartOf": {"@type": "WebSite", "name": site["name"], "url": SITE_URL}})
    # Ruta de navegació: Inici › (Recursos ›) pàgina
    crumbs = [(site["name"], SITE_URL + LANGS[lang]["prefix"])]
    if kind in ("articles", "practices"):
        crumbs.append((site["library"]["title"], SITE_URL + library_path(lang) + "/"))
    crumbs.append((title, canonical))
    out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    return out


def render(lang, template, path, kind, stem, title, description, obj=None, **ctx):
    global pending
    site = raw[lang][0]
    depth = len([p for p in path.split("/") if p])
    pre = len([p for p in LANGS[lang]["prefix"].split("/") if p])
    aroot = "../" * depth or "./"
    root = "../" * (depth - pre) or "./"
    canonical = None if path.endswith(".html") else SITE_URL + (path + "/" if path else "")
    alts = alternates(lang, kind, stem) if canonical and len(LANGS) > 1 and stem is not None else []
    for a in alts:
        a["url"] = SITE_URL + a["path"]
        a["href"] = aroot + a["path"]
    # una pàgina noindex no s'anuncia com a alternativa d'idioma (el selector d'idioma continua funcionant)
    for a in alts:
        coll = "pages" if kind in ("pages", "home") else kind
        src = raw[a["lang"]][1] if coll == "pages" else raw[a["lang"]][2][coll]
        a["noindex"] = bool(src.get(stem, {}).get("noindex"))
    default = next((a for a in alts if a["lang"] == BASE_LANG and not a["missing"] and not a["noindex"]), None)
    ld = jsonld_for(lang, site, kind, obj or {}, canonical, title, description, stem) if canonical else []
    ld_json = [Markup(json.dumps(x, ensure_ascii=False).replace("</", "<\\/")) for x in ld]
    full_title = (obj or {}).get("tab_title") or (f"{title} · {site['name']}" if title != site["name"] else site["name"])
    env = ENVS[lang]
    env.globals.update(site=site, lang=lang, locale=LANGS[lang]["locale"], noindex=NOINDEX, version=str(int(time.time())), nav=nav_for(lang), legal=legal_for(lang), pp=pagepaths(lang), art_links=ART_LINKS[lang], images=IMAGES)
    o = obj or {}
    if o.get("og"):      # imatge pròpia de la pàgina (doc 96): 1200x630
        og_url, og_h, og_alt = SITE_URL + "assets/img/" + o["og"]["file"], 630, o["og"]["alt"]
    elif o.get("image"):
        og_url, og_h, og_alt = SITE_URL + f"assets/img/articles/{o['image']['file']}.jpg", 675, o["image"]["alt"]
    else:
        og_url, og_h, og_alt = SITE_URL + f"assets/img/og-{lang}.jpg", 630, None
    out = env.get_template(template).render(root=root, aroot=aroot, canonical=canonical, alts=alts, default_alt=default, page_title=full_title,
                                            page_description=description, ld=ld_json, feed_url=SITE_URL + LANGS[lang]["prefix"] + "feed.xml", section_key=ctx.pop("section_key", None), kind=kind,
                                            library_href=library_path(lang) + "/", og=og_url if canonical else None, og_alt=og_alt, og_h=og_h, **ctx)
    where = (obj or {}).get("file", path)
    if out.count("<h1") != 1:
        errors.append(f"{where}: ha de tenir un sol H1 (n'hi ha {out.count('<h1')})")
    for what, val in (("títol", full_title), ("meta descripció", description)):
        if canonical:
            key = (lang, what, val)
            if key in SEEN:
                errors.append(f"{where}: {what} repetit (també a {SEEN[key]})")
            SEEN[key] = where
    if canonical and not (obj or {}).get("noindex"):
        PAGES.append((canonical, {a["lang"]: a["url"] for a in alts if not a["missing"] and not a["noindex"]}))
        OUT_PAGES.append((lang, title, canonical, description))
    pending += len(PENDENT.findall(out))
    dest = OUT / path / "index.html" if not path.endswith(".html") else OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

for lang in LANGS:
    site, pages, items = raw[lang]
    for a in items.get("articles", {}).values():
        ART_LINKS[lang][a["stem"]] = {"title": a["title"], "path": url_path(lang, "articles", a) + "/"}
    for grp in ("practices", "articles"):
        for c in site.get("resources", {}).get(grp, {}).get("items", []):
            if c.get("article") and c["article"] not in ART_LINKS[lang]:
                errors.append(f"data/{LANGS[lang]['prefix']}site.json: la targeta de Recursos apunta a un article que no existeix o no està aprovat ({c['article']!r})")
            if c.get("page"):    # targeta que enllaça a una pàgina (p. ex. la pràctica guiada, doc 96), amb foto pròpia a src/img/
                if c["page"] not in pages:
                    errors.append(f"data/{LANGS[lang]['prefix']}site.json: la targeta de Recursos apunta a una pàgina que no existeix ({c['page']!r})")
                for w in c["photo"]["widths"]:
                    if not (SRC / "img" / f"{c['photo']['src']}-{w}.webp").exists():
                        errors.append(f"data/{LANGS[lang]['prefix']}site.json: falta la imatge {c['photo']['src']}-{w}.webp")
            elif c.get("image") not in IMAGES:
                errors.append(f"data/{LANGS[lang]['prefix']}site.json: imatge desconeguda a Recursos ({c.get('image')!r}); les disponibles són {', '.join(IMAGES)}")
    for p in pages.values():
        ph = p.get("photo")
        if ph and ph.get("file") not in IMAGES:
            errors.append(f"{p['file']}: foto desconeguda de capçalera ({ph.get('file')!r})")
        for sec in p.get("sections", []):
            if sec.get("type") == "offers":
                for c in [c for g in sec.get("groups", []) for c in g.get("items", [])] + sec.get("items", []):
                    if c.get("image") not in IMAGES:
                        errors.append(f"{p['file']}: imatge desconeguda a les propostes ({c.get('image')!r})")
    home_articles = [{"a": a, "path": url_path(lang, "articles", a) + "/"} for a in sorted(items.get("articles", {}).values(), key=lambda x: x.get("date", ""), reverse=True)]
    for p in pages.values():
        path = url_path(lang, "pages", p)
        desc = p.get("description")
        if not desc:
            errors.append(f"{p['file']}: falta «description»")
            continue
        extra = {}
        if p.get("practice"):   # pràctica guiada (doc 96): data en text llarg i el bloc «Cuidar el ritme» ja publicat a Recursos, tal qual
            extra["date_text"] = fecha_larga(p["modified"], lang)
            extra["care"] = next(s for s in pages["recursos"]["sections"] if s.get("style") == "care")
            if p["practice"].get("close", {}).get("care"):   # doc 97: la pràctica 2 porta el seu text (sense la frase «No sustituye…»); el contacte és el mateix
                extra["care"] = dict(extra["care"], paragraphs=[p["practice"]["close"]["care"]])
            for f in p["practice"]["faq"]["items"]:
                if "\u00ab" in f["a"] or "\u00bb" in f["a"]:
                    errors.append(f"{p['file']}: cometes « » a la FAQ (només cometes rectes)")
        render(lang, p.get("template", "home.html" if p.get("home") else "page.html"), path, "home" if p.get("home") else "pages", p["stem"], p["title"] if not p.get("home") else site["name"], desc, p,
               page=p, section_key=p.get("section", p["stem"]), home_articles=home_articles, **extra)
    # Redireccions de pàgines que han canviat d'adreça (GitHub Pages no fa 301: meta refresh + canonical + noindex)
    for p in pages.values():
        for old in p.get("redirect_from", []):
            old_path = (LANGS[lang]["prefix"] + old).strip("/")
            new_path = url_path(lang, "pages", p)
            depth = len(old_path.split("/"))
            rel = "../" * depth + new_path + "/"
            absu = SITE_URL + new_path + "/"
            dest = OUT / old_path / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{escape(p["title"])}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{absu}"><meta http-equiv="refresh" content="0; url={rel}">
<meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body><p><a href="{rel}">{escape(p["title"])}</a></p></body></html>
''', encoding="utf-8")
            REDIRECTS.append((old_path, new_path))
    for c, coll in items.items():
        for a in sorted(coll.values(), key=lambda x: x.get("date", ""), reverse=True):
            render(lang, "item.html", url_path(lang, c, a), c, a["stem"], a["title"], a["description"], a, item=a, section_key="recursos",
                   date_text=fecha_larga(a["date"], lang) if a.get("date") else None)

# 404 (castellà, a l'arrel; GitHub Pages el serveix a qualsevol adreça que no existeix)
env = ENVS[BASE_LANG]
env.globals.update(site=raw[BASE_LANG][0], lang=BASE_LANG, locale="es_ES", noindex=True, version=str(int(time.time())), nav=nav_for(BASE_LANG), legal=legal_for(BASE_LANG), pp=pagepaths(BASE_LANG), art_links=ART_LINKS[BASE_LANG], images=IMAGES)
(OUT / "404.html").write_text(env.get_template("404.html").render(root=BASE, aroot=BASE, canonical=None, alts=[], default_alt=None, page_title=raw[BASE_LANG][0]["ui"]["404_title"],
                              page_description=raw[BASE_LANG][0]["ui"]["404_title"], ld=[], section_key=None, kind="404", og=None, library_href=""), encoding="utf-8")

# Amb formulari a la web, la política de privacitat no pot dir que no n'hi ha
if not os.environ.get("PREVIEW"):
    for lang in LANGS:
        pages = raw[lang][1]
        if any(s.get("form") for p in pages.values() for s in p.get("sections", [])):
            text = json.dumps(pages["politica-de-privacidad"]["sections"], ensure_ascii=False)
            if re.search(r"no (tiene formularios|té formularis)", text):
                errors.append(f"data/{LANGS[lang]['prefix']}pages/politica-de-privacidad.json: diu que la web no té formularis: cal el text nou de «Protecció de dades» abans de publicar")

if pending and not os.environ.get("PREVIEW"):
    errors.append(f"hi ha {pending} marques [Per confirmar] a la web generada: no es pot publicar fins que es resolguin. Per veure-ho en local: PREVIEW=1 python3 build.py (sense fer commit de docs/)")
if errors:
    print("No s'ha generat la web. Cal arreglar:", *("- " + e for e in errors), sep="\n")
    shutil.rmtree(OUT)
    sys.exit(1)

# Recursos
(OUT / "assets").mkdir()
shutil.copy(SRC / "site.css", OUT / "assets" / "site.css")
shutil.copy(SRC / "site.js", OUT / "assets" / "site.js")
shutil.copytree(SRC / "fonts", OUT / "assets" / "fonts")
if (SRC / "img").exists():
    shutil.copytree(SRC / "img", OUT / "assets" / "img")
(OUT / ".nojekyll").write_text("")
# CNAME per a GitHub Pages: només amb la construcció final (no a la vista prèvia)
if not os.environ.get("PREVIEW"):
    (OUT / "CNAME").write_text(SITE_URL.split("//", 1)[1].rstrip("/") + "\n")

# robots, sitemap (amb alternates hreflang) i llms.txt
if NOINDEX:
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
else:
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    today = time.strftime("%Y-%m-%d")
    rows = []
    for u, alt in PAGES:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{xesc(h)}"/>' for l, h in alt.items())
        if BASE_LANG in alt:
            links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{xesc(alt[BASE_LANG])}"/>'
        rows.append(f"  <url><loc>{xesc(u)}</loc><lastmod>{today}</lastmod>{links}</url>\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(rows) + "</urlset>\n", encoding="utf-8")
# Feed RSS dels articles (un per llengua: /feed.xml i /ca/feed.xml)
if not NOINDEX:
    import datetime as _dt
    from email.utils import format_datetime as _fd
    for lang in LANGS:
        site, pages, items = raw[lang]
        pre = LANGS[lang]["prefix"]
        arts = sorted([x for x in items.get("articles", {}).values() if not x.get("noindex")], key=lambda x: x.get("date", ""), reverse=True)
        rows = []
        for a in arts:
            link = SITE_URL + url_path(lang, "articles", a) + "/"
            pub = ""
            if a.get("date"):
                pub = "<pubDate>" + _fd(_dt.datetime.strptime(a["date"], "%Y-%m-%d").replace(tzinfo=_dt.timezone.utc)) + "</pubDate>"
            rows.append(f"    <item><title>{xesc(a['title'])}</title><link>{xesc(link)}</link><guid isPermaLink=\"true\">{xesc(link)}</guid>{pub}<description>{xesc(a['description'])}</description></item>\n")
        feed_url = SITE_URL + pre + "feed.xml"
        (OUT / (pre + "feed.xml")).parent.mkdir(parents=True, exist_ok=True)
        (OUT / (pre + "feed.xml")).write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n  <channel>\n'
            f'    <title>{xesc(site["name"])}</title><link>{xesc(SITE_URL + pre)}</link><description>{xesc(site["description"])}</description><language>{lang}</language>\n'
            f'    <atom:link href="{xesc(feed_url)}" rel="self" type="application/rss+xml"/>\n' + "".join(rows) + "  </channel>\n</rss>\n", encoding="utf-8")
s0 = raw[BASE_LANG][0]
llms = [f"# {s0['name']}", "", f"> {s0['description']}", ""]
for lang in LANGS:
    llms += [f"## {LANGS[lang]['name']}", ""] + [f"- [{t}]({u}): {d}" for l, t, u, d in OUT_PAGES if l == lang] + [""]
(OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

for w in warnings:
    print("Avís:", w)
n = {l: len([1 for x in OUT_PAGES if x[0] == l]) for l in LANGS}
print(f"Fet: {', '.join(f'{LANGS[l]['name'].lower()}: {c} pàgines' for l, c in n.items())}; {pending} marques [Per confirmar]. adreça={SITE_URL} cercadors={'no' if NOINDEX else 'sí'}")
