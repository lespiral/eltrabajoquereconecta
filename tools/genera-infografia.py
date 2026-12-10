#!/usr/bin/env python3
"""Genera src/templates/_infografia.html: el SVG de l'heroi de la portada.

Un fil enredat (color sol) es desenreda i entra en una espiral de 4 passos (aigua clar), amb un punt sol al centre
i una fletxa discontínua que en surt cap a «volver a la acción». Dibuix propi (no copia cap altra web).
Sense text dins del SVG llevat dels números dels nodes (14 px o més quan s'escala); la llegenda és HTML a home.html.
Ús:  python3 tools/genera-infografia.py
"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "src" / "templates" / "_infografia.html"
W, H = 560, 420
CX, CY = 340, 210
R0, R1, TURNS = 150, 12, 1.75
NODES_U = [0.05, 0.32, 0.58, 0.80]       # posició dels 4 nodes al llarg de l'espiral
NODE_R = 20


def f(v):
    return f"{v:.1f}"


# Espiral: entra pel punt de dalt (tangent cap a la dreta) i gira cap a dins, en sentit horari
def spiral(u):
    th = -math.pi / 2 + u * TURNS * 2 * math.pi
    r = R0 - (R0 - R1) * u
    return CX + r * math.cos(th), CY + r * math.sin(th)


spiral_pts = [spiral(i / 240) for i in range(241)]
spiral_d = "M" + " L".join(f"{f(x)} {f(y)}" for x, y in spiral_pts)
nodes = [spiral(u) for u in NODES_U]

# Fil: corba base (Bézier) de l'esquerra fins a l'entrada de l'espiral; hi sumem bucles que es van esborrant
P0, P1, P2, P3 = (16, 232), (150, 232), (200, 60), (CX, CY - R0)


def bez(s):
    a, b, c, d = (1 - s) ** 3, 3 * (1 - s) ** 2 * s, 3 * (1 - s) * s ** 2, s ** 3
    x = a * P0[0] + b * P1[0] + c * P2[0] + d * P3[0]
    y = a * P0[1] + b * P1[1] + c * P2[1] + d * P3[1]
    dx = 3 * (1 - s) ** 2 * (P1[0] - P0[0]) + 6 * (1 - s) * s * (P2[0] - P1[0]) + 3 * s ** 2 * (P3[0] - P2[0])
    dy = 3 * (1 - s) ** 2 * (P1[1] - P0[1]) + 6 * (1 - s) * s * (P2[1] - P1[1]) + 3 * s ** 2 * (P3[1] - P2[1])
    n = math.hypot(dx, dy) or 1
    return x, y, dx / n, dy / n


def thread(amp, loops, phase, s_end=1.0, steps=420, fade_from=0.0):
    pts = []
    for i in range(steps + 1):
        s = s_end * i / steps
        x, y, tx, ty = bez(s)
        nx, ny = -ty, tx
        k = max(0.0, 1 - max(0.0, s - fade_from) / (s_end - fade_from)) ** 1.35   # amplitud que baixa fins a 0
        ph = phase + loops * 2 * math.pi * s
        # trocoide: avança i alhora gira → bucles mentre l'amplitud és gran
        off_t = -amp * k * math.sin(ph)
        off_n = amp * k * math.cos(ph) - amp * k * math.cos(phase)
        pts.append((x + tx * off_t + nx * off_n, y + ty * off_t + ny * off_n))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts), pts


tangle_main, pts_main = thread(amp=46, loops=7.5, phase=0.0)
tangle_aux, pts_aux = thread(amp=34, loops=5.0, phase=2.1, s_end=0.62, fade_from=0.05)

# Fletxa de sortida: des del centre, cap a dalt a la dreta, per l'angle més lluny dels nodes
def clear_angle():
    best, best_d = None, -1
    for deg in range(-80, -5):
        a = math.radians(deg)
        ex, ey = CX + 60 * math.cos(a), CY + 60 * math.sin(a)
        d = min(math.hypot(x - (CX + t * math.cos(a)), y - (CY + t * math.sin(a))) for x, y in nodes for t in range(16, 200, 4))
        if d > best_d:
            best, best_d = deg, d
    return best, best_d


ang_deg, ang_d = clear_angle()
a = math.radians(ang_deg)
L_ARROW = 196
ax, ay = CX + L_ARROW * math.cos(a), CY + L_ARROW * math.sin(a)
bx, by = CX + 18 * math.cos(a), CY + 18 * math.sin(a)
# punta de fletxa
hl, hw = 22, 11
tipx, tipy = CX + (L_ARROW + 14) * math.cos(a), CY + (L_ARROW + 14) * math.sin(a)
px, py = -math.sin(a), math.cos(a)
b1 = (tipx - hl * math.cos(a) + hw * px, tipy - hl * math.sin(a) + hw * py)
b2 = (tipx - hl * math.cos(a) - hw * px, tipy - hl * math.sin(a) - hw * py)

allx = [x for x, y in pts_main + pts_aux + spiral_pts + nodes] + [tipx, ax]
ally = [y for x, y in pts_main + pts_aux + spiral_pts + nodes] + [tipy, ay]
PAD = 14
vx0, vx1 = min(allx) - PAD - NODE_R * 0, max(allx) + PAD + NODE_R
vy0, vy1 = min(ally) - PAD, max(ally) + PAD + NODE_R
VB = f"{math.floor(vx0)} {math.floor(vy0)} {math.ceil(vx1 - math.floor(vx0))} {math.ceil(vy1 - math.floor(vy0))}"
vbw = math.ceil(vx1 - math.floor(vx0))
FONT = math.ceil(14.6 * vbw / 358)
NODE_R = round(FONT * 0.92)

node_svg = "\n".join(
    f'    <g class="ig-node" style="--i:{i}"><circle cx="{f(x)}" cy="{f(y)}" r="{NODE_R}" fill="#1d6f7a" stroke="#bcd9dc" stroke-width="3"/>'
    f'<text x="{f(x)}" y="{f(y)}" dy=".35em" text-anchor="middle" fill="#fff" font-family="Montserrat, sans-serif" font-weight="700" font-size="{FONT}">{i + 1}</text></g>'
    for i, (x, y) in enumerate(nodes)
)

svg = f"""{{# Generat per tools/genera-infografia.py: no editar a mà. Dibuix propi. #}}
<svg class="ig" viewBox="{VB}" role="img" aria-label="{{{{ info.alt }}}}" focusable="false">
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path class="ig-draw ig-draw--1" pathLength="1" d="{tangle_aux}" stroke="#e2c668" stroke-width="2.5" opacity=".7"/>
    <path class="ig-draw ig-draw--1" pathLength="1" d="{tangle_main}" stroke="#e2c668" stroke-width="3.5"/>
    <path class="ig-draw ig-draw--2" pathLength="1" d="{spiral_d}" stroke="#bcd9dc" stroke-width="4.5"/>
  </g>
{node_svg}
  <g class="ig-out">
    <circle cx="{CX}" cy="{CY}" r="11" fill="#e2c668"/>
    <line x1="{f(bx)}" y1="{f(by)}" x2="{f(ax)}" y2="{f(ay)}" stroke="#002445" stroke-width="8" stroke-linecap="round"/>
    <line x1="{f(bx)}" y1="{f(by)}" x2="{f(ax)}" y2="{f(ay)}" stroke="#e2c668" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="1 9"/>
    <polygon points="{f(tipx)},{f(tipy)} {f(b1[0])},{f(b1[1])} {f(b2[0])},{f(b2[1])}" fill="#e2c668"/>
  </g>
</svg>
"""
OUT.write_text(svg, encoding="utf-8")
print(f"viewBox {VB} · número {FONT} · r {NODE_R}"); print(f"escrit {OUT.relative_to(OUT.parent.parent.parent)} · fletxa a {ang_deg}° (distància mínima als nodes {ang_d:.0f}) · nodes {[(round(x), round(y)) for x, y in nodes]}")
