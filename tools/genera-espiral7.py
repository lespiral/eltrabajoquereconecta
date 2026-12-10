#!/usr/bin/env python3
"""Genera src/templates/_espiral7.html: el SVG de la banda «Siete pasos para caminar la Espiral».

Una espiral amb 7 nodes numerats (traç aigua clar #bcd9dc, nodes aigua #1d6f7a amb vora blanca). Dibuix propi.
Els números dels nodes fan ≥14 px quan l'SVG es mostra a l'amplada del mòbil (358 px). La llegenda és HTML.
Ús:  python3 tools/genera-espiral7.py
"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "src" / "templates" / "_espiral7.html"
S = 400
CX = CY = S / 2
R0, R1, TURNS = 168, 34, 2.1
N = 7


def pt(u):
    th = -math.pi / 2 + u * TURNS * 2 * math.pi
    r = R0 - (R0 - R1) * u
    return CX + r * math.cos(th), CY + r * math.sin(th)


pts = [pt(i / 400) for i in range(401)]
cum = [0.0]
for a, b in zip(pts, pts[1:]):
    cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
total = cum[-1]
nodes = []
for i in range(N):
    target = total * (0.03 + 0.95 * i / (N - 1))
    j = next(k for k, c in enumerate(cum) if c >= target)
    nodes.append(pts[j])
d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
FONT, R = 17, 19
g = "\n".join(
    f'  <g><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#1d6f7a" stroke="#fff" stroke-width="3"/>'
    f'<text x="{x:.1f}" y="{y:.1f}" dy=".35em" text-anchor="middle" fill="#fff" font-family="Montserrat, sans-serif" font-weight="700" font-size="{FONT}">{i + 1}</text></g>'
    for i, (x, y) in enumerate(nodes))
mind = min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(nodes) for b in nodes[i + 1:])
svg = f"""{{# Generat per tools/genera-espiral7.py: no editar a mà. Dibuix propi. #}}
<svg class="ig7" viewBox="0 0 {S} {S}" role="img" aria-label="{{{{ band.alt }}}}" focusable="false">
  <path d="{d}" fill="none" stroke="#bcd9dc" stroke-width="6" stroke-linecap="round"/>
{g}
</svg>
"""
OUT.write_text(svg, encoding="utf-8")
print("distància mínima entre nodes", round(mind), "(han de ser > 2*r =", 2 * R, ")")
