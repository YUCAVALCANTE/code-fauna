#!/usr/bin/env python3
"""Gera img/jogos/arte/raven-sh-gravura.svg: um corvo-imperial (Corvus corax) pousado num galho, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas em meias-luas, as
penas eriçadas da garganta e o brilho azul e violeta da plumagem preta feito com traços claros no lado da luz. Atrás,
em verde de monitor antigo, uma janela de terminal com o cursor e um grafo de ramos do Git: o assunto do jogo (Linux,
Git e DevOps). Paleta do Raven.sh. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_raven.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/raven-sh-gravura.svg"
INK, PAPER, CRT = "#050805", "#e3f2d6", "#a6e07a"
PRETO, AZUL, VIOLETA, CINZA = "#1c1f27", "#34436a", "#4a3c66", "#5a6070"
CASCA, CASCA_D = "#5c5044", "#3a3129"
VB = (0, 0, 340, 230)
G = Gravura(VB, INK, PAPER, seed=1845)

G.add(f'<defs><radialGradient id="rv-fade" cx="220" cy="80" r="190" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="rv-mask"><rect x="0" y="0" width="340" height="230" fill="url(#rv-fade)"/></mask></defs>')
# ---------- fundo: terminal e ramos do Git ----------
G.add(f'<g fill="none" stroke="{CRT}" stroke-width=".9" opacity=".5" mask="url(#rv-mask)">'
      '<rect x="176" y="12" width="150" height="92" rx="6"/><path d="M176,26 H326"/>'
      '<circle cx="186" cy="19" r="2.2"/><circle cx="194" cy="19" r="2.2"/><circle cx="202" cy="19" r="2.2"/></g>')
G.add(f'<g stroke="{CRT}" stroke-width="1.6" stroke-linecap="round" opacity=".7" mask="url(#rv-mask)">'
      '<path d="M188,40 l6,4 -6,4" fill="none"/><path d="M200,48 h22"/><path d="M228,48 h8" opacity=".5"/>'
      '<path d="M188,62 h40 M234,62 h20" opacity=".45"/><path d="M188,74 h30" opacity=".45"/></g>')
G.add(f'<rect x="240" y="43" width="6" height="8" fill="{CRT}" opacity=".85"/>')
ramo = [(272, 92), (272, 70), (272, 48)]
G.add(f'<g fill="none" stroke="{CRT}" stroke-width="1" opacity=".8" mask="url(#rv-mask)"><path d="M300,96 V40"/>'
      '<path d="M300,84 C300,76 286,76 286,68 V58 C286,50 300,50 300,46"/></g>')
G.add(f'<g fill="#0c120a" stroke="{CRT}" stroke-width="1.1" opacity=".9" mask="url(#rv-mask)">' +
      "".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in [(300, 92), (300, 84), (286, 68), (286, 58), (300, 46)]) + '</g>')

# ---------- galho ----------
galho = forma([(2, 196), (120, 186), (240, 180), (338, 172), (338, 182), (240, 190), (120, 198), (2, 208)], 6)
G.fill(galho, CASCA)
G.hachura(galho, -4, 1.4, lambda p: 1 if p[1] > 202 - p[0] * .07 - 3 else 0, .5, op=.55)
for _ in range(60):
    x = random.uniform(10, 330); y = 200 - x * .07 + random.uniform(-4, 3)
    G.traco([(x, y), (x + random.uniform(6, 16), y - .6)], .45, CASCA_D, .8)
G.traco([(2, 196), (120, 186), (240, 180), (338, 172)], .7, "#8e8070", .8)
G.contorno(galho, 1.0)
G.curva([(250, 182), (272, 160), (292, 150)], 2.4, CASCA); G.curva([(250, 182), (272, 160), (292, 150)], .6, "#8e8070", .8)

# ---------- cauda ----------
cauda = forma([(226, 140), (270, 150), (316, 168), (322, 176), (312, 180), (266, 170), (222, 160)], 6)
G.fill(cauda, PRETO)
for k in range(5): G.traco([(228, 144 + k * 3.4), (316 - k * 2, 170 + k * 1.8)], .45, PAPER, .3)
G.contorno(cauda, .9, CINZA)

# pés
for x in (160, 182):
    G.traco([(x, 160), (x - 2, 182)], 2.6, "#2a2c30"); G.traco([(x, 160), (x - 2, 182)], .5, CINZA)
    for k in range(4): G.traco([(x - .5, 164 + k * 4), (x - 3, 165 + k * 4)], .4, PAPER, .4)
    for dx in (-8, -2, 5): G.curva([(x - 2, 182), (x - 2 + dx, 184), (x - 2 + dx * 1.2, 188)], 1.2, "#2a2c30")

# ---------- corpo ----------
corpo = forma([(70, 72), (78, 54), (98, 44), (122, 46), (140, 58), (170, 72), (210, 90), (236, 112), (238, 140), (216, 160),
               (184, 170), (150, 168), (124, 152), (108, 128), (98, 102), (84, 90)])
G.fill(corpo, PRETO)
lz = luz(corpo, (-.5, -.85))
G.fill(forma([(96, 50), (122, 48), (150, 62), (180, 76), (160, 82), (124, 70), (100, 64)], 8), AZUL, .8)
G.fill(forma([(110, 110), (130, 120), (150, 150), (130, 150), (112, 132)], 8), VIOLETA, .6)
G.escamas(corpo, 6, 2.4, escuro=lambda p: (1 - lz(p)) * .8, w=.4, op=.28, cor=PAPER)
G.hachura(corpo, -30, 2.0, lambda p: 1 - lz(p), .62, op=.35, cor=PAPER, w=.4)
G.pontilhado(corpo, 200, lambda p: (1 - lz(p)) ** 2, op=.35, cor=PAPER)
# penas eriçadas da garganta
for k in range(26):
    t = k / 25
    b = (86 + t * 26 + random.uniform(-2, 2), 84 + t * 46 + random.uniform(-2, 2))
    G.curva([b, (b[0] - 5, b[1] + 5), (b[0] - 7 - random.uniform(0, 4), b[1] + 10)], .7, PRETO)
    G.curva([b, (b[0] - 5, b[1] + 5), (b[0] - 7, b[1] + 10)], .4, PAPER, .45)
G.contorno(corpo, 1.2, CINZA)

# ---------- asa ----------
asa = forma([(130, 84), (178, 86), (222, 104), (258, 128), (294, 156), (262, 152), (220, 142), (176, 128), (142, 110)], 8)
G.fill(asa, "#20232c")
G.escamas(forma([(132, 86), (176, 88), (196, 100), (176, 112), (142, 106)], 6), 5.5, 2.2, w=.4, op=.45, cor=PAPER)
for k in range(7):
    t = k / 6
    a = (190 + t * 50, 108 + t * 24); b = (230 + t * 60, 134 + t * 18)
    G.curva([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 3), b], .55, PAPER, .5)
G.contorno(asa, 1.0, CINZA)

# ---------- bico pesado e olho ----------
bico = forma([(84, 54), (62, 56), (44, 62), (34, 70), (46, 71), (64, 72), (84, 78)], 8)
G.fill(bico, "#2c2f36")
G.curva([(82, 58), (60, 60), (42, 66)], .8, PAPER, .55)
G.traco([(36, 70), (60, 68), (84, 68)], .7, INK)
G.hachura(bico, 0, 1.2, lambda p: 1 if p[1] > 69 else 0, .5, op=.5)
G.contorno(bico, .9, CINZA)
for k in range(6): G.traco([(80 + k * 1.2, 56 + k), (72 + k * 1.2, 58 + k * 1.4)], .4, PAPER, .45)
G.add(f'<circle cx="96" cy="60" r="3.6" fill="#2a1e14" stroke="{PAPER}" stroke-width=".6" stroke-opacity=".6"/><circle cx="95" cy="58.8" r="1.1" fill="{PAPER}"/>')

G.salvar(OUT)
