#!/usr/bin/env python3
"""Gera img/jogos/arte/orca-ml-gravura.svg: uma orca (Orcinus orca) nadando junto à superfície, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura, pontilhado, o
brilho na pele preta em traços claros, a mancha branca do olho, a sela cinza e a nadadeira alta. Atrás, em creme e
ciano, um fluxo de modelos versionados (dados, treino, avaliação, produção, monitoramento) que volta ao começo: o assunto
do jogo (engenharia de IA e MLOps). Paleta do Orca.ml. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_orca.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/orca-ml-gravura.svg"
INK, PAPER, CIANO = "#04121c", "#e9f5fa", "#7fd0e8"
PRETO, PRETO_L, BRANCO, SELA = "#161c22", "#3a4652", "#f1f4f2", "#9aa6ae"
G = Gravura((0, 0, 350, 220), INK, PAPER, seed=1758)
M = mascara(G, "oc", 240, 60, 190)

# ---------- fundo: ciclo de vida do modelo ----------
nos = [(206, 22), (250, 16), (294, 26), (318, 60), (282, 84), (232, 78)]
G.add(f'<path d="{line(catmull(nos, 8, closed=True))}Z" fill="none" stroke="{CIANO}" stroke-width="1" stroke-dasharray="3 3" opacity=".7" {M}/>')
for i, (x, y) in enumerate(nos):
    G.add(f'<g {M}><circle cx="{x}" cy="{y}" r="7.5" fill="#0f2a3d" stroke="{PAPER}" stroke-width=".9" opacity=".8"/>'
          f'<text x="{x}" y="{y + 2.6}" font-family="monospace" font-size="7" fill="{CIANO}" text-anchor="middle" opacity=".9">v{i + 1}</text></g>')

# ---------- mar: superfície, ondas e reflexo ----------
for k in range(10):
    y = 150 + k * 7
    for _ in range(5):
        a = random.uniform(-10, 340); L = random.uniform(20, 80)
        pts = [(a + i * 5, y + math.sin(i * .8 + k) * 1.4) for i in range(int(L / 5))]
        if len(pts) > 1: G.traco(pts, .7 if k < 3 else .5, PAPER if k % 2 else CIANO, .55 - k * .045)
G.curva([(10, 148), (90, 144), (180, 150), (260, 146), (340, 150)], 1.0, PAPER, .5)

# ---------- corpo ----------
corpo = forma([(40, 124), (58, 106), (96, 92), (150, 88), (210, 94), (262, 108), (300, 124), (326, 140), (300, 142), (262, 140),
               (210, 146), (150, 150), (96, 148), (56, 140)], 10)
G.fill(corpo, PRETO)
barriga = forma([(46, 132), (70, 136), (110, 140), (150, 142), (196, 140), (230, 138), (200, 148), (150, 150), (96, 148), (56, 140)], 8)
G.fill(barriga, BRANCO)
G.hachura(barriga, 4, 1.5, lambda p: 1 if p[1] > 143 else 0, .5, op=.4)
mancha = forma([(78, 104), (96, 98), (114, 100), (110, 108), (92, 110)], 8)
G.fill(mancha, BRANCO)
sela = forma([(170, 92), (196, 90), (226, 96), (210, 104), (180, 102)], 8)
G.fill(sela, SELA, .85)
G.pelo(sela, 30, lambda p: 0, (3, 6), op=.4, w=.3)
lz = luz(corpo, (-.4, -1))
G.hachura(corpo, -10, 2.0, lambda p: (1 - lz(p)) * (0 if p[1] > 132 else 1), .55, op=.35, cor=PAPER, w=.4)
G.pontilhado(corpo, 160, lambda p: (1 - lz(p)) ** 2 * (p[1] < 130), op=.35, cor=PAPER)
G.add(f'<path d="{line(catmull([(62, 108), (110, 94), (170, 90), (240, 100)], 8))}" fill="none" stroke="{PAPER}" stroke-width="1.6" opacity=".45" stroke-linecap="round"/>')
G.contorno(corpo, 1.3, PRETO_L)
# nadadeira dorsal alta
dorsal = forma([(176, 92), (190, 60), (196, 30), (204, 26), (210, 52), (222, 94)], 8)
G.fill(dorsal, PRETO)
G.hachura(dorsal, 70, 1.8, lambda p: 1 if p[0] < 198 else 0, .5, op=.35, cor=PAPER, w=.35)
G.contorno(dorsal, 1.2, PRETO_L)
# nadadeira peitoral e cauda
peit = forma([(104, 140), (122, 144), (126, 166), (116, 174), (106, 160)], 6)
G.fill(peit, PRETO); G.hachura(peit, 60, 1.6, lambda p: 1 if p[0] < 114 else 0, .5, op=.35, cor=PAPER, w=.35); G.contorno(peit, 1.0, PRETO_L)
cauda = forma([(300, 130), (322, 132), (342, 112), (346, 116), (334, 138), (346, 160), (342, 164), (320, 142)], 6)
G.fill(cauda, PRETO); G.contorno(cauda, 1.0, PRETO_L)
# olho, boca, respiradouro
G.add(f'<circle cx="74" cy="114" r="1.6" fill="#000" stroke="{PAPER}" stroke-width=".4" stroke-opacity=".6"/>')
G.curva([(42, 126), (60, 130), (84, 130)], .7, PRETO_L)
G.add(f'<path d="M110,90 q4,-2 8,0" stroke="{PAPER}" stroke-width=".8" fill="none" opacity=".7"/>')
# respingos do respiradouro
for _ in range(14):
    a = random.uniform(-2.4, -.8); r = random.uniform(6, 22)
    G.add(f'<circle cx="{114 + math.cos(a) * r:.1f}" cy="{86 + math.sin(a) * r:.1f}" r="{random.uniform(.6, 1.6):.1f}" fill="{PAPER}" opacity=".7"/>')

G.salvar(OUT)
