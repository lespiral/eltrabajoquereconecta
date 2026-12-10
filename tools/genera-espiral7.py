#!/usr/bin/env python3
"""Genera src/templates/_espiral7.html: infografia ANIMADA de la banda «Siete pasos para caminar la Espiral, gratis».

Doc 89 del Gestor de disseny (10/12/2026): SVG inline + CSS, sense JS. Espiral que va cap endins, centre (320,225),
θ de 0 a 3,5π: r = 150 − 95·θ/(3,5π), angle = π + θ. Camí punteig, tram recorregut que es va omplint, 7 nodes que
s'encenen un per un (cicle de 12 s) i una llum al centre. Per defecte la versió és ESTÀTICA amb tot encès; l'animació
només s'activa amb prefers-reduced-motion: no-preference. Dibuix propi.

Dues versions del mateix dibuix: «ample» (amb les etiquetes dins l'SVG, des de 680 px) i «estret» (mòbil: números més
grans i la llegenda en HTML a sota). Els textos de les etiquetes surten de band.steps (site.json), per llengua.
Ús:  python3 tools/genera-espiral7.py
"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "src" / "templates" / "_espiral7.html"
CX, CY = 320, 225
TH = 3.5 * math.pi


def pt(th):
    r = 150 - 95 * th / TH
    a = math.pi + th
    return CX + r * math.cos(a), CY + r * math.sin(a)


N = 400
pts = [pt(TH * i / N) for i in range(N + 1)]
cum = [0.0]
for a, b in zip(pts, pts[1:]):
    cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
LEN = cum[-1]
d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)

nodes = []
for k in range(7):
    th = TH * (0.03 + k * 0.94 / 6)
    x, y = pt(th)
    frac = cum[min(N, round(th / TH * N))] / LEN
    nodes.append((x, y, frac, 6 + 72 * frac))   # (x, y, fracció del recorregut, % del cicle en què s'encén)


import itertools, json

ROOT = pathlib.Path(__file__).resolve().parent.parent
STEPS = [json.loads((ROOT / f).read_text(encoding="utf-8"))["bands"]["caminos"]["steps"] for f in ("data/site.json", "data/ca/site.json")]
CW, LH, RN = 8.6, 19, 19      # amplada mitjana d'un caràcter (Lato 700, 16 px), alçada de línia, radi del node


def box_for(k, pos, w, h):
    x, y = nodes[k][0], nodes[k][1]
    if pos == "r":
        return (x + RN + 8, y - h / 2, x + RN + 8 + w, y + h / 2)
    if pos == "l":
        return (x - RN - 8 - w, y - h / 2, x - RN - 8, y + h / 2)
    if pos == "t":
        return (x - w / 2, y - RN - 8 - h, x + w / 2, y - RN - 8)
    return (x - w / 2, y + RN + 8, x + w / 2, y + RN + 8 + h)


def overlap(a, b, m=3):
    return a[0] < b[2] + m and b[0] < a[2] + m and a[1] < b[3] + m and b[1] < a[3] + m


dims = []
for k in range(7):
    lines = max((st[k].split("|") for st in STEPS), key=lambda ls: max(len(x) for x in ls) * 10 + len(ls))
    nl = max(len(st[k].split("|")) for st in STEPS)
    dims.append((max(len(x) for st in STEPS for x in st[k].split("|")) * CW, nl * LH))
path_samples = pts[::6]


def cost(combo):
    boxes = [box_for(k, c, *dims[k]) for k, c in enumerate(combo)]
    tot = 0
    for k, b in enumerate(boxes):
        if b[0] < 4 or b[2] > 636 or b[1] < 4 or b[3] > 446:
            return 1e9
        for j, (x, y, _, _) in enumerate(nodes):
            if overlap(b, (x - RN, y - RN, x + RN, y + RN), 2):
                return 1e9
        for j in range(k):
            if overlap(b, boxes[j]):
                return 1e9
        tot += sum(1 for (x, y) in path_samples if b[0] <= x <= b[2] and b[1] <= y <= b[3]) * 3
        pref = "r" if nodes[k][0] >= CX else "l"
        tot += 0 if combo[k] == pref else 2
    return tot


best = min(itertools.product("rltb", repeat=7), key=cost)
print("col·locació d'etiquetes:", "".join(best), "cost", cost(best))


def pc(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


css = ["@media (prefers-reduced-motion: no-preference) {",
       ".ig8-trail { animation: ig8-trail 12s linear infinite; }",
       ".ig8-light { animation: ig8-light 12s linear infinite; }",
       "@keyframes ig8-trail { 0%, 6% { stroke-dashoffset: 1; opacity: 1; } 78%, 95% { stroke-dashoffset: 0; opacity: 1; } 100% { stroke-dashoffset: 0; opacity: 0; } }",
       "@keyframes ig8-light { 0%, 76% { opacity: 0; } 82%, 95% { opacity: 1; } 100% { opacity: 0; } }"]
for k, (_, _, _, t) in enumerate(nodes):
    css.append(f".ig8-on.n{k} {{ animation: ig8-n{k} 12s linear infinite; }} .ig8-lab.n{k} {{ animation: ig8-l{k} 12s linear infinite; }}")
    css.append(f"@keyframes ig8-n{k} {{ 0%, {pc(t)}% {{ opacity: 0; transform: scale(.7); }} {pc(t + 2)}% {{ opacity: 1; transform: scale(1.25); }} {pc(t + 4)}%, 95% {{ opacity: 1; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(1); }} }}")
    css.append(f"@keyframes ig8-l{k} {{ 0%, {pc(t)}% {{ opacity: .6; }} {pc(t + 2)}%, 95% {{ opacity: 1; }} 100% {{ opacity: .6; }} }}")
css.append("}")


def split2(s):
    if len(s) <= 14:
        return [s]
    words = s.split()
    best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return [" ".join(words[:best]), " ".join(words[best:])]


def svg(kind):
    wide = kind == "wide"
    R, FONT = (19, 16) if wide else (20, 16)
    vb = "0 0 640 450" if wide else "140 45 360 360"
    o = [f'<svg class="ig8 ig8--{kind}" viewBox="{vb}" role="img" aria-label="{{{{ band.alt }}}}" focusable="false">',
         f'  <defs><radialGradient id="ig8-g-{kind}"><stop offset="0" stop-color="#f1e3b0" stop-opacity="1"/><stop offset=".55" stop-color="#f1e3b0" stop-opacity=".75"/><stop offset="1" stop-color="#f1e3b0" stop-opacity="0"/></radialGradient></defs>',
         f'  <circle class="ig8-light" cx="{CX}" cy="{CY}" r="58" fill="url(#ig8-g-{kind})"/>',
         f'  <path d="{d}" fill="none" stroke="#165a63" stroke-opacity=".4" stroke-width="4" stroke-dasharray="0.1 10" stroke-linecap="round"/>',
         f'  <path class="ig8-trail" pathLength="1" d="{d}" fill="none" stroke="#1d6f7a" stroke-width="4" stroke-linecap="round"/>']
    for k, (x, y, _, _) in enumerate(nodes):
        num = f'font-family="Montserrat, sans-serif" font-weight="700" font-size="{FONT}" text-anchor="middle"'
        o.append(f'  <g><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#e3f0f1" stroke="#bcd9dc" stroke-width="3"/>'
                 f'<text x="{x:.1f}" y="{y:.1f}" dy=".35em" fill="#165a63" {num}>{k + 1}</text>'
                 f'<g class="ig8-on n{k}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#1d6f7a" stroke="#fff" stroke-width="3"/>'
                 f'<text x="{x:.1f}" y="{y:.1f}" dy=".35em" fill="#fff" {num}>{k + 1}</text></g></g>')
        if wide:
            pos = best[k]
            tx = {"r": x + R + 8, "l": x - R - 8, "t": x, "b": x}[pos]
            ty = {"r": y, "l": y, "t": y - R - 8 - (dims[k][1] - LH / 2 - 2), "b": y + R + 8 + LH / 2 + 2}[pos]
            anchor = {"r": "start", "l": "end", "t": "middle", "b": "middle"}[pos]
            o.append(f'  <text class="ig8-lab n{k}" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-family="Lato, sans-serif" font-weight="700" font-size="16" fill="#1f2a33" stroke="#f6f7f4" stroke-width="4" paint-order="stroke" stroke-linejoin="round">'
                     f'{{% set l = band.steps[{k}].split("|") %}}{{% for ln in l %}}<tspan x="{tx:.1f}" dy="{{{{ ("0.35em" if loop.first else "1.2em") if "{pos}" in "rl" and l|length == 1 else ("-0.6em" if "{pos}" in "rl" else "0.35em") if loop.first else "1.2em" }}}}">{{{{ ln }}}}</tspan>{{% endfor %}}</text>')
    o.append("</svg>")
    return "\n".join(o)


out = ("{# Generat per tools/genera-espiral7.py: no editar a mà. Dibuix propi; textos a band.steps (data/site.json). #}\n"
       "<style>\n" + "\n".join(css) + "\n</style>\n"
       + svg("wide") + "\n" + svg("narrow") + "\n")
OUT.write_text(out, encoding="utf-8")
md = min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(nodes) for b in nodes[i + 1:])
print("node tims (%):", [round(n[3], 1) for n in nodes], "· distància mínima", round(md), "· longitud", round(LEN))
