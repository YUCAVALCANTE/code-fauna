#!/usr/bin/env python3
"""Gera img/jogos/arte/finch-stat-gravura.svg: um tentilhão (Fringilla coelebs) pousado num galho, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas em meias-luas,
hachura no lado da sombra, pontilhado e as barras brancas da asa. Atrás, em creme, a página de um caderno de campo com
pontos de observação e uma curva normal: o assunto do jogo (estatística). Paleta do Finch.stat.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_finch.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/finch-stat-gravura.svg"
INK, PAPER, OURO = "#14211d", "#f7f4ea", "#e2b27c"
AZUL, AZUL_L = "#7d93a8", "#a9bccb"
PEITO, PEITO_L, PEITO_D = "#d98f6c", "#ecb497", "#b06a4c"
DORSO, DORSO_D = "#8a6a4a", "#64492f"
ASA, ASA_D = "#2c2a26", "#1a1916"
VERDE, VERDE_D = "#7aa58a", "#4d7a62"
CASCA, CASCA_D = "#6b5240", "#46352a"
VB = (0, 0, 340, 230)
G = Gravura(VB, INK, PAPER, seed=1803)

# ---------- fundo: caderno de campo com dados e curva normal ----------
G.add(f'<defs><radialGradient id="fs-fade" cx="200" cy="100" r="200" gradientUnits="userSpaceOnUse">'
      '<stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="fs-mask"><rect x="0" y="0" width="340" height="230" fill="url(#fs-fade)"/></mask></defs>')
f = [f'<path d="M180,{y} H330" stroke-dasharray="1 3"/>' for y in range(18, 120, 12)]
f.append('<path d="M196,14 V108 H330"/>')
for x in range(206, 330, 16): f.append(f'<path d="M{x},108 v3"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".32" stroke-linecap="round" mask="url(#fs-mask)">{"".join(f)}</g>')
curva = [(196 + i * 1.3, 104 - 78 * math.exp(-((i * 1.3 - 66) / 22) ** 2)) for i in range(102)]
G.add(f'<path d="{line(curva)}" fill="none" stroke="{OURO}" stroke-width="1.1" opacity=".75" mask="url(#fs-mask)"/>')
pts = "".join(f'<circle cx="{200 + random.gauss(66, 22):.1f}" cy="{104 - random.uniform(4, 60) * random.random():.1f}" r="1.5"/>' for _ in range(30))
G.add(f'<g fill="{PAPER}" opacity=".45" mask="url(#fs-mask)">{pts}</g>')
G.add(f'<path d="M262,24 V104" stroke="{OURO}" stroke-width=".7" stroke-dasharray="2 2" opacity=".6"/>')

# ---------- galho com folhas ----------
galho = forma([(4, 204), (90, 190), (180, 180), (260, 170), (334, 160), (336, 168), (262, 180), (182, 190), (92, 202), (6, 216)], 6)
G.fill(galho, CASCA)
G.hachura(galho, -6, 1.4, lambda p: 1 if p[1] > 214 - p[0] * .135 - 6 else 0, .5, op=.55)
for _ in range(70):
    x = random.uniform(10, 330); y = 210 - (x / 330) * 46 + random.uniform(-4, 4)
    G.traco([(x, y), (x + random.uniform(5, 14), y - random.uniform(0, 2))], .45, CASCA_D, .8)
G.contorno(galho, 1.1)
ram = [(260, 172), (286, 150), (310, 138)]
G.curva(ram, 2.2, CASCA_D); G.curva(ram, .6, INK, .8)
def folha(c, L, ang, cor=VERDE):
    a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0])
    pts = forma([(c[0] - d[0] * 2, c[1] - d[1] * 2), (c[0] + d[0] * L * .45 + n[0] * L * .22, c[1] + d[1] * L * .45 + n[1] * L * .22),
                 (c[0] + d[0] * L, c[1] + d[1] * L), (c[0] + d[0] * L * .45 - n[0] * L * .2, c[1] + d[1] * L * .45 - n[1] * L * .2)], 8)
    G.fill(pts, cor); G.hachura(pts, ang + 60, 1.6, lambda p: 1 if (p[0] - c[0]) * n[0] + (p[1] - c[1]) * n[1] < 0 else 0, .5, op=.45)
    G.traco([c, (c[0] + d[0] * L * .95, c[1] + d[1] * L * .95)], .6, INK, .7)
    for k in (.3, .5, .7):
        b = (c[0] + d[0] * L * k, c[1] + d[1] * L * k)
        for s in (1, -1): G.traco([b, (b[0] + d[0] * L * .12 + n[0] * s * L * .14, b[1] + d[1] * L * .12 + n[1] * s * L * .14)], .35, INK, .5)
    G.contorno(pts, .8)
folha((306, 140), 30, -30); folha((300, 144), 26, 20, VERDE_D); folha((40, 200), 26, 160, VERDE_D); folha((30, 204), 30, 196)

# ---------- cauda ----------
cauda = forma([(220, 140), (262, 154), (306, 172), (312, 180), (300, 182), (254, 168), (216, 158)], 6)
G.fill(cauda, ASA)
for k in range(4): G.traco([(222, 144 + k * 3.5), (306 - k * 3, 174 + k * 1.8)], .5, PAPER, .35)
G.traco([(298, 172), (310, 179)], 1.6, PAPER, .8)
G.contorno(cauda, 1.0)

# pés agarrando o galho
for x in (158, 178):
    G.traco([(x, 166), (x - 2, 182)], 1.6, "#9a7a66"); G.traco([(x, 166), (x - 2, 182)], .5, INK, .8)
    for dx in (-7, -1, 5): G.curva([(x - 2, 182), (x - 2 + dx, 184), (x - 2 + dx * 1.2, 187)], 1.0, INK, .9)

# ---------- corpo e cabeça ----------
corpo = forma([(84, 92), (90, 70), (106, 58), (128, 58), (146, 70), (170, 80), (204, 92), (228, 112), (234, 138), (222, 158),
               (196, 172), (164, 176), (136, 166), (114, 146), (98, 124), (86, 108)])
sh = luz(corpo, (-.4, -.9))
G.fill(corpo, DORSO)
peito = forma([(84, 98), (100, 98), (124, 108), (148, 128), (170, 152), (196, 170), (164, 176), (136, 166), (114, 146), (98, 124)], 8)
G.fill(peito, PEITO)
G.fill(forma([(96, 104), (118, 112), (132, 130), (122, 140), (106, 126)], 6), PEITO_L, .7)
G.escamas(peito, 6, 2.6, w=.4, op=.45, cor=PEITO_D)
coroa = forma([(86, 84), (92, 66), (108, 56), (130, 58), (150, 72), (168, 82), (146, 86), (122, 82), (100, 84)], 8)
G.fill(coroa, AZUL); G.fill(forma([(100, 64), (118, 58), (128, 64), (110, 70)], 6), AZUL_L, .8)
G.pelo(coroa, 70, lambda p: 10, (2, 4), op=.5, w=.35)
G.pelo(corpo, 160, lambda p: 15 + (p[1] - 100) * .5, (2.5, 5), op=.45, w=.38)
G.hachura(corpo, -30, 1.8, sh, .55, op=.5)
G.hachura(corpo, 30, 2.6, sh, .72, op=.35, w=.4)
G.pontilhado(corpo, 380, lambda p: sh(p) ** 1.6)
# testa preta junto ao bico e bochecha
G.fill(forma([(84, 86), (90, 80), (96, 84), (92, 92), (86, 94)], 6), ASA)
G.contorno(corpo, 1.4)

# ---------- asa: preta com duas barras brancas e as penas primárias ----------
asa = forma([(138, 96), (174, 88), (208, 98), (238, 120), (262, 146), (250, 150), (222, 146), (186, 138), (156, 124), (140, 110)], 8)
G.fill(asa, ASA)
ombro = forma([(138, 96), (164, 90), (176, 102), (160, 114), (142, 110)], 6)
G.fill(ombro, "#4f6a5a")
G.escamas(ombro, 5, 2, w=.35, op=.5, cor=PAPER)
# barras brancas
barra1 = forma([(156, 96), (164, 94), (176, 108), (184, 130), (176, 132), (166, 114)], 6)
G.fill(barra1, PAPER); G.hachura(barra1, 70, 1.5, lambda p: 1 if p[0] > 172 else 0, .5, op=.35); G.contorno(barra1, .7)
barra2 = forma([(184, 100), (190, 100), (198, 118), (200, 138), (194, 138), (190, 120)], 6)
G.fill(barra2, OURO); G.contorno(barra2, .7)
# pontas das primárias em leque, com borda clara
for k in range(5):
    b = (214 + k * 9, 128 + k * 4.4)
    G.curva([b, (b[0] + 18, b[1] + 8), (b[0] + 30 - k * 2, b[1] + 15 - k)], .7, PAPER, .55)
for k in range(7):
    t = k / 6
    a = (196 + t * 44, 112 + t * 26); b = (214 + t * 46, 140 + t * 10)
    G.traco([a, b], .5, PAPER, .45)
G.hachura(asa, 40, 1.6, luz(asa, (-.2, -1)), .55, op=.4, cor=PAPER, w=.3)
G.contorno(asa, 1.1)

# ---------- bico e olho ----------
bico = forma([(86, 84), (66, 92), (64, 95), (86, 101)], 6)
G.fill(bico, "#9fa3a0"); G.traco([(66, 94), (86, 93)], .6, INK, .9); G.hachura(bico, 0, 1.2, lambda p: 1 if p[1] > 94 else 0, .5, op=.45)
G.contorno(bico, .9)
G.add(f'<circle cx="104" cy="82" r="3.8" fill="{INK}"/><circle cx="103" cy="80.8" r="1.2" fill="{PAPER}"/>')
G.add(f'<circle cx="104" cy="82" r="5" fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".6"/>')

G.salvar(OUT)
