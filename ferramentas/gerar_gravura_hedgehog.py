#!/usr/bin/env python3
"""Gera img/jogos/arte/hedgehog-risk-gravura.svg: um ouriço-europeu (Erinaceus europaeus) andando, no estilo das gravuras de
história natural do século XIX: contorno a traço, hachura no lado da sombra e pontilhado. As marcas da espécie: manto de espinhos
claros com um anel escuro, deitados para trás; franja de pelo grosso entre o manto e a barriga; focinho comprido com máscara
escura, nariz preto e úmido, orelhas curtas e redondas e patas baixas com unhas compridas. Atrás, discreto, o assunto do jogo:
o vento levanta um telhado, e os fios presos em alfinetes o seguram.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_hedgehog.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, dentro, catmull, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/hedgehog-risk-gravura.svg"
INK, PAPER = "#140c07", "#fbf1dc"
ESP, ESP_M, ANEL, FUNDO = "#f0dfbb", "#d3b684", "#4a3020", "#33211a"
PELO, PELO_L, PELO_D, ROSTO, MASC = "#a98257", "#dcc090", "#5c4029", "#e3c796", "#5a3d29"
VERM, AMAR, PETR, VENTO = "#d0463a", "#efb845", "#3f97a3", "#e9d9b4"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4807)

# ---------- fundo: o vento, a casa e o telhado seguro por fios; o alto direito fica livre para o selo ----------
def vento(x0, x1, y, r, op):
    g = [(x0 + (x1 - x0) * k / 24, y + 2 * (1 - k / 24) ** 2) for k in range(25)] + [(x1 + r * (1 - t * .75) * math.sin(t * 7.6), y + r - r * (1 - t * .75) * math.cos(t * 7.6)) for t in [k / 60 for k in range(1, 61)]]
    lado = [[], []]   # o traço é uma fita: engrossa no meio e some nas pontas
    for k in range(1, len(g) - 1):
        dx, dy = g[k + 1][0] - g[k - 1][0], g[k + 1][1] - g[k - 1][1]; d = math.hypot(dx, dy) or 1; w = .15 + .65 * math.sin(math.pi * k / len(g))
        for z in (0, 1): lado[z].append((g[k][0] - dy / d * w * (1 - 2 * z), g[k][1] + dx / d * w * (1 - 2 * z)))
    G.fill(lado[0] + lado[1][::-1], VENTO, op)
for a in ((14, 92, 30, 11, .75), (46, 158, 14, 9, .6), (8, 52, 54, 9, .6)): vento(*a)
colina = catmull([(252, 121), (268, 117), (292, 115.5), (314, 116), (333, 120)], 8)
G.traco(colina, .9, VENTO, .6)
for _ in range(34): x = random.uniform(258, 332); y = 118 + random.uniform(0, 5); G.traco([(x, y), (x + random.uniform(4, 11), y + random.uniform(-.3, .6))], .5, VENTO, .4)
casa = [(285, 93), (313, 93), (313, 116), (285, 116)]
G.fill(casa, "#c9b38b"); G.hachura(casa, 90, 2.2, lambda p: 1, .45, op=.3); G.hachura(casa, -35, 1.9, luz(casa), .5, op=.5); G.contorno(casa, .9)
for x in (287.5, 304): j = [(x, 98), (x + 6, 98), (x + 6, 105), (x, 105)]; G.fill(j, AMAR); G.contorno(j, .7); G.traco([(x + 3, 98), (x + 3, 105)], .5)
porta = [(296, 116), (296, 102.5), (301.6, 102.5), (301.6, 116)]; G.fill(porta, "#7a4b2c"); G.contorno(porta, .7)
tel = [(277, 86), (299, 64), (323, 79)]
G.fill(tel, "#b04a3b"); G.hachura(tel, 62, 2, lambda p: 1, .45, op=.4); G.hachura(tel, -30, 1.7, luz(tel, (-.6, -.6)), .5, op=.55); G.contorno(tel, 1)
for a, b, c in (((280, 85), (270, 118), "#b04a3b"), ((289, 84), (286, 93), PAPER), ((310, 80.6), (311, 93), AMAR), ((320.5, 79.4), (329, 119), PETR)):
    G.traco([a, b], 1.8, INK, .8); G.traco([a, b], 1, c)
    for p in (a, b): G.fill(oval(p, 2, 2), c); G.contorno(oval(p, 2, 2), .6); G.fill(oval((p[0] - .6, p[1] - .7), .55, .55), "#fff")

# ---------- chão ----------
G.chao(14, 326, 208, 58, VENTO, .5)
for x, w in ((94, 30), (120, 20), (208, 20), (230, 30)):   # sombra de contato sob cada pata
    som = oval((x, 211), w, 4.4, 0); G.fill(som, INK, op=.55); G.hachura(som, 4, 1.2, lambda p: 1, .7, op=.8)
for x, y, l, a in ((22, 214, 17, -20), (44, 220, 14, 200), (316, 216, 17, 196), (296, 222, 13, -12)): folha(G, (x, y), l, a, "#a8763a", INK, .26)

# ---------- pelagem ----------
def pelo(pol, n, d, comp=(4, 8), cor=PELO, w=1.1, fonte=(-.3, -.9)):
    sh = luz(pol, fonte); G.fill(pol, cor); f = d if callable(d) else (lambda p: d)
    G.pelo(pol, n, f, comp, lambda p: 1.1 - sh(p), op=.8, w=.65, cor=PELO_L); G.pelo(pol, n, f, comp, sh, op=.75, w=.6, cor=PELO_D)
    G.hachura(pol, -35, 2.2, sh, .66, op=.4)
    if w: G.contorno(pol, w)
def pata(pts, dedos, escura=False):
    pol = forma(pts, 8); pelo(pol, 90, 92, (3, 6), PELO_D if escura else PELO)
    cor = "#8d6848" if escura else "#c99f73"
    for x, y in dedos:   # o dedo se funde com a pata; a unha nasce da ponta dele e afina
        d = catmull([(x - 5, y - 5.5), (x - .4, y - 3.4), (x + 3, y - .8), (x + 2.6, y + 2), (x - 1.4, y + 2.8), (x - 5, y + 2)], 5)
        G.fill(d, cor); G.traco(d[5:], .9); G.traco([(x - 3.6, y + .6), (x - .6, y + 1.2)], .5, PELO_D)
        for _ in range(7): a = random.uniform(-6, 0); G.traco([(x + a, y - 7), (x + a + random.uniform(.5, 2), y - 2.4)], .7, random.choice((PELO, PELO_D, PELO_L)))
    for x, y in dedos:
        u = catmull([(x + 1, y - 2), (x + 4.6, y - 1.2), (x + 7, y + 3.6)], 5) + catmull([(x + 7, y + 3.6), (x + 3.6, y + 2), (x + .8, y + 1.2)], 5)
        G.fill(u, "#cbb48c" if escura else "#f3e6c6"); G.contorno(u, .65)
pata([(196, 178), (216, 178), (214, 196), (218, 206), (200, 207), (197, 194)], [(203, 207), (209, 208), (215, 207)], True)
pata([(106, 180), (128, 180), (126, 196), (130, 206), (110, 207), (107, 194)], [(115, 207), (121, 208), (127, 207)], True)

# ---------- a franja de pelo entre o manto e a barriga ----------
bar = forma([(56, 166), (110, 172), (170, 172), (226, 166), (242, 178), (232, 188), (196, 192), (140, 193), (88, 192), (60, 184)], 9)
pelo(bar, 520, lambda p: 96 + (p[0] - 150) * -.1, (7, 13), PELO, 0)
for _ in range(110):
    x = random.uniform(70, 232); y = 186 + 5 * math.sin((x - 70) / 162 * math.pi); L = random.uniform(5, 10); G.traco([(x, y), (x + random.uniform(-3, 1), y + L)], .8, random.choice((PELO, PELO_L, PELO_D)))
pata([(70, 176), (98, 174), (100, 194), (104, 209), (78, 211), (70, 196)], [(84, 211), (91, 212), (98, 211)])
pata([(214, 176), (238, 176), (236, 194), (241, 209), (218, 211), (214, 194)], [(224, 211), (231, 212), (238, 211)])

# ---------- a cabeça: focinho comprido, máscara escura ----------
cab = forma([(214, 126), (232, 116), (252, 124), (268, 142), (284, 158), (297, 165), (299, 172), (291, 177), (276, 181), (256, 190), (234, 192), (214, 182), (206, 154)], 9)
raio = lambda p: math.degrees(math.atan2(p[1] - 170, p[0] - 296)) + (10 if p[1] < 165 else -8)
pelo(cab, 480, raio, (3.5, 7), ROSTO, 0)
masc = forma([(286, 160), (276, 163), (264, 163), (250, 157), (240, 146), (243, 136), (253, 137), (262, 143), (272, 150)], 8)
G.fill(masc, MASC); G.pelo(masc, 130, raio, (3, 6), op=.8, w=.6, cor=INK); G.pelo(masc, 50, raio, (3, 5), op=.6, w=.5, cor=PELO_L)
for _ in range(60): i = random.randrange(len(masc)); x, y = masc[i]; a = math.radians(raio((x, y)) + random.uniform(-14, 14)); L = random.uniform(3, 6); G.traco([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], .7, MASC)
i0 = min(range(len(cab)), key=lambda i: math.hypot(cab[i][0] - 238, cab[i][1] - 116)); i1 = min(range(len(cab)), key=lambda i: math.hypot(cab[i][0] - 240, cab[i][1] - 192))
G.traco(cab[i0:i1], 1.3)
G.curva([(290, 176), (280, 175), (270, 178), (264, 176)], 1.1); G.curva([(280, 176.5), (276, 179)], .6)   # a boca
for (x, y), a, L in (((285, 164), 8, 21), ((287, 167.5), 24, 22), ((284, 169), 40, 23), ((280, 167), 55, 23), ((282, 172.5), 70, 20), ((276, 170), 84, 20), ((277, 174), 100, 17)):   # bigodes em leque
    r = math.radians(a); G.fill(oval((x, y), .7, .7), INK); G.curva([(x, y), (x + math.cos(r) * L * .55, y + math.sin(r) * L * .55 - 1.6), (x + math.cos(r) * L, y + math.sin(r) * L)], .5, PAPER, .8)
nz = forma([(292, 162), (299, 160), (305, 164), (305, 170), (299, 173), (293, 170)], 8); G.fill(nz, "#17100d"); G.contorno(nz, .9); G.fill(oval((298, 163.6), 2.6, 1.2, -12), "#a99a90"); G.fill(oval((302.6, 168), 1.2, .9), "#000")
G.fill(oval((257, 149), 5.6, 5.4), "#0c0705"); G.contorno(oval((257, 149), 6.3, 6), .8, "#e3c796"); G.fill(oval((257.6, 149.8), 3.6, 3.5), "#2c170c"); G.fill(oval((255.2, 147), 1.6, 1.6), "#fff"); G.fill(oval((259, 151.4), .7, .7), "#caa98a")

# ---------- o manto de espinhos: fileiras de trás para a frente, cada uma deitada sobre a anterior ----------
manto = forma([(234, 118), (222, 92), (194, 70), (156, 60), (114, 66), (76, 88), (52, 122), (44, 158), (54, 180), (92, 183), (140, 184), (188, 182), (212, 174), (222, 154), (232, 138)], 10)
G.fill(manto, FUNDO)
FX, FY = 240, 176
def direcao(x, y):
    dx, dy = x - FX, (y - FY) * 1.05; d = math.hypot(dx, dy) or 1; vx, vy = dx / d - .5, dy / d - .1 + max(0, (y - 150) / 90); return math.atan2(vy, vx)
pts = []
x0, y0 = 40, 56
for _ in range(9000):
    p = (random.uniform(40, 238), random.uniform(56, 186))
    if dentro(p, manto) and all((p[0] - a) ** 2 + (p[1] - b) ** 2 > 21 for a, b in pts): pts.append(p)
pts.sort(key=lambda p: -math.hypot(p[0] - FX, p[1] - FY))
sm = luz(manto, (-.15, -.95))
for k in range(0, len(pts), 14):   # cada fileira sai em poucos traços, para o arquivo ficar leve
    c = {"i": [], "e": [], "m": [], "a": []}
    for x, y in pts[k:k + 14]:
        a = direcao(x, y) + random.uniform(-.16, .16); L = random.uniform(18, 25) * (.72 if x > 215 else 1); u, v = math.cos(a), math.sin(a)
        def q(t, w): return f"{x + u * L * t - v * w:.1f},{y + v * L * t + u * w:.1f}"
        def lasca(t0, w0, t1, w1): return f"M{q(t0, w0)}L{q(t1, w1)}L{q(t1, -w1)}L{q(t0, -w0)}Z"   # o espinho afina até a ponta
        c["i"].append(lasca(-.04, 1.7, 1.08, .3)); c["m" if sm((x, y)) > .58 else "e"].append(lasca(0, 1.05, 1, .16)); c["a"].append(lasca(.5, .82, .76, .5))
    for t, cor in (("i", INK), ("e", ESP), ("m", ESP_M), ("a", ANEL)):
        if c[t]: G.add(f'<path d="{"".join(c[t])}" fill="{cor}"/>')

# ---------- a orelha, por cima dos primeiros espinhos ----------
enc = lambda P, f=.82: [(236 + (x - 236) * f, 144 + (y - 144) * f) for x, y in P]
ore = forma(enc([(226, 142), (219, 131), (223, 119), (234, 116), (242, 124), (241, 136), (235, 144)]), 8)
pelo(ore, 60, -80, (3, 5), PELO, 0)
dentr = forma(enc([(229, 140), (225, 131), (228, 123), (235, 122), (238, 129), (236, 138)]), 8); G.fill(dentr, "#8a5344"); G.fill(forma(enc([(231, 138), (229, 131), (232, 126), (236, 128), (236, 135)]), 8), "#b67a66")
G.hachura(dentr, 60, 1.3, lambda p: 1, .5, op=.45); G.hachura(dentr, -20, 1.3, luz(dentr, (.4, .8)), .6, op=.7); G.pelo(ore, 34, lambda p: -70, (3, 6), op=.8, w=.55, cor=PELO_L)
for _ in range(46): x = random.uniform(225, 243); G.traco([(x, 138 + random.uniform(-2, 7)), (x + random.uniform(-5, 0), 147 + random.uniform(0, 8))], .8, random.choice((PELO_L, PELO, PELO_D)))
G.traco(ore[5:45], 1)
G.salvar(OUT)
