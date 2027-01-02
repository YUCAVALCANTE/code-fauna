#!/usr/bin/env python3
"""Gera img/jogos/arte/lyrebird-nlp-gravura.svg: um macho de ave-lira (Menura novaehollandiae) de perfil, cantando, no estilo das
gravuras de história natural do século XIX: contorno a traço, hachura no lado da sombra, penas em escama e pontilhado. As marcas
da espécie: as duas penas externas em S, largas, com janelas cor de ferrugem e a ponta escura enrolada, que juntas desenham a lira;
entre elas, as penas filamentosas, prateadas e abertas como renda; corpo pardo, garganta ruiva, bico forte e pernas compridas de
quem cisca o chão da mata. Ao lado, o assunto do jogo: três tipos de madeira com as letras N, L e P, espelhadas, como na forma.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_lyrebird.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/lyrebird-nlp-gravura.svg"
INK, PAPER = "#1a0e07", "#f5ecd9"
PARDO, PARDO_L, PARDO_D, RUIVO, FERRUGEM, PRATA, PRATA_D, PERNA, BICO = "#8a6a4c", "#c3a27c", "#5b412b", "#b5652f", "#c9793a", "#efe6d2", "#a8987c", "#9a8a78", "#7d7064"
MAD, MAD_L, MAD_D = "#c98f4e", "#e8bb7c", "#8f5f2c"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5201)
BX, BY = 205, 152      # de onde a cauda sai


def normais(c):
    out = []
    for i in range(len(c)):
        a, b = c[max(0, i - 1)], c[min(len(c) - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        out.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
    return out


# ---------- penas filamentosas: haste fina e barbas soltas, como renda ----------
def renda(pts, larg):
    c = catmull(pts, 16); n = normais(c); N = len(c)
    for i in range(int(N * .16), N):
        s = i / N; w = larg * math.sin(math.pi * min(1, .18 + s * .8)) * random.uniform(.8, 1.1)
        for l in (-1, 1):
            x, y = c[i]; q = (x + n[i][0] * l * w, y + n[i][1] * l * w); k = min(N - 1, i + 3)
            q = (q[0] + (c[k][0] - x) * 1.3, q[1] + (c[k][1] - y) * 1.3)
            G.traco([c[i], ((x + q[0]) / 2 + random.uniform(-.5, .5), (y + q[1]) / 2), q], .6, PRATA if (i + l) % 4 else PRATA_D, .92)
    G.traco(c, 1.5, INK); G.traco(c, .85, PRATA)

for k in range(13):
    u = k / 12; a = math.radians(118 - 76 * u); L = 108 + 20 * math.sin(math.pi * u)
    m = (BX + math.cos(a) * L * .55, BY - math.sin(a) * L * .55); p = (BX + math.cos(a) * L, BY - math.sin(a) * L)
    queda = (u - .5) * 26
    renda([(BX, BY), m, p, (p[0] + queda, p[1] - 3 + abs(queda) * .55)], 7.2)

# ---------- as duas penas da lira: lâmina larga em S, janelas ferrugem e ponta enrolada ----------
def lira(pts, lado):
    c = catmull(pts, 22); N = len(c); larg = [2.2 + 6.4 * min(1, i / N * 1.7) + (3.4 if i / N > .86 else 0) * math.sin(math.pi * (i / N - .86) / .14) for i in range(N)]
    larg = [w * min(1, math.sqrt(max(0, 1 - ((i / (N - 1) - .93) / .07) ** 2))) if i / (N - 1) > .93 else w for i, w in enumerate(larg)]      # a ponta fecha em curva
    n = normais(c); e = [(x + a * w, y + b * w) for (x, y), (a, b), w in zip(c, n, larg)]; d = [(x - a * w, y - b * w) for (x, y), (a, b), w in zip(c, n, larg)]
    lam = e + d[::-1]; G.fill(lam, PARDO_L)
    fora = e if lado < 0 else d; sinal = 1 if lado < 0 else -1
    for i in range(int(N * .2), int(N * .84), 9):      # as janelas: entalhes em meia-lua na banda de fora
        def P(j, f): x, y = c[j]; return (x + n[j][0] * sinal * larg[j] * f, y + n[j][1] * sinal * larg[j] * f)
        j = [P(i, .98), P(i + 2, .2), P(i + 5, .2), P(i + 6, .98)]
        G.fill(j, FERRUGEM); G.contorno(j, .7)
    for i in range(int(N * .08), N, 2):
        for l, t in ((1, .5), (-1, .5)):
            x, y = c[i]; w = larg[i] * (.95 if l != sinal else .2); q = (x + n[i][0] * l * w, y + n[i][1] * l * w)
            k = min(N - 1, i + 3); G.traco([c[i], (q[0] + (c[k][0] - x) * .7, q[1] + (c[k][1] - y) * .7)], t, PARDO_D, .7)
    ini = int(N * .87); pt = e[ini:] + d[ini:][::-1]; G.contorno(pt, 3.2, PARDO_L); G.fill(pt, INK); G.hachura(pt, 20, 2, lambda p: 1, .5, op=.5, cor=PARDO_L)
    G.traco(c, 1.5, INK); G.traco(c[:ini], .7, PAPER, .9); G.contorno(lam, 1.3)
lira([(BX - 1, BY), (188, 118), (168, 86), (160, 54), (143, 29), (124, 26), (116, 39), (124, 50)], -1)
lira([(BX + 2, BY), (232, 128), (262, 103), (279, 74), (300, 54), (320, 60), (322, 76), (311, 82)], 1)

# ---------- três tipos de madeira no chão, com as letras espelhadas ----------
def tipo(x, y, w, h, traços, giro=0):
    p = 7; r = math.radians(giro); R = lambda a, b: (x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r))
    face = [R(0, 0), R(w, 0), R(w, -h), R(0, -h)]; topo = [R(0, -h), R(w, -h), R(w + p, -h - p * .7), R(p, -h - p * .7)]; lat = [R(w, 0), R(w + p, -p * .7), R(w + p, -h - p * .7), R(w, -h)]
    for f, c in ((topo, MAD_L), (lat, MAD_D), (face, MAD)): G.fill(f, c)
    G.hachura(lat, 80, 1.7, lambda q: 1, .5, op=.6)
    for k in range(5): a = 3 + k * (h - 6) / 4; G.curva([R(1, -a), R(w * .4, -a - random.uniform(-1, 1.4)), R(w - 1, -a + random.uniform(-1, 1))], .45, MAD_D, .8, 4)
    for t in traços: G.traco([R(w * a, -h * b) for a, b in t], 5.6, INK); 
    for t in traços: G.traco([R(w * a - .6, -h * b - .7) for a, b in t], 1, MAD_L, .55)
    for f in (topo, lat, face): G.contorno(f, 1.1)
N_ = [[(.24, .2), (.24, .8), ], [(.24, .2), (.76, .8)], [(.76, .8), (.76, .2)]]
L_ = [[(.72, .8), (.72, .2), (.26, .2)]]
P_ = [[(.74, .2), (.74, .8), (.36, .8), (.25, .7), (.25, .57), (.36, .47), (.74, .47)]]
tipo(14, 216, 30, 34, L_); tipo(51, 217, 30, 34, N_); tipo(30, 181, 30, 34, P_, -3)

# ---------- pernas: coxa emplumada, calcanhar para trás, canela grossa e unhas compridas de quem cisca ----------
G.chao(8, 232, 226, 34, cor=PAPER)      # o chão da mata, atrás dos pés
def perna(coxa, calc, pe):
    (hx, hy), (x1, y1) = calc, pe
    for dx, dy, k in ((9.5, 3, .95), (3, 7, 1), (-7.5, 7.5, 1.05), (-13.5, 3, 1.05)):      # um dedo para trás, três para a frente
        u = [(x1, y1 - 2), (x1 + dx * .5, y1 + dy * .35 - 2.6), (x1 + dx, y1 + dy)]
        for w, c in ((5, INK), (3.2, PERNA)): G.curva(u, w, c)
        un = [(x1 + dx, y1 + dy - .6), (x1 + dx * 1.3 * k, y1 + dy - .4), (x1 + dx * 1.5 * k, y1 + dy + 3)]
        for w, c in ((2.6, INK), (1.3, PARDO_L)): G.curva(un, w, c)
    can = tubo([(hx, hy), ((hx * .55 + x1 * .45) + .6, (hy + y1) / 2), (x1, y1)], [3.9, 2.9, 3.5])[0]; G.fill(can, PERNA)
    G.hachura(can, 75, 1.6, lambda p: 1 if p[0] > (hx + (x1 - hx) * (p[1] - hy) / (y1 - hy)) + .6 else 0, .5, op=.7, w=.5)
    for k in range(1, 7):      # as placas da canela
        t = k / 7.5; X, Y = hx + (x1 - hx) * t, hy + (y1 - hy) * t; G.traco([(X - 3, Y - .6), (X + 1.4, Y + .5)], .6, INK, .75)
    G.contorno(can, 1.1); tz = oval((x1, y1 - .6), 4.2, 3.4); G.fill(tz, PERNA); G.contorno(tz, 1); G.traco([(x1 - 2.9, y1 - 3.2), (x1 + 2.9, y1 - 3)], 1.6, PERNA); G.fill(oval((hx + .4, hy), 4.5, 4.1), PERNA); G.contorno(oval((hx + .4, hy), 4.5, 4.1), 1)
    G.fill(coxa, PARDO); sc = luz(coxa); G.pelo(coxa, 110, lambda p: 62, (3.5, 6.5), w=.6, op=.8, cor=PARDO_D); G.hachura(coxa, -35, 2, sc, .55, op=.5)
    G.contorno(coxa, 1.2)
perna(forma([(170, 176), (198, 166), (205, 180), (205, 193), (201, 201), (194, 198), (181, 189)], 8), (200, 199), (197, 223))
perna(forma([(136, 178), (162, 180), (168, 190), (165, 200), (160, 205), (153, 201), (143, 192)], 8), (158, 203), (146, 225))

# ---------- corpo e cabeça numa forma só ----------
corpo = forma([(100, 93), (106, 88), (114, 84.5), (123, 85), (130, 91), (134, 101), (138, 114), (146, 124), (162, 130), (186, 135), (208, 146), (206, 160), (194, 178), (172, 190), (148, 190), (126, 178), (113, 158), (106, 138), (105, 121), (106, 110), (103, 103), (99, 98.5)], 10)
G.fill(corpo, PARDO); sh = luz(corpo, (-.5, -.8))
ventre = forma([(108, 136), (122, 146), (140, 166), (168, 176), (190, 174), (172, 190), (148, 190), (126, 178), (113, 158)], 8); G.fill(ventre, PARDO_L, .55)
for k in range(30):      # penas em escama: miúdas na cabeça, maiores para trás
    for j in range(38):
        x = 100 + j * 3.1 + (k % 2) * 1.5; y = 86 + k * 3.55; r = 1.15 + (x - 100) * .012 + max(0, y - 110) * .006
        if math.hypot(x - 112, y - 94) > 8.5 and dentro((x - r, y), corpo) and dentro((x + r, y + 2), corpo): G.curva([(x - r, y - .4), (x - r * .1, y + r * 1.1), (x + r * 1.1, y + .5)], .55, PARDO_D if sh((x, y)) < .55 else INK, .8, 3)
G.hachura(corpo, -35, 2.2, sh, .6, op=.5); G.hachura(corpo, 28, 2.8, sh, .76, op=.4)
garg = forma([(104, 103.5), (111, 104), (118, 112), (120, 126), (114, 140), (108, 136), (106, 122), (107, 110)], 8); G.fill(garg, RUIVO, .9); G.pelo(garg, 100, lambda p: 80, (3, 6), w=.55, op=.8)
G.contorno(corpo, 1.5)

# ---------- asa dobrada: as coberteiras do ombro se misturam ao peito, sem linha fechada ----------
G.fill(forma([(150, 142), (172, 140), (192, 149), (210, 163), (196, 168), (174, 171), (154, 166), (146, 154)], 9), PARDO_D)
for k in range(7):
    y0 = 142 + k * 3.6; G.curva([(150 + k * 1.2, y0 + 2), (176, y0 + 4 + k * .2), (206 - k * 3.4, 162 + k * 1.1)], 2.7, RUIVO, .95); G.curva([(150 + k * 1.2, y0 + 3.8), (176, y0 + 5.8 + k * .2), (206 - k * 3.4, 163.6 + k * 1.1)], .7)
for k in range(7):      # coberteiras: do tamanho das escamas do peito, no ombro, até as grandes, sobre as rêmiges
    for j in range(7 - abs(k - 3) // 2):
        x, y = 138 + j * 4.6 + (k % 2) * 2.2, 135 + k * 4.5 + j * .9; r = 1.8 + j * .33
        pena = forma([(x - r, y - 1.5), (x + r, y - 1.5), (x + r * 1.1, y + 1), (x, y + r * 1.25), (x - r * 1.1, y + 1)], 5); G.fill(pena, PARDO if (j + k) % 3 else "#9a7856"); G.curva([(x - r * 1.1, y + .4), (x, y + r * 1.25), (x + r * 1.1, y + .4)], .5 + j * .05, INK, .85, 4)
G.curva([(160, 133.5), (174, 139.5), (192, 148.5), (210, 163), (196, 168), (174, 171), (158, 168)], 1.2)

# ---------- crista: penas curtas que nascem no alto da cabeça e deitam para trás ----------
for k in range(7):
    x, y = 112 + k * 2.6, 85.4 + k * k * .11; L = 11 + k * .7; a = math.radians(-12 + k * 8)
    q = (x + math.cos(a) * L * .55, y + math.sin(a) * L * .55 - 1.6); r = (x + math.cos(a) * L, y + math.sin(a) * L)
    pena = forma([(x - 1, y + 1.3), (q[0], q[1] - .8), r, (q[0], q[1] + 2.2)], 6); G.fill(pena, PARDO_D); G.contorno(pena, .6); G.curva([(x, y + .6), (q[0], q[1] + .7), r], .45, PARDO_L, .8, 4)

# ---------- bico e olho: as duas metades se encontram no canto da boca, à frente do olho ----------
CANTO = (105.5, 98.6)
sup = forma([(103.5, 90.5), (95, 89.3), (84, 89.6), (74, 92.6), (71.5, 95), (80, 94.6), (92, 96), CANTO, (106, 94)], 7); inf = forma([CANTO, (93, 98.2), (82, 98.6), (76.5, 100.2), (85, 102), (96, 102.6), (104, 102)], 7)
G.fill([CANTO, (93, 96.2), (84, 95.2), (82, 98.6), (93, 98.3)], "#a5452f")
for q in (sup, inf): G.fill(q, BICO); G.hachura(q, 4, 1.5, luz(q), .55, op=.7, w=.5); G.contorno(q, 1)
G.curva([(98, 91), (88, 90.9), (79, 92.3)], .8, PAPER, .6); G.fill(oval((91, 92.3), 1.7, .7, 4), INK)
for k in range(15):      # penas miúdas sobre a base do bico
    y = 89.5 + k * .95; x = 105.5 + math.sin(k / 14 * math.pi) * -1.2; c = 1.2 + 3.4 * math.sin(k / 14 * math.pi) * random.uniform(.55, 1); G.traco([(x + 2.6, y + .2), (x - c, y - .3 + random.random() * .8)], 1.2, PARDO if k % 3 else PARDO_D)
G.curva([CANTO, (108.5, 99.2), (110.5, 100.4)], 1)
G.fill(oval((114, 93.4), 5.9, 4.7, 8), "#4c5a66"); G.fill(oval((114, 93.4), 4, 3.9), "#2a160a"); G.contorno(oval((114, 93.4), 4, 3.9), 1); G.add(f'<circle cx="112.6" cy="92" r="1.2" fill="{PAPER}"/>')
G.curva([(108.6, 90.4), (113.5, 88.2), (119.5, 90.6)], .9)

G.salvar(OUT)
