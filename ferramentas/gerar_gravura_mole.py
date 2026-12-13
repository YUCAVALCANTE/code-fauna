#!/usr/bin/env python3
"""Gera img/jogos/arte/mole-sql-gravura.svg: uma toupeira (Talpa europaea) cavando num corte de terra, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo aveludado em traços
finos, hachura no lado da sombra, pontilhado, focinho rosado e as patas da frente largas como pás. Atrás, em creme e
âmbar, as galerias formam uma tabela de linhas e colunas com uma linha destacada: o assunto do jogo (bancos de dados e
SQL). Paleta do Mole.sql. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_mole.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/mole-sql-gravura.svg"
INK, PAPER, OURO = "#140c05", "#f3e6cf", "#e0a95a"
PELO, PELO_L, PELO_D = "#5d5650", "#8c847b", "#3b3530"
ROSA, ROSA_L, ROSA_D = "#e6a898", "#f4cbbd", "#b9786a"
TERRA, TERRA_D, TUNEL = "#5a3d22", "#3e2914", "#22160b"
VB = (0, 0, 340, 210)
G = Gravura(VB, INK, PAPER, seed=1994)

G.add(f'<defs><radialGradient id="ms-fade" cx="190" cy="100" r="210" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="ms-mask"><rect x="0" y="0" width="340" height="210" fill="url(#ms-fade)"/></mask></defs>')
# ---------- fundo: estratos da terra, pedrinhas e raízes ----------
f = []
for y in (30, 52, 176, 196):
    pts = [(x, y + 3 * math.sin(x / 23 + y)) for x in range(0, 345, 8)]
    f.append(f'<path d="{line(pts)}"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".28" mask="url(#ms-mask)">{"".join(f)}</g>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".4" mask="url(#ms-mask)">' + "".join(
    f'<ellipse cx="{random.uniform(10, 330):.0f}" cy="{random.choice([random.uniform(8, 40), random.uniform(170, 205)]):.0f}" rx="{random.uniform(2, 5):.1f}" ry="{random.uniform(1.5, 3):.1f}"/>' for _ in range(26)) + '</g>')
for x0 in (40, 120, 300):
    pts = [(x0, 0)]
    for k in range(6): pts.append((pts[-1][0] + random.uniform(-6, 6), pts[-1][1] + 7))
    G.add(f'<path d="{line(catmull(pts, 4))}" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".35" mask="url(#ms-mask)"/>')
# galerias em grade: uma tabela
X = [196, 236, 276, 316]; Y = [16, 36, 56, 76]
f = []
for y in Y: f.append(f'<path d="M{X[0]},{y} H{X[-1]}" stroke-width="5" stroke-linecap="round"/>')
for x in X: f.append(f'<path d="M{x},{Y[0]} V{Y[-1]}" stroke-width="5" stroke-linecap="round"/>')
G.add(f'<g fill="none" stroke="{TUNEL}" opacity=".9" mask="url(#ms-mask)">{"".join(f)}</g>')
f = [f'<path d="M{X[0]},{y} H{X[-1]}"/>' for y in Y] + [f'<path d="M{x},{Y[0]} V{Y[-1]}"/>' for x in X]
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".4" stroke-dasharray="2 2" mask="url(#ms-mask)">{"".join(f)}</g>')
G.add(f'<rect x="{X[0] - 4}" y="{Y[2] - 5}" width="{X[-1] - X[0] + 8}" height="10" rx="5" fill="none" stroke="{OURO}" stroke-width="1.1" opacity=".8"/>')
G.add(f'<g fill="{OURO}" opacity=".85">' + "".join(f'<circle cx="{x}" cy="{Y[2]}" r="2"/>' for x in X) + '</g>')

# ---------- túnel onde a toupeira está ----------
tunel = forma([(20, 120), (40, 92), (90, 72), (180, 62), (260, 66), (318, 90), (330, 122), (312, 156), (250, 172), (160, 174), (70, 166), (28, 148)], 8)
G.fill(tunel, TUNEL)
G.pontilhado(tunel, 260, lambda p: .9, op=.25, cor=PAPER)
G.contorno(tunel, 1.0, PAPER, .35)
# terra solta embaixo
for _ in range(50):
    x = random.uniform(40, 300); y = random.uniform(156, 170)
    if dentro((x, y), tunel): G.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.6, 1.6):.1f}" fill="{TERRA}" stroke="{INK}" stroke-width=".3"/>')

# pata de trás e cauda
pe = oval((246, 158), 9, 4.5, -10)
G.fill(pe, ROSA_D); G.contorno(pe, .8)
G.curva([(274, 118), (290, 112), (298, 104)], 3.2, PELO_D); G.curva([(274, 118), (290, 112), (298, 104)], .6, INK)
for k in range(5): G.traco([(286 + k * 2.4, 110 - k * 1.6), (288 + k * 2.4, 104 - k * 1.6)], .4, PAPER, .5)
# pata da frente de trás (mais escura)
pa2 = oval((128, 152), 12, 8, 30)
G.fill(pa2, ROSA_D); G.contorno(pa2, .8)

# ---------- focinho rosado ----------
foc = forma([(112, 96), (80, 104), (58, 110), (50, 116), (52, 122), (60, 125), (82, 128), (112, 134)], 8)
G.fill(foc, ROSA); G.fill(forma([(90, 106), (70, 110), (60, 114), (72, 113)], 6), ROSA_L)
for x in range(60, 96, 4): G.curva([(x, 108 + (96 - x) * .05), (x - 1, 117), (x, 125 - (96 - x) * .05)], .4, ROSA_D, .9)
G.hachura(foc, 0, 1.3, lambda p: 1 if p[1] > 121 else 0, .5, op=.45)
G.contorno(foc, .9)
G.add(f'<ellipse cx="52" cy="117" rx="2" ry="3.2" fill="{ROSA_D}" stroke="{INK}" stroke-width=".5"/>')
for k in range(5): G.curva([(70, 112 + k * 2.5), (52 - k, 104 + k * 5), (34 - k * 2, 100 + k * 8)], .4, PAPER, .55)

# ---------- corpo aveludado ----------
corpo = forma([(88, 110), (108, 86), (148, 72), (200, 68), (242, 78), (270, 98), (278, 122), (268, 144), (238, 158), (190, 162),
               (140, 158), (104, 146), (86, 128)])
sh = luz(corpo, (-.4, -.9))
G.fill(corpo, PELO)
G.fill(forma([(130, 80), (190, 72), (238, 84), (220, 94), (160, 94)], 8), PELO_L, .55)
G.pelo(corpo, 700, lambda p: 15 + (p[1] - 110) * .25, (2, 4), op=.45, w=.32)
G.pelo(corpo, 200, lambda p: 15, (2, 3.5), escuro=lambda p: 1 - sh(p), op=.45, w=.3, cor=PELO_L)
G.hachura(corpo, -26, 1.8, sh, .55, op=.5)
G.pontilhado(corpo, 450, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.4)
G.curva([(196, 74), (214, 100), (220, 140), (212, 160)], .7, INK, .45)
G.add(f'<circle cx="104" cy="104" r="1.3" fill="{INK}"/><circle cx="103.6" cy="103.5" r=".4" fill="{PAPER}"/>')

# ---------- pata da frente: pá larga com cinco garras ----------
pa = oval((115, 148), 20, 15, 0)
G.fill(pa, ROSA)
for k in range(5):
    t = math.radians(150 + k * 19)
    G.traco([(115 + 6 * math.cos(t), 148 + 5 * math.sin(t)), (115 + 18 * math.cos(t), 148 + 13 * math.sin(t))], .5, ROSA_D, .9)
G.fill(pa, ROSA); G.hachura(pa, 30, 1.5, luz(pa, (-.3, -1)), .5, op=.45)
G.contorno(pa, 1.0)
for k in range(5):
    t = math.radians(150 + k * 19)
    base = (115 + 19 * math.cos(t), 148 + 15 * math.sin(t))
    tip = (115 + 31 * math.cos(t + .12), 148 + 25 * math.sin(t + .12))
    n = (-math.sin(t) * 2, math.cos(t) * 2)
    G.add(f'<path d="M{base[0] - n[0]:.1f},{base[1] - n[1]:.1f} Q{(base[0] + tip[0]) / 2 - n[0]:.1f},{(base[1] + tip[1]) / 2 - n[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} Q{(base[0] + tip[0]) / 2 + n[0] * .3:.1f},{(base[1] + tip[1]) / 2 + n[1] * .3:.1f} {base[0] + n[0]:.1f},{base[1] + n[1]:.1f}z" fill="{PAPER}" stroke="{INK}" stroke-width=".6"/>')

G.salvar(OUT)
