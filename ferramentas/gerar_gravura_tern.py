#!/usr/bin/env python3
"""Gera img/jogos/arte/tern-net-gravura.svg: um trinta-réis (Sterna hirundo, andorinha-do-mar) em voo sobre o mar,
no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas das
asas em leque, hachura no lado da sombra, pontilhado, boné preto, bico vermelho e a cauda em forquilha. Atrás, em
branco e amarelo, uma rede de nós e ligações com pacotes no caminho: o assunto do jogo (redes de computadores).
Paleta do Tern.net. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_tern.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/tern-net-gravura.svg"
INK, PAPER, AMARELO = "#0b2242", "#ffffff", "#f2c230"
BRANCO, BRANCO_S, CINZA, CINZA_L, CINZA_D = "#fbfaf6", "#cfd8e3", "#b8c3cf", "#dfe5ec", "#5d6b7a"
PRETO, BICO, BICO_D = "#15181d", "#e2452f", "#9e2a1b"
VB = (0, 0, 340, 230)
G = Gravura(VB, INK, PAPER, seed=1758)

G.add(f'<defs><radialGradient id="tn-fade" cx="170" cy="110" r="200" gradientUnits="userSpaceOnUse">'
      '<stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="tn-mask"><rect x="0" y="0" width="340" height="230" fill="url(#tn-fade)"/></mask></defs>')
# ---------- fundo: rede ----------
nos = [(24, 30), (70, 18), (60, 64), (24, 110), (120, 36), (300, 60), (322, 112), (276, 140), (318, 24), (40, 160), (150, 172), (256, 186)]
lig = [(0, 1), (0, 2), (1, 2), (2, 3), (1, 4), (5, 6), (5, 7), (6, 7), (5, 8), (3, 9), (9, 10), (10, 11), (11, 7)]
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".35" stroke-dasharray="2 3" mask="url(#tn-mask)">' +
      "".join(f'<path d="{line([nos[a], nos[b]])}"/>' for a, b in lig) + '</g>')
G.add(f'<g fill="{INK}" stroke="{PAPER}" stroke-width="1" opacity=".75" mask="url(#tn-mask)">' +
      "".join(f'<rect x="{x - 3.5}" y="{y - 3.5}" width="7" height="7" rx="1.5" transform="rotate(45 {x} {y})"/>' for x, y in nos) + '</g>')
for a, b, t in [(0, 2, .5), (5, 7, .4), (9, 10, .6), (10, 11, .3)]:
    x = nos[a][0] + (nos[b][0] - nos[a][0]) * t; y = nos[a][1] + (nos[b][1] - nos[a][1]) * t
    G.add(f'<rect x="{x - 3}" y="{y - 2.2}" width="6" height="4.4" rx="1" fill="{AMARELO}" opacity=".9"/>')

# ---------- mar ----------
for k in range(9):
    y = 198 + k * 3.6
    for _ in range(4):
        a = random.uniform(0, 320); L = random.uniform(20, 70)
        pts = [(a + i * 4, y + math.sin(i * .9) * 1.2) for i in range(int(L / 4))]
        if len(pts) > 1: G.traco(pts, .6, PAPER, .5 - k * .04)

# ---------- asa de trás (para cima) ----------
asa2 = forma([(150, 102), (166, 74), (198, 44), (244, 18), (296, 4), (304, 8), (268, 30), (230, 60), (198, 92), (178, 106)], 8)
G.fill(asa2, CINZA)
for k in range(9):
    t = k / 8
    b = (164 + t * 22, 100 - t * 6); e = (200 + t * 100, 50 - t * 44)
    G.traco([b, e], .45, CINZA_D, .6)
G.hachura(asa2, 30, 1.8, lambda p: 1 if p[1] > 60 else .4, .5, op=.4)
G.fill(forma([(250, 18), (296, 4), (304, 8), (276, 24)], 6), CINZA_D, .9)
G.contorno(asa2, 1.0)

# ---------- cauda em forquilha ----------
for pts in ([(232, 110), (276, 98), (326, 80), (330, 82), (280, 104), (236, 118)], [(232, 116), (280, 120), (328, 132), (328, 136), (278, 128), (232, 122)]):
    c = forma(pts, 6); G.fill(c, BRANCO); G.hachura(c, 0, 1.4, lambda p: 1 if p[1] > 112 else 0, .5, op=.35); G.contorno(c, .9)

# ---------- corpo ----------
corpo = forma([(78, 102), (92, 92), (114, 88), (150, 92), (196, 100), (232, 108), (248, 114), (234, 122), (196, 128), (150, 130),
               (116, 126), (94, 118), (80, 112)], 8)
sh = luz(corpo, (-.3, -1))
G.fill(corpo, BRANCO)
G.fill(forma([(120, 92), (196, 100), (230, 108), (196, 104), (150, 98)], 6), CINZA_L)
G.hachura(corpo, -12, 1.7, sh, .55, op=.45)
G.hachura(corpo, 40, 2.4, sh, .72, op=.3, w=.4)
G.pontilhado(corpo, 300, lambda p: sh(p) ** 1.5, op=.5)
G.contorno(corpo, 1.3)
# boné preto
bone = forma([(78, 102), (86, 92), (104, 86), (124, 88), (136, 96), (118, 98), (98, 102), (86, 106)], 8)
G.fill(bone, PRETO); G.pelo(bone, 40, lambda p: 5, (2, 4), op=.5, w=.35, cor=PAPER); G.contorno(bone, .9)
G.add(f'<circle cx="94" cy="98" r="2.4" fill="#000"/><circle cx="93.4" cy="97.2" r=".8" fill="{PAPER}"/>')
# bico
bico = forma([(82, 100), (62, 103), (40, 108), (62, 110), (82, 110)], 6)
G.fill(bico, BICO); G.hachura(bico, 0, 1.1, lambda p: 1 if p[1] > 107 else 0, .5, op=.5); G.traco([(42, 108), (80, 106)], .5, BICO_D)
G.fill(forma([(44, 107), (40, 108), (46, 109)], 3), PRETO)
G.contorno(bico, .8)

# ---------- asa da frente (para baixo e para trás) ----------
asa = forma([(128, 104), (156, 106), (184, 122), (214, 150), (244, 184), (262, 212), (254, 214), (222, 188), (186, 158), (150, 132), (130, 118)], 8)
G.fill(asa, CINZA_L)
for k in range(10):
    t = k / 9
    b = (150 + t * 36, 118 + t * 14); e = (186 + t * 74, 160 - t * 4 + t * t * 54)
    G.traco([b, e], .5, CINZA_D, .6)
cob = forma([(128, 104), (156, 106), (176, 116), (160, 128), (134, 118)], 6)
G.escamas(cob, 5, 2, w=.4, op=.45, cor=CINZA_D)
G.hachura(asa, 60, 1.7, luz(asa, (1, -.6)), .5, op=.45)
G.fill(forma([(234, 178), (262, 212), (254, 214), (230, 190)], 6), CINZA_D, .9)
G.contorno(asa, 1.1)

G.salvar(OUT)
