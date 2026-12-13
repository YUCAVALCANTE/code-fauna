#!/usr/bin/env python3
"""Gera img/jogos/arte/heron-arch-gravura.svg: uma garça-real (Ardea cinerea) de pé na água rasa, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas em meias-luas,
hachura no lado da sombra, pontilhado, o pescoço em S, a crista preta e as plumas do peito. Atrás, em creme, uma
planta baixa de módulos ligados (um diagrama de arquitetura): o assunto do jogo (arquitetura de software).
Paleta do Heron.arch. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_heron.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/heron-arch-gravura.svg"
INK, PAPER, CREME = "#071a1e", "#eef5f4", "#f1e6c8"
CINZA, CINZA_L, CINZA_D, BRANCO, PRETO, BICO = "#97a5ab", "#d3dcdf", "#56656b", "#eef0ec", "#1b2226", "#e3b44a"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=1758)
M = mascara(G, "ha", 250, 80, 190)

# ---------- fundo: planta de módulos ----------
mods = [(206, 18, 48, 30), (270, 18, 50, 30), (206, 70, 36, 26), (256, 66, 64, 34), (292, 118, 34, 26)]
f = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2"/>' for x, y, w, h in mods)
f += "".join(f'<path d="M{x + 4},{y + h - 6} h{w - 8}" stroke-dasharray="2 2"/>' for x, y, w, h in mods)
f += '<path d="M254,33 h16 M230,48 v22 M288,48 v18 M310,100 v18 M242,83 h14"/>'
G.add(f'<g fill="none" stroke="{CREME}" stroke-width=".8" opacity=".5" {M}>{f}</g>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".4" opacity=".14" {M}>' + "".join(f'<path d="M{x},6 V150"/>' for x in range(196, 336, 10)) + "".join(f'<path d="M190,{y} H336"/>' for y in range(10, 150, 10)) + '</g>')
G.add(f'<g fill="{CREME}" opacity=".85" {M}>' + "".join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x, y in [(254, 33), (270, 33), (230, 48), (230, 70)]) + '</g>')

# ---------- água ----------
for k in range(8):
    y = 206 + k * 4
    for _ in range(4):
        a = random.uniform(0, 320); L = random.uniform(16, 60)
        G.traco([(a, y), (a + L, y)], .6, PAPER, .45 - k * .04)
for c, r in (((206, 207), 10), ((228, 207), 9)):
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r}" ry="2.4" fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".6"/>')

# ---------- pernas ----------
for pts in ([(206, 132), (210, 170), (206, 206)], [(222, 134), (236, 160), (222, 178), (228, 206)]):
    G.traco(pts, 3.6, INK); G.traco(pts, 2.4, "#b99c58")
    for p in pts[1:-1]: G.add(f'<circle cx="{p[0]}" cy="{p[1]}" r="2" fill="#b99c58" stroke="{INK}" stroke-width=".6"/>')
    for k in range(4):
        y = pts[-2][1] + (pts[-1][1] - pts[-2][1]) * (k + 1) / 5
        x = pts[-2][0] + (pts[-1][0] - pts[-2][0]) * (k + 1) / 5
        G.traco([(x - 1.4, y), (x + 1.4, y)], .5, INK, .7)

# ---------- corpo e asa ----------
corpo = forma([(158, 98), (180, 84), (214, 82), (246, 92), (270, 112), (286, 136), (262, 140), (230, 138), (196, 134), (170, 122)], 8)
peca(G, corpo, CINZA, pontos=300, passo=1.9)
asa = forma([(184, 92), (216, 88), (248, 100), (276, 124), (296, 146), (268, 142), (236, 132), (204, 120)], 8)
G.fill(asa, CINZA_D)
G.escamas(forma([(186, 94), (216, 90), (234, 102), (214, 114), (192, 108)], 6), 5, 2, w=.4, op=.55, cor=CINZA_L)
for k in range(7):
    t = k / 6
    a = (226 + t * 30, 106 + t * 18); b = (262 + t * 30, 128 + t * 12)
    G.curva([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 2), b], .5, CINZA_L, .6)
G.hachura(asa, 40, 1.7, luz(asa, (-.3, -1)), .5, op=.45)
G.contorno(asa, 1.0)
# plumas do peito caindo
for k in range(12):
    b = (164 + k * 2.4, 104 + k * 2.2)
    G.curva([b, (b[0] - 4, b[1] + 14), (b[0] - 2 + random.uniform(-3, 3), b[1] + 26)], .7, BRANCO, .9)
    G.curva([b, (b[0] - 4, b[1] + 14), (b[0] - 2, b[1] + 26)], .35, INK, .5)

# ---------- pescoço em S e cabeça ----------
esp = [(176, 96), (160, 86), (150, 70), (156, 54), (150, 40), (134, 32)]
pol, sp, l1, l2 = tubo(esp, [10, 8, 6.5, 6, 6.5, 8])
G.fill(pol, BRANCO)
G.hachura(pol, 70, 1.6, lambda p: 1 if p[0] > 156 else 0, .5, op=.4)
for i in range(4, len(sp) - 6, 3):
    G.add(f'<circle cx="{(sp[i][0] + l1[i][0]) / 2:.1f}" cy="{(sp[i][1] + l1[i][1]) / 2:.1f}" r=".9" fill="{PRETO}"/>')
G.contorno(pol, 1.1)
cab = forma([(118, 34), (126, 24), (142, 24), (150, 32), (146, 42), (130, 44), (118, 42)], 6)
G.fill(cab, BRANCO); G.contorno(cab, 1.0)
G.fill(forma([(130, 26), (146, 26), (176, 18), (182, 22), (150, 32), (132, 32)], 6), PRETO)
G.curva([(150, 30), (172, 22), (190, 24)], .9, PRETO)
bico = forma([(120, 32), (90, 36), (66, 40), (90, 42), (120, 42)], 6)
G.fill(bico, BICO); G.traco([(68, 40), (118, 38)], .5, INK, .8); G.hachura(bico, 0, 1.1, lambda p: 1 if p[1] > 40 else 0, .5, op=.45); G.contorno(bico, .8)
G.add(f'<circle cx="126" cy="32" r="2.2" fill="#e8c24a" stroke="{INK}" stroke-width=".5"/><circle cx="126" cy="32" r="1" fill="{INK}"/>')

G.salvar(OUT)
