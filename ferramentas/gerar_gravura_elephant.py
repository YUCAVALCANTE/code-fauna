#!/usr/bin/env python3
"""Gera img/jogos/arte/elephant-gov-gravura.svg: um elefante-africano (Loxodonta africana) caminhando, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, rugas em traços curvos,
hachura no lado da sombra, pontilhado, a orelha grande, a tromba e a presa. Atrás, em creme e ouro, fichas de catálogo
ligadas por uma linhagem, com um selo de verificado: o assunto do jogo (governança de dados). Paleta do Elephant.gov.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_elephant.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/elephant-gov-gravura.svg"
INK, PAPER, OURO = "#06160f", "#f1ecdc", "#d6a443"
PELE, PELE_L, PELE_D, MARFIM = "#8d8f88", "#b9bab2", "#5a5c56", "#efe3c4"
G = Gravura((0, 0, 350, 240), INK, PAPER, seed=1902)
M = mascara(G, "el", 260, 60, 190)

# ---------- fundo: fichas de catálogo e linhagem ----------
fichas = [(214, 14), (276, 20), (242, 64), (304, 70)]
f = ""
for x, y in fichas:
    f += f'<rect x="{x}" y="{y}" width="40" height="28" rx="2"/><path d="M{x + 5},{y + 8} h22 M{x + 5},{y + 14} h28 M{x + 5},{y + 20} h16" stroke-dasharray="1.5 1.5"/><circle cx="{x + 20}" cy="{y - 3}" r="2"/>'
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".45" {M}>{f}</g>')
G.add(f'<g fill="none" stroke="{OURO}" stroke-width="1" opacity=".8" {M}><path d="M254,28 H276"/><path d="M234,42 V64"/><path d="M296,48 L312,70"/><path d="M282,78 H304"/></g>')
G.add(f'<g {M}><circle cx="332" cy="22" r="9" fill="none" stroke="{OURO}" stroke-width="1.3" opacity=".85"/><path d="M327,22 l4,4 l6,-8" fill="none" stroke="{OURO}" stroke-width="1.5" stroke-linecap="round" opacity=".9"/></g>')

# ---------- chão e capim seco ----------
G.chao(10, 340, 224, 46, PAPER, .45)
for x in range(14, 340, 8):
    if random.random() < .6:
        h = random.uniform(5, 14); G.curva([(x, 226), (x + random.uniform(-3, 3), 226 - h / 2), (x + random.uniform(-5, 5), 226 - h)], .5, OURO, .45)

def rugas(pol, n, ang=90, comp=(4, 9), op=.5):
    G.pelo(pol, n, lambda p: ang, comp, op=op, w=.45, curv=.45)

def perna(pts, cor, sombra=1):
    p = forma(pts, 6)
    G.fill(p, cor)
    rugas(p, 40, 0, (3, 6), .5)
    G.hachura(p, 70, 1.6, luz(p, (-1, 0)), .5 * sombra, op=.5)
    G.contorno(p, 1.1)

# pernas de trás (do lado de lá)
perna([(250, 150), (276, 150), (280, 190), (280, 222), (258, 224), (256, 190)], PELE_D)
perna([(142, 156), (166, 156), (166, 194), (168, 222), (146, 224), (144, 192)], PELE_D)

# pernas da frente (do lado de cá; o corpo cobre o alto)
perna([(266, 150), (296, 146), (300, 188), (302, 222), (276, 224), (274, 190)], PELE)
perna([(154, 156), (184, 152), (186, 190), (188, 222), (162, 224), (160, 192)], PELE)

# ---------- corpo ----------
corpo = forma([(116, 92), (150, 66), (204, 58), (262, 66), (300, 90), (312, 128), (302, 160), (270, 176), (210, 182), (150, 178), (118, 156), (106, 124)], 10)
sh = peca(G, corpo, PELE, pontos=500, passo=2.0)
for _ in range(60):
    x0, x1, y0, y1 = caixa(corpo); p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, corpo): G.curva([(p[0] - 5, p[1]), (p[0], p[1] + 2 * random.choice((-1, 1))), (p[0] + 5, p[1])], .45, INK, .4)
G.curva([(262, 70), (292, 104), (300, 140), (290, 170)], .9, INK, .5)
# cauda
G.curva([(306, 104), (318, 126), (320, 156)], 1.6, INK)
G.add(f'<path d="M316,152 l6,0 l1,10 l-4,4 l-4,-4z" fill="{INK}"/>')
for x in (162, 276, 146, 258):
    for d in (4, 10, 16): G.add(f'<path d="M{x + d},{223} a3,2 0 0 1 6,0" fill="{MARFIM}" stroke="{INK}" stroke-width=".5"/>')

# ---------- cabeça, tromba, presa ----------
esp = [(90, 120), (76, 140), (70, 166), (76, 192), (64, 206), (50, 202)]
pol, sp, l1, l2 = tubo(esp, [12, 10, 8, 6.5, 5, 4])
G.fill(pol, PELE)
for i in range(2, len(sp) - 1, 2): G.curva([l1[i], ((l1[i][0] + l2[i][0]) / 2, (l1[i][1] + l2[i][1]) / 2 + 1.5), l2[i]], .5, INK, .6)
G.hachura(pol, 0, 1.6, lambda p: 1 if p[0] > 76 else 0, .5, op=.45)
G.contorno(pol, 1.2)
cab = forma([(72, 86), (86, 62), (114, 52), (140, 60), (150, 84), (146, 112), (128, 132), (100, 136), (82, 122)], 8)
peca(G, cab, PELE, pontos=200, passo=1.9)
presa = forma([(96, 124), (88, 138), (74, 148), (62, 150), (70, 144), (82, 134), (90, 120)], 6)
G.fill(presa, MARFIM); G.hachura(presa, 40, 1.2, lambda p: 1 if p[1] > 140 else 0, .5, op=.45); G.contorno(presa, .9)
# orelha grande por cima
orelha = forma([(120, 60), (152, 48), (186, 58), (194, 90), (188, 126), (172, 146), (150, 150), (136, 132), (128, 104)], 8)
G.fill(orelha, PELE_L)
for k in range(9):
    a = (130 + k * 2, 70 + k * 8)
    G.curva([a, (156 + random.uniform(-4, 4), 80 + k * 7), (184, 66 + k * 8)], .45, PELE_D, .7)
G.hachura(orelha, -40, 1.8, luz(orelha, (1, -.2)), .5, op=.5)
G.pontilhado(orelha, 160, lambda p: luz(orelha, (1, -.2))(p) ** 1.4)
G.contorno(orelha, 1.3)
G.add(f'<ellipse cx="102" cy="88" rx="3" ry="2.2" fill="#2a1e14" stroke="{INK}" stroke-width=".5"/><circle cx="101.2" cy="87.4" r=".7" fill="{PAPER}"/>')
for k in range(3): G.curva([(94 + k * 2, 82 - k * 1.5), (102, 79 - k * 2), (110 - k, 82 - k * 1.5)], .5, INK, .6)

G.salvar(OUT)
