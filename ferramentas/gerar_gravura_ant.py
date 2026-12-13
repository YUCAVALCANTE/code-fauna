#!/usr/bin/env python3
"""Gera img/jogos/arte/ant-api-gravura.svg: uma formiga-cortadeira (Atta) carregando um pedaço de folha, no estilo
das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da
sombra, pontilhado e o brilho da carapaça. Atrás, em creme e âmbar, o corte de um formigueiro com câmaras ligadas e
setas de pedido e resposta: o assunto do jogo (back-end e APIs). Paleta do Ant.api.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_ant.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/ant-api-gravura.svg"
INK, PAPER, AMBAR = "#140f07", "#f6eedb", "#e7b04a"
QUI, QUI_L, QUI_D = "#8e3f22", "#c56a3e", "#55230f"
VERDE, VERDE_D = "#7ea35a", "#4f7436"
G = Gravura((0, 0, 340, 220), INK, PAPER, seed=808)
M = mascara(G, "aa", 220, 80, 200)

# ---------- fundo: formigueiro em corte, com pedido e resposta ----------
cam = [(196, 28), (262, 22), (316, 48), (230, 70), (300, 96)]
f = [f'<ellipse cx="{x}" cy="{y}" rx="18" ry="9"/>' for x, y in cam]
for a, b in [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4)]:
    f.append(f'<path d="{line(catmull([cam[a], ((cam[a][0] + cam[b][0]) / 2, (cam[a][1] + cam[b][1]) / 2 + 6), cam[b]], 6))}" stroke-width="5" stroke-opacity=".35"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".4" {M}>{"".join(f)}</g>')
G.add(f'<path d="M150,8 Q240,0 338,10" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".35" {M}/>')
G.add(f'<defs><marker id="aa-seta" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{AMBAR}"/></marker></defs>')
G.add(f'<g stroke="{AMBAR}" stroke-width="1.1" fill="none" opacity=".85" {M}><path d="M214,26 H242" marker-end="url(#aa-seta)"/>'
      f'<path d="M244,74 H214" stroke-dasharray="3 2" marker-end="url(#aa-seta)"/><path d="M282,36 L300,44" marker-end="url(#aa-seta)"/></g>')
G.add(f'<g fill="{PAPER}" opacity=".55" {M}>' + "".join(f'<rect x="{x - 6}" y="{y - 1}" width="{w}" height="2" rx="1"/>' for x, y, w in [(196, 27, 10), (262, 21, 12), (316, 47, 8), (230, 69, 10), (300, 95, 12)]) + '</g>')

# ---------- chão ----------
G.chao(10, 330, 194, 40, PAPER, .45)
for _ in range(30):
    x = random.uniform(10, 330); y = random.uniform(196, 210)
    G.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{random.uniform(1, 3):.1f}" ry="{random.uniform(.8, 1.8):.1f}" fill="none" stroke="{PAPER}" stroke-width=".5" opacity=".4"/>')

# ---------- pernas (as de trás primeiro) ----------
def perna(pts, w=2.2, cor=QUI_D):
    G.traco(pts, w + 1.2, INK); G.traco(pts, w, cor)
    for p in pts[1:-1]: G.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{w * .7:.1f}" fill="{cor}" stroke="{INK}" stroke-width=".5"/>')
    for k in range(3):
        a, b = pts[-2], pts[-1]
        t = .4 + k * .2
        p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        G.traco([p, (p[0] + 2.4, p[1] - 1.2)], .5, INK, .8)

for pts in ([(150, 116), (134, 142), (116, 186)], [(166, 120), (176, 150), (192, 188)], [(180, 118), (214, 140), (246, 186)]):
    perna(pts, 1.8, QUI_D)

# ---------- gáster, pecíolo, tórax ----------
gaster = oval((254, 124), 52, 36, 14)
sh = peca(G, gaster, QUI, pontos=380, passo=1.9)
for k in range(4):
    c = (226 + k * 16, 102 + k * 6)
    G.curva([(c[0] - 4, c[1] - 8), (c[0] + 2, c[1] + 14), (c[0] - 2, c[1] + 34)], .6, INK, .45)
G.add(f'<path d="M232,100 q22,-10 44,2" fill="none" stroke="{PAPER}" stroke-width="2.4" opacity=".55" stroke-linecap="round"/>')
G.pelo(gaster, 40, lambda p: 120, (2, 4), op=.5, w=.35)
for c, r in (((198, 112), 9), ((210, 116), 7)):
    n = oval(c, r * .8, r, 0)
    peca(G, n, QUI, pontos=30, contorno=1.0)
torax = forma([(128, 100), (150, 86), (178, 90), (194, 104), (188, 120), (160, 124), (136, 118)], 8)
peca(G, torax, QUI, pontos=160, passo=1.8)
G.add(f'<path d="M144,94 q14,-8 30,-2" fill="none" stroke="{PAPER}" stroke-width="1.8" opacity=".55" stroke-linecap="round"/>')
G.traco([(170, 88), (174, 78), (180, 76)], 1.2, QUI_D); G.traco([(184, 94), (190, 84)], 1.1, QUI_D)

# pernas da frente (por cima)
for pts in ([(146, 120), (126, 140), (100, 190)], [(164, 122), (160, 150), (176, 192)], [(182, 120), (204, 146), (226, 194)]):
    perna(pts, 2.2, QUI)

# ---------- pedaço de folha carregado ----------
peda = forma([(66, 112), (58, 70), (44, 30), (70, 14), (104, 22), (112, 50), (96, 84), (78, 112)], 8)
G.fill(peda, VERDE)
for k in range(6):
    G.curva([(74, 110), (70 + k * 6, 60 - k * 2), (52 + k * 10, 24 + k * 1)], .45, VERDE_D, .8)
G.hachura(peda, 70, 1.7, lambda p: 1 if p[0] > 86 else 0, .5, op=.45)
G.contorno(peda, 1.0)

# ---------- cabeça, mandíbulas, olho, antenas ----------
cab = oval((102, 100), 30, 24, -12)
peca(G, cab, QUI, pontos=180, passo=1.8)
G.add(f'<path d="M86,84 q12,-8 26,-4" fill="none" stroke="{PAPER}" stroke-width="1.6" opacity=".55" stroke-linecap="round"/>')
for d in (0, 6):
    G.add(f'<path d="M{78 - d},{108 + d} q-12,0 -14,-8 q6,2 12,0 q-4,4 2,8z" fill="{QUI_D}" stroke="{INK}" stroke-width=".8"/>')
G.add(f'<ellipse cx="96" cy="92" rx="6" ry="4.6" fill="#1f120a" stroke="{INK}" stroke-width=".6" transform="rotate(-12 96 92)"/>')
G.escamas(oval((96, 92), 5.4, 4, -12), 2, .8, w=.3, op=.6, cor=PAPER)
G.add(f'<circle cx="94.4" cy="90.6" r="1" fill="{PAPER}" opacity=".8"/>')
for base, cot, ponta in [((100, 80), (92, 44), (60, 34)), ((108, 82), (110, 48), (84, 30))]:
    G.traco([base, cot], 1.6, QUI_D); G.traco([base, cot], .5, INK)
    seg = catmull([cot, ((cot[0] + ponta[0]) / 2, cot[1] - 6), ponta], 6)
    G.traco(seg, 1.2, QUI_D)
    for p in seg[2::3]: G.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="1" fill="{QUI}" stroke="{INK}" stroke-width=".35"/>')

G.salvar(OUT)
