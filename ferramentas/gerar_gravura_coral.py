#!/usr/bin/env python3
"""Gera img/jogos/arte/coral-py-gravura.svg: uma cobra-coral enrolada, no estilo das gravuras
de história natural do século XIX (contorno a traço, pontilhado no vermelho, hachura na sombra),
com folhagem gravada ao fundo. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_coral.py [saida.svg]"""
import math, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/coral-py-gravura.svg"
random.seed(1845)
W, H = 400, 420
INK = "#1a0f14"        # traço da gravura
PAPER = "#f6efe4"      # creme (mesma cor do texto do card)
RED, RED_D = "#e2452f", "#b8321f"
BLACK = "#211820"

def catmull(pts, n=24):
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            f = lambda a, b, c, d: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (3 * b - a - 3 * c + d) * t3)
            out.append((f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])))
    out.append(pts[-1]); return out

# linha central, da ponta da cauda até o pescoço: uma volta no chão e o corpo subindo em S
CENTER = catmull([(40, 392), (120, 398), (230, 396), (318, 384), (362, 352), (352, 314), (300, 296),
                  (200, 300), (128, 312), (96, 296), (104, 262), (150, 240), (214, 226), (252, 196),
                  (246, 156), (206, 132), (170, 118), (142, 98)])
L = [0.0]
for a, b in zip(CENTER, CENTER[1:]): L.append(L[-1] + math.dist(a, b))
TOT = L[-1]

def width(s):  # s de 0 (cauda) a 1 (pescoço): afina na cauda
    return 4 + 26 * min(1, s / .28) ** .8 if s < .28 else 30 - 6 * (s - .28)

def frame(i):
    a, b = CENTER[max(i - 1, 0)], CENTER[min(i + 1, len(CENTER) - 1)]
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
    return (dx / n, dy / n), (-dy / n, dx / n)

def at(s, t):  # ponto do corpo: s ao longo, t de -1 a 1 de través
    d = s * TOT; i = max(0, min(len(L) - 2, next((k for k in range(len(L) - 1) if L[k + 1] >= d), len(L) - 2)))
    u = (d - L[i]) / ((L[i + 1] - L[i]) or 1); p = (CENTER[i][0] + (CENTER[i + 1][0] - CENTER[i][0]) * u, CENTER[i][1] + (CENTER[i + 1][1] - CENTER[i][1]) * u)
    _, nrm = frame(i); w = width(s) / 2
    return (p[0] + nrm[0] * w * t, p[1] + nrm[1] * w * t)

# anéis: vermelho largo, creme fino, preto, creme fino (como na cobra-coral verdadeira)
PATTERN = [("R", 30), ("C", 4), ("K", 18), ("C", 4)]
PER = sum(w for _, w in PATTERN)
def bands():
    out, d, k = [], 0.0, 0
    while d < TOT:
        c, w = PATTERN[k % len(PATTERN)]
        if d < 50 and c == "R": w = 22   # cauda: anéis menores
        out.append((c, d / TOT, min(TOT, d + w) / TOT)); d += w; k += 1
    return out

def poly(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" aria-hidden="true">']

# ---- folhagem gravada ao fundo (traço creme, discreto)
fol = []
def leaf(cx, cy, ang, ln, wd):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (cx + ca * u - sa * v, cy + sa * u + ca * v)
    left = [P(ln * k / 20, wd * math.sin(math.pi * k / 20) ** .8) for k in range(21)]
    right = [P(ln * k / 20, -wd * math.sin(math.pi * k / 20) ** .8) for k in range(21)]
    fol.append(f'<path d="{line(left + right[::-1])}Z" fill="none" stroke-width="1.3"/>')
    fol.append(f'<path d="{line([P(0, 0), P(ln, 0)])}" stroke-width="1"/>')
    for k in range(2, 18, 2):  # nervuras e hachura de um lado
        u = ln * k / 20; v = wd * math.sin(math.pi * k / 20) ** .8
        fol.append(f'<path d="{line([P(u, 0), P(u + ln * .08, v * .92)])}" stroke-width=".7"/>')
        fol.append(f'<path d="{line([P(u, 0), P(u + ln * .08, -v * .92)])}" stroke-width=".5" opacity=".7"/>')
for cx, cy, ang, ln, wd in [(196, 318, -1.9, 150, 34), (226, 312, -1.25, 170, 40), (170, 320, -2.4, 120, 28),
                            (268, 300, -.85, 130, 30), (120, 330, -2.75, 100, 22), (300, 280, -.4, 90, 20)]:
    leaf(cx, cy, ang, ln, wd)
for k in range(26):  # capim
    x0 = 70 + k * 11 + random.uniform(-4, 4); h = random.uniform(40, 130); bend = random.uniform(-26, 26)
    fol.append(f'<path d="M{x0:.1f},400 Q{x0 + bend * .3:.1f},{400 - h * .6:.1f} {x0 + bend:.1f},{400 - h:.1f}" stroke-width=".8"/>')
svg.append(f'<g fill="none" stroke="{PAPER}" stroke-linecap="round" opacity=".32">{"".join(fol)}</g>')
# chão: traços horizontais curtos
ground = "".join(f'<path d="M{x:.1f},{y:.1f} h{random.uniform(6, 18):.1f}"/>' for x, y in
                 ((random.uniform(20, 380), random.uniform(398, 414)) for _ in range(60)))
svg.append(f'<g stroke="{PAPER}" stroke-width=".8" opacity=".35">{ground}</g>')

# contorno creme em volta do corpo inteiro, para os anéis pretos não sumirem no fundo escuro
SS = [k / 600 for k in range(601)]
svg.append(f'<path d="{poly([at(s, -1) for s in SS] + [at(s, 1) for s in SS][::-1])}" fill="none" stroke="{PAPER}" stroke-width="4" opacity=".55" stroke-linejoin="round"/>')
# ---- corpo, da cauda para o pescoço (as partes de cima cobrem as de baixo)
body = []
STEP = 1 / 300
for c, s0, s1 in bands():
    ss = [s0 + (s1 - s0) * k / max(1, int((s1 - s0) / STEP)) for k in range(int((s1 - s0) / STEP) + 1)]
    left = [at(s, -1) for s in ss]; right = [at(s, 1) for s in ss]
    fill = {"R": RED, "K": BLACK, "C": PAPER}[c]
    body.append(f'<path d="{poly(left + right[::-1])}" fill="{fill}"/>')
    if c == "R":  # pontilhado escuro: cada escama do vermelho tem a ponta preta
        dots = []
        for _ in range(int((s1 - s0) * TOT * 2.4)):
            s = random.uniform(s0 + .002, s1 - .002); t = random.uniform(-.85, .85); x, y = at(s, t)
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6, 1.1):.1f}"/>')
        body.append(f'<g fill="{INK}" opacity=".75">{"".join(dots)}</g>')
    if c == "K":  # brilho: hachura clara do lado da luz
        for k in range(int((s1 - s0) * TOT / 3)):
            s = s0 + (k + .5) * 3 / TOT; body.append(f'<path d="{line([at(s, -.85), at(s, -.35)])}" stroke="{PAPER}" stroke-width=".6" opacity=".45"/>')
    # sombra: hachura do lado de baixo
    for k in range(int((s1 - s0) * TOT / 2.2)):
        s = s0 + (k + .5) * 2.2 / TOT
        body.append(f'<path d="{line([at(s, .45), at(s, .98)])}" stroke="{INK}" stroke-width=".8" opacity="{.55 if c != "K" else .3}"/>')
    # linhas entre anéis
    body.append(f'<path d="{line([at(s0, -1), at(s0, 1)])}" stroke="{INK}" stroke-width=".9"/>')
    # contorno a traço dos dois lados
    body.append(f'<path d="{line(left)}" stroke="{INK}" stroke-width="1.8" fill="none"/>')
    body.append(f'<path d="{line(right)}" stroke="{INK}" stroke-width="2.2" fill="none"/>')
svg.append(f'<g stroke-linecap="round">{"".join(body)}</g>')

# ---- cabeça: focinho preto, faixa creme, olho com brilho, língua
hx, hy = CENTER[-1]; (tx, ty), (nx, ny) = frame(len(CENTER) - 1)
P = lambda u, v: (hx + tx * u * 1.3 + nx * v * 1.3, hy + ty * u * 1.3 + ny * v * 1.3)
head = [P(-4, -12), P(10, -14), P(24, -11), P(34, -5), P(37, 0), P(34, 5), P(24, 10), P(10, 13), P(-4, 12)]
svg.append(f'<path d="{poly(head)}" fill="{BLACK}" stroke="{INK}" stroke-width="2"/>')
band = [P(-4, -12), P(4, -13.5), P(8, 0), P(4, 13), P(-4, 12)]
svg.append(f'<path d="{poly(band)}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
ex, ey = P(22, -5)
svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.2" fill="#f2c14e" stroke="{INK}" stroke-width="1"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="1.6" fill="{INK}"/><circle cx="{ex - .8:.1f}" cy="{ey - .9:.1f}" r=".7" fill="#fff"/>')
for k in range(5):
    a, b = P(12 + k * 4, -10), P(14 + k * 4, -6)
    svg.append(f'<path d="{line([a, b])}" stroke="{PAPER}" stroke-width=".6" opacity=".45"/>')
t0, t1, t2a, t2b = P(37, 0), P(46, 1), P(52, -3), P(52, 4)
svg.append(f'<path d="{line([t0, t1, t2a])} M{t1[0]:.1f},{t1[1]:.1f} L{t2b[0]:.1f},{t2b[1]:.1f}" stroke="#d8353f" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
svg.append("</svg>")
import os; os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w").write("\n".join(svg) + "\n")
print(OUT, os.path.getsize(OUT), "bytes")
