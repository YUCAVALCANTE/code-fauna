#!/usr/bin/env python3
"""Gera img/jogos/arte/platypus-bio-gravura.svg: um ornitorrinco (Ornithorhynchus anatinus), o Platypus do jogo, de perfil na
beira do rio, no estilo das gravuras de história natural do século XIX: contorno a traço, pelo curto e denso, hachura no lado da
sombra e pontilhado. As marcas da espécie: bico largo e mole, azul-acinzentado, com as narinas perto da ponta e o escudo de pele na
base; olho pequeno com a mancha clara; corpo baixo e roliço; cauda chata e larga, de pelo grosso; mão com a membrana que passa das
unhas; pé virado para trás, com o esporão do macho. Atrás, discreto, o assunto do jogo: a dupla hélice, com os pares de letras.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_platypus.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, mascara, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/platypus-bio-gravura.svg"
INK, PAPER, ROSA = "#150b24", "#faf5fb", "#f2a7c8"
PELO, PELO_L, PELO_D, VENTRE = "#80563b", "#c99c70", "#3a2418", "#d9bd93"
BICO, BICO_L, BICO_D, UNHA = "#5f7f9c", "#a9c3d6", "#2c4258", "#e9dcc4"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4711)
M = mascara(G, "pt", 170, 52, 185, .5)

# ---------- fundo: a dupla hélice, com um par de letras a cada degrau ----------
def fita(x, s): return 48 + s * 26 * math.sin((x - 20) / 27)
G.add(f'<g {M}>')
PAR = (("A", "T", "#f2a7c8", "#f0cf7a"), ("C", "G", "#9cc4ee", "#8fd0b0"), ("T", "A", "#f0cf7a", "#f2a7c8"), ("G", "C", "#8fd0b0", "#9cc4ee"))
for i, x in enumerate(range(14, 336, 11)):
    a, b = fita(x, 1), fita(x, -1)
    if abs(a - b) < 12: continue
    p = PAR[(i * 7 + i // 3) % 4]; m = (a + b) / 2
    G.traco([(x, a), (x, m)], 3.1, p[2], .6); G.traco([(x, m), (x, b)], 3.1, p[3], .6)
for s, frente in ((1, 0), (-1, 1)):
    pts = [(x, fita(x, s)) for x in range(4, 338, 2)]
    G.traco(pts, 5.4, INK, .85); G.traco(pts, 3.8, PAPER if frente else "#c9b6e0", .72)
G.add('</g>')

# ---------- margem do rio: barro, água e juncos ----------
G.add('<defs><linearGradient id="pt-h" x1="0" y1="0" x2="340" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#000"/><stop offset=".14" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
      '<mask id="pt-m"><rect width="340" height="240" fill="url(#pt-h)"/></mask></defs><g mask="url(#pt-m)">')
barro = forma([(-10, 200), (40, 193), (100, 191), (170, 194), (240, 192), (300, 196), (350, 204), (350, 216), (290, 219), (210, 216), (120, 221), (40, 217), (-10, 220)], 6)
G.fill(barro, "#6f5138"); G.hachura(barro, 8, 2, lambda p: (p[1] - 192) / 24, .35, op=.6); G.pontilhado(barro, 260, lambda p: .6); G.contorno(barro, .9)
for _ in range(46):
    x = random.uniform(4, 330); y = random.uniform(219, 236); L = random.uniform(12, 44); G.traco([(x + i * 4, y + math.sin(i * .9 + y) * .9) for i in range(int(L / 4) + 2)], .7, "#a9c3e6", .6)
G.add('</g>')
def junco(x, h, dob, espiga=True):
    e = catmull([(x, 200), (x + dob * .3, 200 - h * .5), (x + dob, 200 - h)], 10); G.traco(e, 2.2, INK); G.traco(e, 1.3, "#86a468")
    if espiga:
        c = e[-1]; o = oval((c[0], c[1] - 3), 3.6, 11, dob * .5); G.fill(o, "#7a4a30"); G.hachura(o, 40, 1.5, luz(o), .4, op=.7); G.contorno(o, .8); G.traco([(c[0], c[1] - 14), (c[0] + dob * .04, c[1] - 21)], .9, "#86a468")
def lamina(x, h, dob):
    e = catmull([(x, 201), (x + dob * .35, 200 - h * .6), (x + dob, 200 - h)], 8); n = len(e); l = [(px - 2.4 * (1 - i / n) ** .7, py) for i, (px, py) in enumerate(e)]; r = [(px + 2.4 * (1 - i / n) ** .7, py) for i, (px, py) in enumerate(e)]
    f = l + r[::-1]; G.fill(f, "#7d9f5c"); G.traco(e, .4, INK, .6); G.contorno(f, .7)
junco(22, 104, 6); junco(36, 78, 9); lamina(15, 74, -9); lamina(30, 62, 16); lamina(44, 44, 15)

def pelagem(pol, n, d, cor=PELO, comp=(4, 8), w=1.2, fonte=(-.25, -1), cl=PELO_L, es=PELO_D):
    sh = luz(pol, fonte); G.fill(pol, cor)
    G.pelo(pol, int(n * .8), d, comp, lambda p: (1.05 - sh(p)) ** 1.2, op=.75, w=.6, cor=cl); G.pelo(pol, int(n * .85), d, comp, sh, op=.75, w=.62, cor=es)
    G.hachura(pol, -32, 2.1, sh, .62, op=.45); G.hachura(pol, 30, 2.8, sh, .8, op=.35)
    if w: G.contorno(pol, w)
    return sh
def franja(pol, ini, fim, d, n, comp=(2.5, 5.5)):   # o pelo passa um pouco do contorno
    k = len(pol)
    for _ in range(n):
        x, y = pol[int(random.uniform(ini, fim) * k) % k]; a = math.radians(d((x, y)) + random.uniform(-16, 16)); L = random.uniform(*comp)
        G.traco([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], .6, random.choice((PELO, PELO_L, PELO_D)), .9)

# ---------- pata com membrana: dedos em leque, unhas e a pele entre eles ----------
def pata(cx, cy, r, a0, a1, cor, passa, esc=1, unha=7):
    """passa > 1: a membrana vai além da base das unhas (mão); passa < 1: para no meio dos dedos (pé)."""
    n = 5; ang = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]; comp = [r * k for k in (.84, .97, 1, .95, .8)]
    P = lambda a, l: (cx + math.cos(a) * l, cy + math.sin(a) * l * esc)
    borda = []
    for i in range(n):
        borda.append(P(ang[i], comp[i] * passa))
        if i < n - 1: borda.append(P((ang[i] + ang[i + 1]) / 2, (comp[i] + comp[i + 1]) / 2 * passa * .9))
    m = catmull([P(ang[0] - .3, r * .28)] + borda + [P(ang[-1] + .3, r * .28)], 6); m = [(cx, cy)] + m
    G.fill(m, cor); G.hachura(m, 70, 1.6, lambda p: .7, .5, op=.4); G.contorno(m, .9)
    for i in range(n):
        for t in (-.09, .09): G.traco([P(ang[i] + t, comp[i] * passa * .94), P(ang[i] + t * .4, r * .3)], .4, PAPER, .5)
        b = P(ang[i], comp[i] * .93); f = P(ang[i], comp[i] + unha); d = (f[0] - b[0], f[1] - b[1]); L = math.hypot(*d) or 1; q = (-d[1] / L, d[0] / L)
        G.traco([P(ang[i], r * .3), b], 2.6, INK, .55); G.traco([P(ang[i], r * .3), b], 1.7, cor)
        u = [(b[0] + q[0] * 1.5, b[1] + q[1] * 1.5), ((b[0] + f[0]) / 2 + q[0] * 1.2, (b[1] + f[1]) / 2 + q[1] * 1.2 - .5), f, ((b[0] + f[0]) / 2 - q[0] * 1.2, (b[1] + f[1]) / 2 - q[1] * 1.2 - .5), (b[0] - q[0] * 1.5, b[1] - q[1] * 1.5)]
        G.fill(u, UNHA); G.contorno(u, .6)

# ---------- patas do outro lado ----------
pata(256, 190, 17, -6, 92, "#4a5f74", 1.12, .5, 4)
pelagem(forma([(222, 156), (240, 158), (254, 172), (262, 188), (250, 193), (236, 184), (222, 172)], 7), 90, lambda p: 65, cor=PELO_D, cl=PELO)

# ---------- cauda: chata e larga, de pelo grosso ----------
cauda = forma([(112, 128), (92, 122), (66, 124), (42, 134), (26, 150), (20, 166), (28, 179), (48, 184), (74, 180), (98, 172), (116, 164)], 9)
dc = lambda p: 172 + (p[1] - 152) * -.55
pelagem(cauda, 420, dc, cor="#6d4830", comp=(8, 16)); franja(cauda, .22, .78, dc, 80, (4, 9))
for t in (.25, .5, .75): G.curva([(108, 132 + 30 * t), (70, 128 + 48 * t), (32, 146 + 28 * t)], .6, PELO_D, .5)

# ---------- corpo e cabeça: uma forma só, baixa e roliça ----------
corpo = forma([(96, 134), (112, 114), (138, 97), (168, 88), (200, 88), (226, 95), (246, 105), (262, 116), (271, 127), (272, 140), (262, 151), (244, 160), (224, 174), (196, 187), (160, 192), (126, 188), (104, 176), (92, 156)], 10)
def dp(p): return 180 + (p[0] - 170) * .16 - max(0, p[1] - 120) * .55 * (1 if p[0] < 190 else .6)
pelagem(corpo, 1700, dp, comp=(4, 8.5))
ventre = forma([(262, 146), (246, 155), (224, 168), (196, 180), (160, 186), (128, 183), (118, 178), (150, 176), (190, 168), (222, 154), (246, 146)], 8)
G.pelo(ventre, 520, dp, (4, 8), op=.85, w=.7, cor=VENTRE); G.pelo(ventre, 120, dp, (3, 6), op=.6, w=.5, cor=PELO_D)
franja(corpo, 0, .42, dp, 150); franja(corpo, .62, .9, lambda p: 150, 70)
for a in ([(204, 104), (212, 122), (212, 142), (204, 158)], [(142, 122), (128, 136), (122, 156)]): G.curva(a, .8, PELO_D, .55)   # ombro e coxa

# ---------- perna de trás: coxa grossa, pé virado para trás e o esporão ----------
pata(112, 196, 25, 166, 218, BICO, .74, .62, 9)
coxa = forma([(118, 146), (140, 140), (160, 150), (164, 170), (152, 188), (132, 198), (112, 201), (104, 194), (112, 182), (112, 164)], 8)
pelagem(coxa, 330, lambda p: 118 + (p[1] - 146) * .8, comp=(4, 8), w=0); G.traco(coxa[int(len(coxa) * .28):int(len(coxa) * .8)], 1.1); franja(coxa, 0, 1, lambda p: 130, 90)
e = catmull([(114, 184), (107, 182), (101.500, 177.500)], 5) + catmull([(101.500, 177.500), (105, 185), (113, 189.500)], 5); G.fill(e, UNHA); G.contorno(e, .7); franja(coxa, .5, .8, lambda p: 150, 30, (3, 6))

# ---------- braço e mão: a membrana passa das unhas ----------
pata(228, 197, 27, -14, 106, BICO, 1.16, .42, 2)
braco = forma([(196, 142), (214, 138), (230, 148), (236, 166), (238, 184), (236, 199), (222, 202), (212, 194), (202, 178), (192, 160)], 8)
pelagem(braco, 300, lambda p: 96 + (p[1] - 140) * -.3, comp=(4, 8), w=0); G.traco(braco[int(len(braco) * .22):int(len(braco) * .8)], 1.1); franja(braco, 0, 1, lambda p: 105, 90)

# ---------- bico: largo e mole como couro, com poros, narinas perto da ponta e o escudo na base ----------
baixo = forma([(258, 144), (276, 149), (296, 153), (318, 154), (320, 159), (306, 163), (288, 162), (270, 158), (256, 152)], 7)
G.fill(baixo, "#8d7f93"); G.hachura(baixo, 10, 1.6, luz(baixo, (0, -1)), .4, op=.6); G.contorno(baixo, 1.1)
cima = forma([(260, 114), (270, 114), (280, 122), (292, 129), (306, 131.5), (319, 132.5), (330, 138), (333, 146), (328, 153), (314, 156), (298, 154), (282, 151), (268, 148), (259, 143), (262, 130)], 9)
G.fill(cima, BICO); br = forma([(273, 119), (284, 127), (300, 133), (318, 135), (326, 140), (308, 140), (288, 136), (275, 128)], 7); G.fill(br, BICO_L, .5)
sh = luz(cima, (-.1, -1)); G.hachura(cima, 24, 1.9, sh, .5, op=.5); G.hachura(cima, -40, 2.4, sh, .7, op=.4); G.pontilhado(cima, 420, lambda p: .35 + .6 * sh(p), (.3, .7), .75, BICO_D); G.pontilhado(cima, 90, lambda p: 1 - sh(p), (.3, .6), .8, PAPER)
G.contorno(cima, 1.3); G.curva([(262, 145), (282, 151.5), (302, 155), (318, 155.5), (329, 151)], 1.3, INK)
esc = forma([(258, 112), (268, 110), (274, 117), (270, 126), (271, 138), (264, 148), (257, 144), (261, 130)], 8)
G.fill(esc, "#7896b0"); G.hachura(esc, 80, 1.6, luz(esc), .5, op=.55); G.pontilhado(esc, 50, lambda p: .6, cor=BICO_D); G.contorno(esc, 1)
for x, y in ((314, 136), (321, 138.500)): G.fill(oval((x, y), 1.9, 1.1, 24), "#0d0a14"); G.curva([(x - 2.2, y - 1.3), (x, y - 1.9), (x + 2.3, y - .2)], .5, PAPER, .6)
# ---------- olho pequeno, com a mancha clara, e a dobra do ouvido atrás ----------
mc = oval((249, 119), 6.4, 3.8, 32); G.pelo(mc, 70, dp, (2, 4), op=.95, w=.75, cor="#f0dcb6")
o = (245, 116.500); G.fill(oval(o, 3.9, 3.6), "#1a0f0a"); G.fill(oval(o, 2.9, 2.7), "#4a2a18"); G.fill(oval(o, 1.9, 1.9), "#070304"); G.add(f'<circle cx="{o[0] - .9}" cy="{o[1] - 1.1}" r=".95" fill="#fff"/>')
G.curva([(239.500, 116), (243.500, 111.800), (249, 113.500)], .9, INK); G.curva([(236, 121), (231, 125), (229, 131)], 1, INK, .8); G.curva([(238, 122), (233.500, 126), (231.500, 131)], .5, PELO_L, .8)
for x, y, d in ((52, 199, -20), (300, 199, 10), (316, 201, 14)): lamina(x, 16, d * .6)
G.salvar(OUT)
