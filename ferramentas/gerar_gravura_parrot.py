#!/usr/bin/env python3
"""Gera img/jogos/arte/parrot-copy-gravura.svg: um papagaio-verdadeiro (Amazona aestiva) de perfil, pousado na borda de um balão de
fala, no estilo das gravuras de história natural do século XIX: contorno a traço, hachura no lado da sombra, penas em escama e pontilhado.
As marcas da espécie: a testa azul-turquesa, o amarelo em volta do olho e na garganta, o bico escuro e curvo, o vermelho no encontro
da asa e no espelho, a cauda curta, e os pés com dois dedos para a frente e dois para trás. No balão está o assunto do jogo: o
texto comprido riscado a lápis vermelho e a frase curta que ficou.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_parrot.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, dentro, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/parrot-copy-gravura.svg"
INK, PAPER = "#0c1b2c", "#fffaf0"
VERDE, VERDE_L, VERDE_D = "#2f8f4a", "#9bd27a", "#17543a"
AMAR, AMAR_D, AZUL, AZUL_L, VERM, VERM_D = "#fbcf3f", "#c98a1a", "#3c9fc4", "#a7def0", "#d9432f", "#8a2418"
MARINHO, BICO, BICO_L, PE, PE_L, IRIS = "#23518c", "#3a3840", "#84808a", "#77737a", "#bdb7ba", "#e8862a"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5301)


def pena(a, b, c, larg, cor, cl, w=.9):
    """Pena comprida com o cálamo claro e as barbas riscadas."""
    pol, e, l1, l2 = tubo([a, b, c], [larg * .75, larg, larg * .35], 12); G.fill(pol, cor)
    for i in range(3, len(e) - 1):
        j = max(0, i - 3); G.traco([e[j], l1[i]], .5, cl, .8 if i % 3 else .4); G.traco([e[j], l2[i]], .5, INK, .5)
    G.traco(e, 1, INK); G.traco(e, .45, PAPER, .8); G.contorno(pol, w); return pol


G.add('<g transform="translate(6 3)">')
# ---------- cauda: curta e reta na ponta, verde, com o vermelho na base das penas de fora ----------
for k in range(6):
    d = k * 3.4; a, b, c = (205 - d * .8, 138 + d * .5), (222 - d, 174 + d * .45), (239 - d * 1.6, 208 + d * .35)
    pol = pena(a, b, c, 6, VERDE if k % 2 else VERDE_D, VERDE_L)
    if k > 2:
        t = forma([(b[0] - 4, b[1] - 9), (b[0] + 4, b[1] - 11), (b[0] + 7, b[1] + 6), (b[0] + 2, b[1] + 11), (b[0] - 3, b[1] + 4)], 6)
        G.fill(t, VERM, .9); G.hachura(t, 62, 1.6, lambda p: 1, .5, op=.5)
    p = [q for q in pol if q[1] > c[1] - 12]; G.fill(p, AMAR, .75); G.contorno(pol, .9)

# ---------- o balão: papel com a ponta para baixo, o texto riscado e a frase que ficou ----------
bal = forma([(58, 168), (84, 161.5), (132, 160), (184, 161), (207, 167), (213, 180), (213, 205), (207, 216), (184, 222), (122, 223), (106, 230), (86, 233), (93, 223), (62, 220), (51, 209), (50, 184)], 9)
G.fill(bal, PAPER); sb = luz(bal, (-.4, -.9)); G.hachura(bal, 62, 2.4, sb, .72, op=.35); G.pontilhado(bal, 260, lambda p: sb(p) ** 1.5, op=.45); G.contorno(bal, 2)
for y, x1 in ((181, 194), (191, 180)):
    x = 70
    while x < x1: L = random.uniform(6, 17); G.traco([(x, y), (min(x + L, x1), y)], 2.4, INK, .5); x += L + 4
G.curva([(64, 186), (88, 178), (106, 193), (128, 180), (148, 194), (170, 181), (186, 194), (200, 184)], 2.6, VERM)
bt = forma([(70, 203), (100, 202), (134, 202.5), (138, 209), (134, 216), (100, 216.6), (70, 216), (67, 209)], 7); G.fill(bt, VERDE); G.hachura(bt, 62, 1.9, luz(bt), .55, op=.5); G.contorno(bt, 1.2); G.traco([(80, 209.3), (104, 209.3)], 3, PAPER); G.traco([(110, 209.3), (125, 209.3)], 3, PAPER)


# ---------- pés: dois dedos para a frente e dois para trás, agarrados na borda ----------
def pe(x, y):
    can = tubo([(x + 5, y - 15), (x + 2, y - 8), (x, y)], [5, 4.3, 4.6])[0]; G.fill(can, PE); G.hachura(can, 10, 1.9, lambda p: 1, .5, op=.7); G.contorno(can, 1)
    for dx, dy in ((15, 8), (10, 10.5), (-9, 11), (-15, 8)):
        u = [(x, y - 1), (x + dx * .55, y - 2.6), (x + dx * .95, y + dy * .35), (x + dx, y + dy)]
        for w, c in ((6.8, INK), (4.7, PE)): G.curva(u, w, c)
        for t in (.3, .55, .8): X, Y = x + dx * t, y - 2.6 + (dy * .6) * t * t; G.traco([(X - 1.6, Y - 1.3), (X + 1.6, Y + 1.3)], .6, PE_L)
        g = [(x + dx, y + dy - .5), (x + dx * 1.07, y + dy + 3), (x + dx * .95, y + dy + 6)]
        G.curva(g, 2.9, INK); G.curva(g, 1.2, BICO_L)
pe(176, 162); pe(147, 162)

# ---------- corpo ----------
corpo = forma([(103, 31), (112, 19), (127, 12), (144, 15), (157, 26), (163, 42), (171, 60), (187, 84), (202, 112), (209, 136), (205, 150), (192, 157), (176, 158), (157, 156), (137, 147), (121, 131), (111, 111), (108, 90), (110, 74), (103, 62), (99, 48)], 9)
G.contorno(corpo, 4, PAPER, .8); G.fill(corpo, VERDE); sh = luz(corpo, (-.6, -.65))
peito = forma([(112, 78), (126, 84), (138, 100), (148, 126), (162, 148), (157, 155), (137, 147), (121, 131), (111, 111), (108, 92)], 8); G.fill(peito, VERDE_L, .6)
DIR = lambda p: 62 if p[1] > 70 else 30
dentro_ = [(c[0] + (152 - c[0]) * .07, c[1] + (92 - c[1]) * .05) for c in corpo]      # as penas não passam do contorno
G.escamas(dentro_, 7.4, 3.9, lambda p: 1 if p[1] > 66 else 0, .7, .75, INK, -26)
G.pelo(dentro_, 330, DIR, (3, 6), lambda p: 1 - sh(p), .5, .75, VERDE_L); G.pelo(dentro_, 300, DIR, (3, 6), lambda p: .2 + sh(p), .5, .65, VERDE_D)
G.hachura(corpo, 62, 2.1, sh, .62, op=.45); G.pontilhado(corpo, 190, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.6)
coxas = [forma([(138, 138), (152, 134), (162, 142), (160, 153), (153, 158.5), (144, 158), (137, 150)], 7), forma([(168, 140), (182, 137), (191, 144), (189, 154), (182, 159), (173, 158.5), (166, 151)], 7)]
for c in coxas: G.fill(c, VERDE); G.escamas(c, 6, 3.2, None, .6, .7, INK, -20); G.hachura(c, 62, 2, luz(c), .55, op=.5); G.contorno(c, 1)

# ---------- cabeça: amarelo em volta do olho e na garganta, turquesa na testa ----------
ama = forma([(106, 32), (115, 24), (128, 21), (139, 26), (144, 37), (142, 50), (135, 62), (129, 75), (119, 83), (111, 78), (108, 69), (103, 61), (100, 47)], 9); G.fill(ama, AMAR)
sa = luz(ama, (-.6, -.6)); G.pelo(ama, 190, lambda p: 20 + (p[1] - 25) * 1.1, (3, 5.5), lambda p: .25 + sa(p), .55, .85, AMAR_D); G.hachura(ama, 62, 2.1, sa, .66, op=.4)
tur = forma([(102, 36), (103, 27), (112, 18.6), (124, 13), (135, 13.6), (131, 21), (121, 25), (112, 31), (106, 38)], 8); G.fill(tur, AZUL)
G.pelo(tur, 110, lambda p: -28, (3, 5.5), None, .55, .9, AZUL_L); G.pelo(tur, 60, lambda p: -28, (3, 5), None, .5, .7, INK)
for i in range(26):     # as penas entram umas nas outras na divisa
    t = i / 25; x = 143 - 24 * t ** 1.7; y = 30 + 54 * t; G.traco([(x - 3, y - 2), (x + 4, y + 2.6 + random.random() * 2)], 1.2, VERDE if i % 3 else VERDE_D)
G.traco(corpo[:72], 1.6)

# ---------- bico: a parte de cima curva e comprida, a de baixo curta, com a pele da base ----------
inf = forma([(107, 62), (98, 62), (91.5, 64.5), (88.5, 69.5), (91.5, 74), (98, 77.5), (106, 77), (111, 69)], 8); sup = forma([(107, 31), (96, 32.5), (85, 40), (78, 52), (77.5, 65), (82, 76), (86.5, 70), (90, 63.5), (98, 62), (107, 62.5), (110, 48)], 9)
for q in (inf, sup): G.contorno(q, 3.2, PAPER, .8)
for q, a in ((inf, 20), (sup, 52)): G.fill(q, BICO); G.hachura(q, a, 1.6, luz(q, (-.8, -.5)), .5, op=.85, w=.6); G.pontilhado(q, 40, luz(q)); G.contorno(q, 1.3)
G.curva([(99, 36), (89, 42), (83, 52), (82, 62)], 1.7, BICO_L); G.curva([(102, 39), (93, 45), (87.5, 54)], .7, BICO_L, .8); G.curva([(107, 62.5), (98, 62), (90, 63.5), (86.5, 70)], 1.3)
cera = forma([(107, 29.5), (100.5, 31), (98, 36), (101, 41.5), (108, 42)], 7); G.fill(cera, PE); G.pontilhado(cera, 24, lambda p: .8, r=(.3, .6)); G.contorno(cera, .9); G.fill(oval((102.6, 35.6), 1.6, 1.3, n=18), INK)
G.curva([(109, 41), (111.5, 52), (109.5, 63)], 1)
for i in range(9): y = 43 + i * 2.6; G.traco([(114 + (i % 2), y), (108.6, y + .6)], 1, AMAR if i % 3 else AMAR_D)

# ---------- olho ----------
ox, oy = 123, 41
G.fill(oval((ox, oy), 8.6, 7.8), PAPER); G.pontilhado(oval((ox, oy), 8.4, 7.6), 40, lambda p: .8, r=(.3, .55)); G.contorno(oval((ox, oy), 8.6, 7.8), .7)
G.fill(oval((ox, oy), 6, 6), IRIS); G.contorno(oval((ox, oy), 6, 6), 1.1)
for k in range(18): a = k * math.pi / 9; G.traco([(ox + 3.6 * math.cos(a), oy + 3.6 * math.sin(a)), (ox + 5.4 * math.cos(a), oy + 5.4 * math.sin(a))], .5, VERM_D)
G.fill(oval((ox, oy), 3.3, 3.3), INK); G.fill(oval((ox - 1.6, oy - 1.9), 1.4, 1.3, n=14), PAPER); G.curva([(114, 35.6), (122, 32), (131.5, 35.6)], 1.1)

# ---------- asa dobrada ----------
for k in range(6):      # primárias: azul-marinho na ponta, cruzam sobre a base da cauda
    pena((170 - k * 1.5, 112 + k * 3), (194 - k * 3, 134 + k * 3), (222 - k * 6.4, 169 - k * 1.3), 4.6, MARINHO if k % 2 else "#2c6a9c", AZUL_L)
for k in range(6):      # secundárias; as de fora trazem o espelho vermelho
    a, b, c = (158 - k * 1.5, 86 + k * 6), (179 - k * 2.4, 108 + k * 5.4), (204 - k * 5.2, 138 + k * 2.8); pol = pena(a, b, c, 5.4, VERDE, VERDE_L)
    if 1 < k < 6:
        t = tubo([(a[0] * .35 + b[0] * .65, a[1] * .35 + b[1] * .65), ((b[0] * .7 + c[0] * .3), b[1] * .7 + c[1] * .3), (b[0] * .42 + c[0] * .58, b[1] * .42 + c[1] * .58)], [3.6, 4.6, 2.6], 8)[0]; G.fill(t, VERM); G.hachura(t, 62, 1.5, lambda p: 1, .5, op=.5); G.traco([a, b, c], .5, PAPER, .6); G.contorno(pol, .9)
for f in range(4):      # coberteiras em quatro fileiras
    for k in range(7 - (f == 3)):
        x, y = 143 + f * 8.6 - k * 1.1 + k * k * .12, 78 + f * 6.6 + k * 7.4; r = 5.6
        p = forma([(x - r, y - 4.4), (x + r * .5, y - 5), (x + r * 1.45, y + 2), (x + r * .9, y + 6), (x - r * .5, y + 4.6)], 6)
        if y > 133: continue
        G.fill(p, VERDE if (f + k) % 3 else "#3da257"); G.hachura(p, 45, 1.4, lambda q: 1, .5, op=.65, cor=VERDE_L); G.hachura(p, 45, 2, luz(p), .55, op=.6); G.contorno(p, .95)
enc = forma([(138, 77), (145, 70), (157, 71), (163, 79), (157, 84), (147, 90), (140, 96), (135, 88)], 8); G.fill(enc, VERM); G.escamas(enc, 5.6, 2.9, None, .7, .8, INK, -30); G.hachura(enc, 62, 1.8, luz(enc), .52, op=.5)
bor = forma([(135, 88), (140, 95), (147, 89), (158, 84.5), (160, 87), (150, 94), (142, 100), (136, 99), (132, 93)], 7); G.fill(bor, AMAR); G.pelo(bor, 24, lambda p: 60, (2, 4), None, .5, .8, AMAR_D); G.contorno(bor, .9); G.contorno(enc, 1.2)
G.add('</g>')
G.salvar(OUT)
