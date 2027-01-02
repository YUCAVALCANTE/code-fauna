#!/usr/bin/env python3
"""Gera img/jogos/arte/rat-rl-gravura.svg: uma ratazana parda (Rattus norvegicus) de perfil, no estilo das gravuras de história
natural do século XIX: contorno a traço, hachura no lado da sombra e pelo em traços curtos. As marcas da espécie: focinho rombudo,
orelha curta, dorso pardo mais escuro que o ventre cinza, pés rosados e a cauda grossa, anelada, mais curta que o corpo. A pata da
frente segura uma bola de aço de fliperama, e atrás dela ficam as tentativas: três caminhos pontilhados, e só o último acerta o bumper.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_rat.py [saida.svg]"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/rat-rl-gravura.svg"
INK, PAPER = "#1a0d0c", "#fbeed0"
PARDO, PARDO_D, PARDO_L, VENTRE, ROSA, ROSA_D = "#8f6a48", "#4f3623", "#c39a6e", "#c9b9a2", "#dba28f", "#9a5f52"
ACO, ACO_L, ACO_D, AMBAR, VERM = "#aeb8be", "#f2f6f7", "#5e6a72", "#f7c43a", "#c2452f"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5501)
BOLA = (54, 191, 23)

# ---------- as tentativas: duas passam longe, a terceira chega ao bumper ----------
def caminho(pts, cor, op, w):
    c = catmull(pts, 14)
    for i in range(0, len(c) - 3, 6): G.traco(c[i:i + 4], w, cor, op)
caminho([(46, 166), (30, 138), (12, 118), (8, 92)], PAPER, .5, 1.5)
caminho([(54, 165), (56, 130), (74, 100), (104, 76), (118, 66)], PAPER, .6, 1.5)
caminho([(50, 165), (44, 128), (46, 96), (52, 72)], AMBAR, .95, 2.2)
for r, c in ((25, ACO_D), (22, ACO), (19, VERM), (12.5, PAPER)): o = oval((54, 42), r, r * .93); G.fill(o, c); G.contorno(o, 1)
an = [oval((54, 42), 22, 20.4), ]; G.hachura(an[0], 55, 2.2, lambda p: 1 if math.hypot(p[0] - 54, (p[1] - 42) / .93) > 19.4 and p[0] + p[1] > 98 else 0, .5, op=.7)
G.hachura(oval((54, 42), 19, 17.6), -35, 2, lambda p: 1 if math.hypot(p[0] - 54, (p[1] - 42) / .93) > 12.8 and p[0] + p[1] > 100 else 0, .5, op=.55)
est = [(54 + math.sin(k * math.pi / 5) * (10 if k % 2 == 0 else 4.3), 42 - math.cos(k * math.pi / 5) * (9.4 if k % 2 == 0 else 4)) for k in range(10)]; G.fill(est, AMBAR); G.contorno(est, .9)
for a in (-62, -30, 200, 232): x, y = math.cos(math.radians(a)), math.sin(math.radians(a)); G.traco([(54 + x * 30, 42 + y * 28), (54 + x * 37, 42 + y * 34.5)], 1.6, AMBAR)

G.chao(20, 330, 217, 46, cor=PAPER, op=.5)

# ---------- cauda: grossa, anelada, arrastando no chão e subindo na ponta ----------
pol, esp, e, d = tubo([(262, 186), (284, 203), (308, 207), (325, 192), (322, 168), (306, 152), (300, 136), (310, 124)], [7.6, 6.4, 5.3, 4.4, 3.5, 2.7, 1.9, .7], 14)
G.fill(pol, ROSA); G.hachura(pol, 30, 1.7, luz(pol, (-.3, -.9)), .55, op=.5)
for a, b in list(zip(e, d))[3::2]: G.traco([a, ((a[0] + b[0]) / 2 + .7, (a[1] + b[1]) / 2 + .7), b], .45, ROSA_D, .9)
G.contorno(pol, 1.2)

# ---------- patas ----------
def pe(pts, dedos, cor=ROSA):      # a sola e os dedos, com unha
    for q in dedos:
        for w, c in ((5.2, INK), (3.5, cor)): G.curva(q, w, c)
        (x0, y0), (x1, y1) = q[-2], q[-1]; L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        for w, c in ((2, INK), (1, PAPER)): G.traco([(x1 + ux, y1 + uy), (x1 + ux * 4, y1 + uy * 4 + 1.2)], w, c)
    p = forma(pts, 8); G.fill(p, cor); G.hachura(p, 20, 1.6, luz(p, (-.2, -1)), .55, op=.5); G.contorno(p, 1)
def perna(pts, cor, larg, n=90, ang=75):
    p = tubo(pts, larg, 10)[0]; G.fill(p, cor); G.pelo(p, n, lambda q: ang, (4, 7), w=.6, op=.75, cor=PARDO_D); G.hachura(p, -35, 2, luz(p), .55, op=.5); G.contorno(p, 1.1)
# as duas do lado de lá, mais escuras
pe([(212, 207), (222, 204), (236, 206), (238, 213), (222, 214), (210, 213)], [[(214, 209), (206, 210), (200, 213)], [(214, 211), (207, 213), (203, 215)]], "#b98272")
perna([(240, 184), (236, 198), (232, 208)], "#6f5138", [13, 7, 5], 50)
pe([(137, 207), (144, 204), (151, 207), (150, 213), (140, 214)], [[(140, 210), (133, 211), (128, 214)], [(142, 212), (136, 214), (132, 216)]], "#b98272")
perna([(152, 172), (150, 192), (146, 207)], "#6f5138", [12, 6.5, 4.2], 50, 95)

# ---------- corpo e cabeça numa forma só: dorso arqueado, nuca baixa, focinho rombudo ----------
corpo = forma([(69, 139), (74, 132.5), (86, 125), (99, 114.5), (112, 108), (128, 106), (145, 106), (166, 94), (194, 83), (222, 84), (248, 99), (266, 124), (274, 154), (271, 180), (258, 196), (230, 201), (196, 200), (166, 194), (142, 182), (124, 169), (106, 163), (90, 158), (77, 153), (70, 147)], 10)
G.fill(corpo, PARDO)
ventre = forma([(78, 152), (100, 158), (126, 163), (150, 174), (184, 185), (224, 188), (246, 196), (228, 201), (196, 200), (166, 194), (142, 182), (124, 169), (106, 163), (90, 158)], 8); G.fill(ventre, VENTRE, .9)
dorso = forma([(112, 108), (128, 106), (145, 106), (166, 94), (194, 83), (222, 84), (248, 99), (266, 124), (270, 146), (250, 124), (222, 108), (192, 106), (160, 116), (134, 120)], 8); G.fill(dorso, PARDO_D, .38)
def rumo(p):      # o pelo deita do focinho para a garupa e cai nos lados
    x, y = p
    if x < 112: return 205 - 180 if y > 132 else -28 + (y - 110) * .9
    return -22 + (x - 112) * .62 + (y - 100) * .28
sh = luz(corpo, (-.25, -1))
G.pelo(corpo, 1250, rumo, (4.5, 8.5), w=.6, op=.72, cor=PARDO_D); G.pelo(corpo, 520, rumo, (4, 8), escuro=lambda p: 1 - sh(p), w=.65, op=.8, cor=PARDO_L); G.pelo(ventre, 170, lambda p: 24, (4, 7), w=.5, op=.7, cor="#8a7a66")
G.hachura(corpo, -35, 2.3, sh, .62, op=.42); G.hachura(corpo, 28, 2.9, sh, .78, op=.35)
G.contorno(corpo, 1.5)

# ---------- coxa e pé de trás: o calcanhar comprido apoiado no chão ----------
pe([(222, 211), (236, 207), (258, 206), (268, 209), (264, 216), (240, 218), (222, 218)], [[(228, 210), (216, 209), (207, 213)], [(226, 213), (213, 213), (204, 217)], [(226, 216), (215, 217), (208, 219.5)]])
coxa = forma([(222, 150), (236, 136), (254, 138), (268, 152), (273, 174), (270, 194), (264, 210), (252, 209), (246, 200), (230, 190), (220, 172)], 9)
G.fill(coxa, PARDO); G.pelo(coxa, 330, lambda p: 62 + (p[0] - 245) * .9, (4.5, 8), w=.6, op=.75, cor=PARDO_D); G.pelo(coxa, 110, lambda p: 62, (4, 7), w=.6, op=.7, cor=PARDO_L); G.hachura(coxa, -35, 2.2, luz(coxa, (-.5, -.7)), .6, op=.45)
G.curva([(264, 210), (252, 209), (246, 200), (230, 190), (220, 172), (222, 150), (236, 136), (248, 136.5)], 1.2)

# ---------- a bola de aço e a pata que a segura ----------
bx, by, br = BOLA; b = oval((bx, by), br, br); G.fill(b, ACO)
G.fill(forma([(bx - 20, by + 4), (bx, by + 9), (bx + 21, by + 3), (bx + 17, by + 15), (bx, by + 22.4), (bx - 17, by + 15)], 8), ACO_D, .85); G.fill(oval((bx - 7, by - 9), 8.5, 5.6, -35), ACO_L); G.fill(oval((bx + 3, by + 17), 9, 2.4), ACO, .7)
G.hachura(b, -35, 1.8, lambda p: max(0, math.hypot(p[0] - bx + 8, p[1] - by + 9) / 31), .72, op=.6); G.hachura(b, 30, 2.4, lambda p: max(0, math.hypot(p[0] - bx + 8, p[1] - by + 9) / 31), .88, op=.5); G.contorno(b, 1.5)
perna([(140, 160), (120, 176), (98, 180), (80, 174)], PARDO, [15, 9, 5.4, 3.8], 150, 150)
G.fill(oval((137, 158), 14, 11, -30), PARDO); G.pelo(oval((138, 157), 17, 13, -30), 110, lambda p: 100, (4, 8), w=.6, op=.75, cor=PARDO_D)
pe([(84, 169), (78, 167.5), (71, 169), (69, 174), (75, 178.5), (83, 178.5)], [[(75, 170), (67, 168), (61, 170)], [(73, 173), (65, 172.5), (59, 176)], [(74, 176), (67.5, 177.5), (64, 182)]])

# ---------- orelha, olho, focinho, dentes e bigodes ----------
ore = forma([(121, 113), (114, 101), (117, 89), (128, 84), (139, 90), (140, 103), (132, 113)], 9); G.fill(ore, ROSA); G.hachura(ore, 70, 1.7, luz(ore, (.8, -.5)), .48, op=.55); G.fill(forma([(123, 111), (118, 101), (121, 92), (128, 90), (128, 101)], 8), ROSA_D, .55); G.contorno(ore, 1.3)
for k in range(9): G.traco([(119 + k * 1.9, 113 + (k % 3)), (117.5 + k * 1.9, 107 - (k % 2) * 2)], .8, PARDO_D)
ol = oval((99, 125.4), 5.1, 4.7); G.fill(oval((99, 125.6), 6.8, 6), PARDO_L); G.fill(ol, "#170a08"); G.contorno(ol, 1); G.add(f'<circle cx="97.3" cy="123.8" r="1.5" fill="{PAPER}"/>'); G.curva([(91.5, 123.6), (97, 119.4), (104, 120.6), (107, 125)], 1)
nariz = forma([(67.5, 138), (70, 134), (75, 133.5), (76.5, 138), (73, 142), (69, 142)], 8); G.fill(nariz, ROSA); G.contorno(nariz, 1.1); G.fill(oval((71, 138.6), 1.5, 1), INK)
G.fill([(75, 149.5), (80, 150), (79, 158.5), (75.6, 158)], "#f3d68a"); G.contorno([(75, 149.5), (80, 150), (79, 158.5), (75.6, 158)], .8)
G.curva([(70.5, 142.5), (74, 148), (82, 150), (92, 148.5)], 1.2)
for k in range(8): G.add(f'<circle cx="{79 + k % 4 * 3.3:.1f}" cy="{139 + k // 4 * 4 + k % 2:.1f}" r=".7" fill="{INK}"/>')
for x, y in ((40, 128), (36, 139), (39, 150), (47, 158)): G.curva([(80, 141), (62, (y + 139) / 2 - 3), (x, y)], .75, PAPER, .85)
for x, y in ((112, 150), (116, 143)): G.curva([(86, 142), (100, (y + 142) / 2 - 2), (x, y)], .6, INK, .7)
G.salvar(OUT)
