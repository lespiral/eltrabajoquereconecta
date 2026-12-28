#!/usr/bin/env python3
"""Genera src/templates/_trena.html: els traços decoratius (fils, corda, anella, persones) de la
infografia «Del dolor a la Esperanza Activa» (doc 98). Es torna a executar només si canvia el dibuix."""
import math, pathlib

COL = ["#e2c668", "#557e4c", "#1d6f7a"]
BLAU = "#002445"

def pts(ps):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ps)

def cord(x0, y0, x1, y1, amp, waves):
    """Tres brins ondulats desfasats entre dos punts (corda curta)."""
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out = []
    for i, c in enumerate(COL):
        ps = []
        for k in range(73):
            t = k / 72
            o = amp * math.sin(2 * math.pi * waves * t + i * 2 * math.pi / 3) * min(1, 8 * t)
            ps.append((x0 + ux * L * t - uy * o, y0 + uy * L * t + ux * o))
        out.append(f'<path d="{pts(ps)}" stroke="{c}"/>')
    return "".join(out)

def ring(cx, cy, r, amp, n):
    out = []
    for i, c in enumerate(COL):
        ps = []
        for k in range(361):
            a = 2 * math.pi * k / 360
            rr = r + amp * math.sin(n * a + i * 2 * math.pi / 3)
            ps.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        out.append(f'<path d="{pts(ps)}Z" stroke="{c}"/>')
    return "".join(out)

def people(cx, cy, r, skip):
    out, cols = [], [BLAU, "#e2c668", "#1d6f7a", "#557e4c", BLAU, "#e2c668", "#1d6f7a", "#557e4c"]
    for j, deg in enumerate(range(0, 360, 45)):
        if deg == skip:
            continue
        a = math.radians(deg - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(f'<g transform="translate({x:.1f} {y:.1f})" fill="{cols[j]}"><circle cy="-7" r="5.5"/><path d="M-9 11a9 10 0 0 1 18 0z"/></g>')
    return "".join(out)

def svg(cls, w, h, threads, rope, ringargs, peopleargs):
    cx, cy, r = ringargs[:3]
    th = "".join(f'<path class="hope__th" d="{d}" stroke="{c}" pathLength="1"/>' for d, c in zip(threads, COL))
    return (f'<svg class="hope__svg {cls}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<g stroke-width="6">{th}</g><g class="hope__rope" stroke-width="4.5">{cord(*rope)}</g>'
            f'<g class="hope__ring"><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="#f3e8c4" fill-opacity=".75" stroke="#e2c668" stroke-width="2"/><g stroke-width="5">{ring(*ringargs)}</g>'
            f'<g stroke="none">{people(*peopleargs)}</g></g></svg>')

# escriptori: 1000 x 420
desk = svg("hope__svg--d", 1000, 420,
    ["M285 210 C325 95 370 95 405 95 C460 95 490 170 520 210", "M285 210 L520 210", "M285 210 C325 325 370 325 405 325 C460 325 490 250 520 210"],
    (520, 210, 688, 210, 11, 3.5), (800, 210, 112, 9, 18), (800, 210, 152, 270))
# mòbil: 340 x 600
mob = svg("hope__svg--m", 340, 620,
    ["M170 100 C85 130 55 170 55 200 C55 250 110 290 170 305", "M170 100 L170 305", "M170 100 C255 130 285 170 285 200 C285 250 230 290 170 305"],
    (170, 305, 170, 376, 9, 2.5), (170, 478, 102, 8, 18), (170, 478, 130, 0))
out = pathlib.Path(__file__).resolve().parent.parent / "src/templates/_trena.html"
out.write_text("{# Generat per tools/genera-trena.py: no editar a mà. #}\n" + desk + "\n" + mob + "\n", encoding="utf-8")
print("ok", out, len(desk) + len(mob))
