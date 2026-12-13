#!/usr/bin/env python3
"""Gera img/jogos/arte/raccoon-ml-gravura.svg: um guaxinim (Procyon lotor) sentado examinando uma fruta, no estilo
das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo em traços
curtos, hachura no lado da sombra, pontilhado, a máscara preta e a cauda com anéis. Atrás, em creme e âmbar, um gráfico
de dispersão com duas classes de pontos e a fronteira de decisão: o assunto do jogo (machine learning clássico).
Paleta do Raccoon.ml. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_raccoon.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, dentro, caixa

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/raccoon-ml-gravura.svg"
INK, PAPER, AMBAR = "#0b0b22", "#f1efe6", "#f0b44c"
PELO, PELO_L, PELO_D, PRETO, BRANCO = "#8d8a86", "#c8c4bc", "#55524f", "#1f1d1d", "#ece8de"
G = Gravura((0, 0, 330, 250), INK, PAPER, seed=1780)
M = mascara(G, "rc", 240, 90, 190)

# ---------- fundo: dispersão com duas classes e a fronteira ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".4" {M}><path d="M192,14 V140 H326"/>' +
      "".join(f'<path d="M{x},140 v3"/>' for x in range(206, 326, 20)) + "".join(f'<path d="M192,{y} h-3"/>' for y in range(24, 140, 20)) + '</g>')
pts_a, pts_b = [], []
while len(pts_a) < 16:
    p = (random.gauss(230, 16), random.gauss(104, 16))
    if 196 < p[0] < 320 and 18 < p[1] < 136 and p[1] > 30 + (p[0] - 192) * .7: pts_a.append(p)
while len(pts_b) < 16:
    p = (random.gauss(290, 16), random.gauss(46, 16))
    if 196 < p[0] < 320 and 18 < p[1] < 136 and p[1] < 30 + (p[0] - 192) * .7 - 6: pts_b.append(p)
G.add(f'<g fill="{PAPER}" opacity=".6" {M}>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2"/>' for x, y in pts_a) + '</g>')
G.add(f'<g fill="none" stroke="{AMBAR}" stroke-width="1.1" opacity=".85" {M}>' + "".join(f'<rect x="{x - 2:.1f}" y="{y - 2:.1f}" width="4" height="4" transform="rotate(45 {x:.1f} {y:.1f})"/>' for x, y in pts_b) + '</g>')
G.add(f'<path d="{line(catmull([(198, 24), (240, 50), (276, 84), (320, 122)], 8))}" fill="none" stroke="{AMBAR}" stroke-width="1.3" stroke-dasharray="4 3" opacity=".8" {M}/>')

# ---------- chão ----------
G.chao(20, 320, 236, 40, PAPER, .4)
for x in range(30, 320, 10):
    if random.random() < .5:
        h = random.uniform(4, 10); G.curva([(x, 238), (x + random.uniform(-2, 2), 238 - h / 2), (x + random.uniform(-3, 3), 238 - h)], .5, PAPER, .4)

# ---------- cauda com anéis ----------
cauda = forma([(196, 214), (230, 206), (262, 184), (280, 150), (282, 118), (270, 112), (262, 140), (246, 172), (218, 194), (192, 202)], 8)
G.fill(cauda, PELO)
for k in range(6):
    t = k / 6
    a = catmull([(196, 214), (230, 206), (262, 184), (280, 150), (282, 118)], 6)
    b = catmull([(192, 202), (218, 194), (246, 172), (262, 140), (270, 112)], 6)
    i = int(t * (len(a) - 1)); j = int(t * (len(b) - 1))
    i2 = min(i + 3, len(a) - 1); j2 = min(j + 3, len(b) - 1)
    G.fill([a[i], a[i2], b[j2], b[j]], PRETO, .92)
G.pelo(cauda, 160, lambda p: math.degrees(math.atan2(p[1] - 160, p[0] - 230)) + 90, (3, 6), op=.5, w=.4, cor=PELO_L)
G.hachura(cauda, -20, 1.8, luz(cauda, (-.6, -.6)), .55, op=.45)
G.contorno(cauda, 1.2)

# ---------- corpo sentado ----------
corpo = forma([(128, 226), (116, 190), (120, 152), (140, 128), (170, 122), (196, 140), (210, 176), (208, 210), (190, 228), (154, 232)], 8)
peca(G, corpo, PELO, pelo=360, dir_pelo=lambda p: 100 + (p[0] - 165) * .5, comp=(3, 7), pontos=260)
G.fill(forma([(130, 210), (124, 180), (132, 154), (146, 144), (152, 176), (150, 212)], 8), PELO_L, .6)
G.curva([(176, 170), (200, 182), (206, 206), (196, 222)], .8, INK, .55)
for x in (134, 166):
    p = forma([(x - 12, 226), (x + 10, 226), (x + 12, 234), (x - 14, 234)], 4)
    G.fill(p, PRETO); G.contorno(p, .8)
    for d in (-8, -3, 2, 7): G.traco([(x + d, 230), (x + d - 1, 235)], .5, PAPER, .5)

# ---------- cabeça com máscara ----------
cab = forma([(96, 104), (106, 84), (126, 72), (152, 70), (172, 82), (178, 104), (170, 124), (148, 134), (122, 132), (102, 122), (88, 112)], 8)
peca(G, cab, PELO, pelo=180, dir_pelo=lambda p: 180 + (p[1] - 100) * .8, comp=(2.5, 5), pontos=150, passo=1.8)
for pts, cor in ([[(128, 78), (134, 50), (150, 74)], PELO_D], [[(150, 74), (162, 48), (172, 82)], PELO]):
    o = forma(pts + [((pts[0][0] + pts[2][0]) / 2, pts[0][1] + 3)], 4)
    G.fill(o, cor)
    G.fill(forma([(pts[0][0] + 4, pts[0][1] - 1), (pts[1][0], pts[1][1] + 7), (pts[2][0] - 4, pts[2][1] - 2)], 4), BRANCO, .9)
    G.contorno(o, 1.0)
G.fill(forma([(88, 106), (96, 98), (112, 92), (130, 90), (150, 96), (164, 106), (152, 112), (132, 106), (114, 106), (98, 112)], 8), PRETO)
G.fill(forma([(98, 90), (116, 84), (140, 84), (156, 90), (140, 92), (116, 92)], 6), BRANCO, .9)
G.fill(forma([(84, 112), (98, 112), (120, 112), (128, 124), (110, 128), (92, 122)], 6), BRANCO)
G.add(f'<circle cx="122" cy="100" r="3.4" fill="#2a1e14" stroke="{PAPER}" stroke-width=".5" stroke-opacity=".5"/><circle cx="121" cy="99" r="1" fill="{PAPER}"/>')
G.add(f'<ellipse cx="86" cy="110" rx="4" ry="3.2" fill="{PRETO}"/><circle cx="85" cy="109" r=".9" fill="{PAPER}" opacity=".6"/>')
for k in range(4): G.curva([(96, 114 + k * 1.5), (80 - k * 2, 112 + k * 3), (64 - k * 3, 110 + k * 5)], .4, PAPER, .55)

# ---------- patas segurando uma fruta ----------
fr = oval((104, 150), 10, 9, 0)
G.fill(fr, "#b3404a"); G.hachura(fr, 50, 1.3, lambda p: 1 if p[0] > 106 else 0, .5, op=.5)
G.add(f'<circle cx="100" cy="146" r="2" fill="{PAPER}" opacity=".7"/>'); G.contorno(fr, 1.0)
G.traco([(104, 141), (106, 134)], 1.1, INK); G.add(f'<path d="M106,136 q6,-6 12,-2 q-6,4 -12,2z" fill="#6f9a5a" stroke="{INK}" stroke-width=".6"/>')
for c, ang in (((118, 150), 180), ((96, 162), -20)):
    m = oval(c, 7, 5, ang)
    G.fill(m, PRETO); G.contorno(m, .8)
    for d in (-3, 0, 3): G.traco([(c[0] - 5, c[1] + d), (c[0] - 8, c[1] + d)], .7, PRETO)

G.salvar(OUT)
