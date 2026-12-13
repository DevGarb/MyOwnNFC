#!/usr/bin/env python3
"""Gera 3 opções de banner (SVG 1200x400) no estilo Inceptum. Ajuste cores/seed e rode de novo.
Zona calma (centro-baixo) fica livre porque o avatar da landing cobre essa área.
Uso: python3 gerar-banners.py && node render.js   (gera os .jpg)"""
import math, random
from pathlib import Path

W, H = 1200, 400
ORANGE, ORANGE2, BLUE = "#FA811E", "#FF6A1A", "#4DA6FF"
QUIET = (430, 215, 770, 400)  # x0,y0,x1,y1 (avatar + fade)
here = Path(__file__).resolve().parent

def in_quiet(x, y, pad=18):
    return QUIET[0]-pad <= x <= QUIET[2]+pad and QUIET[1]-pad <= y <= QUIET[3]+pad

def seg_ok(a, b):
    return not any(in_quiet(a[0]+(b[0]-a[0])*t/24, a[1]+(b[1]-a[1])*t/24) for t in range(25))

DIRS = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]

def traces(rng, n):
    out, tries = [], 0
    while len(out) < n and tries < 5000:
        tries += 1
        side = rng.choice("LLRRT")
        if side == "L": x, y, d = -10, rng.uniform(20, 360), 0
        elif side == "R": x, y, d = W+10, rng.uniform(20, 360), 4
        else: x, y, d = rng.uniform(40, 1160), -10, 2
        pts = [(x, y)]
        for _ in range(rng.randint(3, 5)):
            d = (d + rng.choice([-1, 0, 0, 1])) % 8
            L = rng.choice([40, 60, 80, 110, 140]); v = DIRS[d]; k = L / math.hypot(*v)
            nxt = (pts[-1][0]+v[0]*k, pts[-1][1]+v[1]*k)
            if not seg_ok(pts[-1], nxt) or not (-30 < nxt[0] < W+30 and -30 < nxt[1] < H+30): break
            pts.append(nxt)
        if len(pts) >= 3 and 5 < pts[-1][0] < W-5 and 5 < pts[-1][1] < 340:
            out.append(pts)
    return out

def node(x, y, color, r=4.5):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*3.2:.1f}" fill="{color}" opacity=".35" filter="url(#glow)"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2:.1f}" fill="none" stroke="{color}" stroke-opacity=".5" stroke-width="1.2"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')

def svg(body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="6"/></filter>{defs}</defs>{body}</svg>')

def radial(id_, cx, cy, r, color, op):
    return (f'<radialGradient id="{id_}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}">'
            f'<stop offset="0" stop-color="{color}" stop-opacity="{op}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')

# A — Circuito (escuro, técnico; nós laranja/azul como no logo)
def banner_a():
    rng = random.Random(7); T = traces(rng, 16)
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1220"/><stop offset="1" stop-color="#14181F"/></linearGradient>'
            + radial("o", 150, 40, 420, ORANGE, .38) + radial("b", 1060, 60, 380, BLUE, .26))
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#o)"/><rect width="{W}" height="{H}" fill="url(#b)"/>'
    body += '<g fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">'
    body += "".join('<polyline points="%s"/>' % " ".join(f"{x:.1f},{y:.1f}" for x, y in t) for t in T) + '</g>'
    body += "".join(node(*t[-1], BLUE if i % 5 == 3 else ORANGE) for i, t in enumerate(T))
    return svg(body, defs)

# B — Aurora (escuro, suave; manchas laranja/azul + grade de pontos)
def banner_b():
    defs = ('<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>'
            '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity=".10"/></pattern>'
            '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".7" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            '<mask id="m"><rect width="1200" height="400" fill="url(#fade)"/></mask>')
    body = f'<rect width="{W}" height="{H}" fill="#0D1320"/><g filter="url(#blur)">'
    body += f'<ellipse cx="190" cy="40" rx="330" ry="170" fill="{ORANGE}" opacity=".60"/>'
    body += f'<ellipse cx="1030" cy="60" rx="310" ry="160" fill="{BLUE}" opacity=".50"/>'
    body += f'<ellipse cx="880" cy="400" rx="220" ry="90" fill="{ORANGE2}" opacity=".28"/>'
    body += f'<ellipse cx="160" cy="400" rx="200" ry="80" fill="{BLUE}" opacity=".22"/></g>'
    body += f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>'
    return svg(body, defs)

# C — NFC (laranja forte da marca; ondas concêntricas de contactless)
def banner_c():
    cx, cy = 1010, -30; rng = random.Random(11)
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFA25A"/><stop offset=".5" stop-color="#FA811E"/><stop offset="1" stop-color="#EE5A0C"/></linearGradient>'
            + radial("h", cx, cy, 420, "#fff", .40))
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#h)"/><g fill="none" stroke="#fff" stroke-width="1.7">'
    radii = list(range(110, 1000, 75))
    for i, r in enumerate(radii):
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-opacity="{max(.07, .30 - i*.022):.3f}"/>'
    body += '</g>'
    n = 0
    for r in radii[1:9]:
        for _ in range(2):
            a = math.radians(rng.uniform(25, 165)); x, y = cx + r*math.cos(a), cy + r*math.sin(a)
            if 20 < x < W-20 and 12 < y < 330 and not in_quiet(x, y, 30) and rng.random() < .55:
                body += node(x, y, "#FFFFFF", 4); n += 1
    return svg(body, defs)

for name, fn in [("a-circuito", banner_a), ("b-aurora", banner_b), ("c-nfc-laranja", banner_c)]:
    (here / f"banner-{name}.svg").write_text(fn(), encoding="utf-8"); print("banner-%s.svg" % name)
