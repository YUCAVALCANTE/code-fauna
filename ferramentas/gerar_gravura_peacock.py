#!/usr/bin/env python3
"""Gera img/jogos/arte/peacock-r-gravura.svg: um pavão-azul (Pavo cristatus) macho com a cauda aberta em leque, no estilo das
gravuras de história natural do século XIX: contorno a traço, penas em fileiras, hachura no lado da sombra e pontilhado. As
marcas da espécie: pescoço azul-cobalto, crista em leque de hastes finas com ponta azul, face branca cortada por uma faixa preta
no olho, asas barradas, e as penas do leque (coberteiras da cauda) com o ocelo: miolo escuro recortado, anel azul-turquesa,
anel de bronze. Ao lado, o assunto do jogo: três penas caídas, em pé sobre um eixo, viram um gráfico de barras.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_peacock.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/peacock-r-gravura.svg"
INK, PAPER = "#0a1626", "#f7efdc"
AZUL, AZUL_L, AZUL_D, VERDE, VERDE_D, BRONZE, OURO, TURQ, NOITE = "#1f5fae", "#6fb0e0", "#123a78", "#4f8a57", "#2c5a3c", "#b07a35", "#e0b04a", "#2fa7ae", "#101f46"
PERNA, ASA, ASA_B = "#a99a86", "#ead9b8", "#5a4632"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4901)
CX, CY = 138, 172      # de onde o leque se abre


def pena(x0, y0, ang, comp, t, barbas=True):
    """Uma pena de ocelo: haste, barbas soltas dos dois lados e o olho na ponta. ang em graus, 90 = para cima."""
    a = math.radians(ang); ux, uy = math.cos(a), -math.sin(a); nx, ny = -uy, ux
    P = lambda s, k: (x0 + ux * s + nx * k, y0 + uy * s + ny * k)
    c = comp - 8 * t
    if barbas:
        lam = [P(comp * .22, -1.2 * t), P(comp * .5, -3.8 * t), P(c, -6.8 * t), P(comp + 1.5 * t, 0), P(c, 6.8 * t), P(comp * .5, 3.8 * t), P(comp * .22, 1.2 * t)]
        lam = catmull(lam, 6, closed=True); G.fill(lam, VERDE)
        for i in range(int(comp / 4.3)):
            s = comp * .25 + i * 4.3
            if s > c: break
            w = (1.4 + 5.2 * (s - comp * .2) / comp) * t
            for l in (-1, 1): G.traco([P(s, 0), P(s + 3.6 * t, l * w)], .5, VERDE_D if i % 3 else OURO, .85)
    G.traco([P(0, 0), P(c, 0)], .8, PAPER, .85)
    olho = lambda r1, r2, d=0: [P(c + d + r1 * math.cos(q), r2 * math.sin(q)) for q in (2 * math.pi * k / 30 for k in range(30))]
    G.fill(olho(7.6 * t, 6.4 * t), BRONZE); G.contorno(olho(7.6 * t, 6.4 * t), .6); G.contorno(olho(6.4 * t, 5.3 * t), .6, OURO)
    G.fill(olho(5 * t, 4.4 * t, -.3 * t), TURQ)
    # o miolo escuro tem um recorte do lado de fora
    G.fill([P(c + (u - .4) * t, v * t) for u, v in ((-3.3, 0), (-1.8, 2.2), (.6, 3), (2.4, 2), (2.3, .8), (.9, 0), (2.3, -.8), (2.4, -2), (.6, -3), (-1.8, -2.2))], NOITE)
    G.traco([P(c - 1.6 * t, -1.7 * t), P(c + .7 * t, -2.2 * t)], .6, AZUL_L, .9)


# ---------- o leque: três fileiras de penas, da mais longa para a mais curta ----------
for n, comp, t, ini in ((25, 132, 1.22, -6), (22, 104, 1.08, -3), (17, 77, .92, 6)):
    qs = [ini + (180 - 2 * ini) * k / (n - 1) for k in range(n)]
    for k in sorted(range(n), key=lambda k: -abs(qs[k] - 90)):   # as de cima, no meio, por último
        q = qs[k]; achata = 1 - .1 * abs(math.cos(math.radians(q)))
        pena(CX, CY, q, comp * achata + random.uniform(-1.5, 1.5), t)

# ---------- as penas-barras: um gráfico de verdade, sobre um eixo com marcas ----------
base = 214
for x, h in ((288, 58), (306, 84), (324, 116)): pena(x, base, 90, h, 1.12)
G.traco([(274, base), (337, base)], 1.5, PAPER); G.traco([(274, base), (274, 92)], 1.5, PAPER)
for k in range(5): G.traco([(270.5, base - 24 * k), (274, base - 24 * k)], 1.1, PAPER)

# ---------- cauda curta e penugem atrás do corpo ----------
tras = forma([(104, 158), (138, 128), (172, 158), (176, 184), (160, 200), (138, 204), (116, 200), (100, 184)], 8)
G.fill(tras, ASA_B); G.hachura(tras, 80, 2, lambda p: 1, .5, op=.6); G.contorno(tras, 1.1)

# ---------- pernas ----------
def perna(x0, y0, x1, y1):
    for w, c in ((5, INK), (3.4, PERNA)): G.traco([(x0, y0), (x1, y1)], w, c)
    for k in range(6): s = .12 + k * .15; X, Y = x0 + (x1 - x0) * s, y0 + (y1 - y0) * s; G.traco([(X - 1.5, Y), (X + 1.5, Y + .6)], .5, INK, .8)
    G.traco([(x1 + .5, y1 - 8), (x1 + 4.5, y1 - 6)], 1.8, INK)
    for dx, dy in ((-12, 3.5), (-3, 6.5), (8, 5), (7, -1)):
        p = [(x1, y1), (x1 + dx * .55, y1 + dy * .3 - 1), (x1 + dx, y1 + dy)]
        for w, c in ((3.6, INK), (2.3, PERNA)): G.curva(p, w, c)
        G.curva([(x1 + dx, y1 + dy), (x1 + dx * 1.18, y1 + dy + 1.6)], 1.1)
perna(128, 194, 124, 221); perna(149, 194, 152, 221)
for x, y, w, b in ((127, 194, 9, 15), (149, 194, 9, 15)):   # coxas claras
    c = forma([(x - w, y - 12), (x + w, y - 12), (x + w * .75, y + b * .3), (x + 1.5, y + b), (x - 3, y + b), (x - w * .8, y + b * .3)], 8)
    G.fill(c, ASA); G.pelo(c, 60, lambda p: 92, (3, 5), w=.5, op=.75); G.hachura(c, 60, 2, luz(c), .55, op=.5); G.contorno(c, 1)

# ---------- asas caídas dos lados, barradas ----------
for l in (-1, 1):
    asa = forma([(CX + l * x, y) for x, y in ((20, 134), (33, 140), (40, 160), (38, 184), (31, 199), (24, 190), (20, 168))], 9)
    G.fill(asa, ASA)
    for k in range(12):
        y = 138 + k * 5.4; s = [(CX + l * (19 + j * 2.4), y + 2 * math.sin(j * .9 + k) + j * .5) for j in range(10)]; s = [q for q in s if dentro(q, asa)]
        if len(s) > 2: G.curva(s, 1.5, ASA_B, .95, 4)
    G.hachura(asa, 70, 2, luz(asa), .6, op=.45); G.contorno(asa, 1.2)

# ---------- corpo e pescoço numa forma só ----------
corpo = forma([(127, 66), (138, 60), (148, 65), (151, 80), (152, 98), (157, 118), (166, 140), (169, 162), (162, 184), (148, 197), (138, 200), (127, 197), (114, 184), (107, 162), (110, 140), (119, 118), (124, 98), (124, 80)], 10)
G.fill(corpo, AZUL); sc = luz(corpo, (-.9, -.35))
peito = forma([(118, 146), (138, 138), (159, 146), (161, 168), (152, 186), (138, 194), (124, 186), (115, 168)], 8); G.fill(peito, VERDE_D, .5)
G.hachura(corpo, 62, 2, sc, .56, op=.65, cor=NOITE); G.hachura(corpo, 14, 2.6, sc, .74, op=.55, cor=NOITE)
for k in range(24):   # fileiras de penas em escama, maiores para baixo
    y = 80 + k * 5; r = 1.9 + k * .11
    for j in range(-9, 10):
        x = CX + (j + (k % 2) * .5) * r * 2.05
        if dentro((x - r, y), corpo) and dentro((x + r, y + 1), corpo):
            G.curva([(x - r, y), (x - r * .5, y + r * 1.05), (x, y + r * 1.4), (x + r * .5, y + r * 1.05), (x + r, y)], .6, NOITE, .85, 3)
            if sc((x, y)) < .52: G.traco([(x - r * .45, y + r * .15), (x - r * .1, y + r * .9)], .75, AZUL_L if random.random() < .72 else TURQ, .95)
G.contorno(corpo, 1.6)

# ---------- cabeça de perfil, olhando para a esquerda ----------
for k in range(11):   # crista: hastes finas com ponta em leque
    a = math.radians(122 - k * 9.6); x0, y0 = 140 + k * .5, 55; L = 21 + 2.4 * math.sin(math.pi * k / 10)
    x1, y1 = x0 + math.cos(a) * L, y0 - math.sin(a) * L
    G.traco([(x0, y0), (x1, y1)], .95, OURO); b = [(x1 + u * math.cos(a) + v * math.sin(a), y1 - u * math.sin(a) + v * math.cos(a)) for u, v in ((-1.5, 0), (1, -1.9), (4.2, -2), (5.2, 0), (4.2, 2), (1, 1.9))]
    G.fill(b, TURQ if k % 2 else AZUL_L); G.contorno(b, .7)
cab = forma([(121, 61), (127, 53), (138, 50), (148, 54), (152, 64), (150, 75), (141, 80), (130, 78), (123, 71)], 10)
G.fill(cab, AZUL); G.hachura(cab, 55, 1.9, luz(cab), .55, op=.6, cor=NOITE); G.pelo(cab, 70, lambda p: 10, (2, 4), w=.5, op=.8, cor=AZUL_L)
sup = [(123, 60), (116, 61.5), (109, 65.5), (107, 69.5), (112, 68.5), (123, 68)]; inf = [(123, 68), (112, 68.8), (113, 71.4), (124, 72.4)]
for p, c in ((sup, "#cdbf9f"), (inf, "#a8987a")): G.fill(p, c); G.contorno(p, 1)
G.fill(oval((117.5, 64.2), 1.3, .7, -18), INK)
G.fill(forma([(124, 59.5), (132, 55.6), (141, 58), (138, 60.8), (130, 61.2)], 6), PAPER); G.fill(forma([(126, 69.5), (133, 67.8), (142, 68), (141, 73), (133, 75.4)], 6), PAPER)
G.curva([(121.5, 64.5), (128, 63.5), (136, 64), (146, 62.5)], 4, NOITE)
G.fill(oval((134, 64), 3.9, 3.7), "#6b3f1c"); G.contorno(oval((134, 64), 3.9, 3.7), .9); G.fill(oval((134, 64), 2.2, 2.2), "#05080f"); G.add(f'<circle cx="132.8" cy="62.8" r="1" fill="{PAPER}"/>')
G.contorno(cab, 1.4)

# ---------- chão ----------
G.chao(70, 214, 228, 34, cor=PAPER)
G.salvar(OUT)
