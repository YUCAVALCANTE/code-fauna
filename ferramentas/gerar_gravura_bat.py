#!/usr/bin/env python3
"""Gera img/jogos/arte/bat-a11y-gravura.svg: uma morcega-das-frutas (Artibeus lituratus) em voo, de frente, no estilo das gravuras
de história natural do século XIX: contorno a traço, hachura no lado da sombra, pontilhado e pelo em traços curtos.
As marcas da espécie: as quatro listras claras no rosto, a folha em pé sobre o nariz, orelhas curtas e largas, olhos grandes, pelo
pardo e asas de pele fina esticada entre os dedos, com o polegar em gancho e sem cauda. O assunto do jogo está nos ecos que saem
dela e voltam do vão de uma porta aberta.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_bat.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/bat-a11y-gravura.svg"
INK, PAPER, TERRA = "#141b2b", "#fdfaf2", "#e3a084"
PELO, PELO_L, PELO_D, PELE, PELE_L, PELE_D, OSSO, LISTRA, NARIZ = "#8a5a3e", "#cf9e78", "#4d2e20", "#a5563c", "#d08a68", "#6b3325", "#dba27e", "#fbf0dc", "#c98a72"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5601)
CX, CY, GIRO = 166, 112, math.radians(-7)


def P(x, y):
    """Do desenho de pé para a folha: o corpo inteiro inclinado na curva do voo."""
    return (CX + x * math.cos(GIRO) - y * math.sin(GIRO), CY + x * math.sin(GIRO) + y * math.cos(GIRO))
def T(pts): return [P(*p) for p in pts]
def mistura(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# ---------- os ecos: arcos que saem da boca e voltam do vão da porta ----------
porta = [(296, 226), (296, 176)] + [(312 + 16 * math.cos(a), 176 - 18 * math.sin(a)) for a in (math.pi - k * math.pi / 12 for k in range(13))] + [(328, 176), (328, 226)]
for k in range(5):
    r = 30 + k * 21; arco = [(190 + r * math.cos(a), 128 + r * math.sin(a)) for a in (math.radians(8 + j * 3) for j in range(21))]
    arco = [p for p in arco if p[0] < 290 and p[1] < 232]
    if len(arco) > 2: G.traco(arco, 1.5 - k * .12, TERRA, .85 - k * .08)
G.fill(porta, PAPER, .95); G.contorno(porta, 1.3, TERRA)
folha_ = [(328, 176), (337, 168), (337, 234), (328, 226)]; G.fill(folha_, TERRA); G.hachura(folha_, 80, 1.8, lambda p: 1, .5, op=.5); G.contorno(folha_, .9)
G.fill([(296, 226), (328, 226), (314, 236), (270, 236)], PAPER, .35)


# ---------- asas ----------
def asa(s, k=1.0):
    """s = 1 à direita, -1 à esquerda; k estica a ponta (a asa de trás aparece um pouco mais curta)."""
    Q = lambda x, y: P(s * x * k, y)
    ombro, cot, pun, torn = (15, -14), (48, 12), (68, -40), (12, 62)
    d3 = [pun, (104, -52), (134, -34), (158, 4)]; d4 = [pun, (100, -20), (116, 12), (121, 50)]; d5 = [pun, (80, -6), (82, 28), (76, 62)]
    def bar(a, b, f):      # a barra da asa encolhe entre os dedos
        m = mistura(a, b, .5); d = math.hypot(b[0] - a[0], b[1] - a[1]); n = ((b[1] - a[1]) / d, -(b[0] - a[0]) / d)
        if n[1] > 0: n = (-n[0], -n[1])
        return catmull([a, (mistura(a, b, .25)[0] + n[0] * f * .75, mistura(a, b, .25)[1] + n[1] * f * .75), (m[0] + n[0] * f, m[1] + n[1] * f), (mistura(a, b, .75)[0] + n[0] * f * .75, mistura(a, b, .75)[1] + n[1] * f * .75), b], 6)
    frente = catmull([ombro, (40, -36), pun], 8)
    c3, c4, c5 = catmull(d3, 10), catmull(d4, 10), catmull(d5, 10)
    b34, b45, b5t = bar(d3[-1], d4[-1], 12), bar(d4[-1], d5[-1], 13), bar(d5[-1], torn, 15)
    panos = [(c3 + b34 + c4[::-1], 62, .15), (c4 + b45 + c5[::-1], 80, .3), (c5 + b5t + [(8, 30), ombro] + frente, 98, .45)]
    G.fill([Q(*p) for p in frente + c3 + b34 + b45 + b5t + [(8, 30)]], PELE)
    for pol, ang, base in panos:
        pol = [Q(*p) for p in pol]; sh = luz(pol, (-.55 * (1 if s > 0 else .2), -.8))
        x0 = min(p[0] for p in pol); x1 = max(p[0] for p in pol)
        G.pontilhado(pol, 200, lambda p: .7 - sh(p) * .5, cor=PELE_L, op=.75, r=(.35, .9))
        G.hachura(pol, ang if s > 0 else 180 - ang, 2.1, sh, .45, op=.5); G.hachura(pol, (ang if s > 0 else 180 - ang) + 58, 3, sh, .66, op=.34); G.pontilhado(pol, 120, sh)
    # veias: fibras finas que correm do braço para a barra
    for a, b in ((d3, d4), (d4, d5)):
        A, B = catmull(a, 10), catmull(b, 10)
        for u in (.3, .5, .7):
            f = [mistura(A[i], B[i], u + .06 * math.sin(i * .5)) for i in range(8, 25, 3)]; G.curva([Q(*p) for p in f], .5, PELE_L, .8, 4)
    for u in (.2, .36, .52, .68, .84):
        t = mistura(ombro, cot, u) if u < .6 else mistura(cot, (74, 0), (u - .6) * 2.2); e = b5t[int((1 - u) * (len(b5t) - 1))]
        m = mistura(t, e, .5); G.curva([Q(*t), Q(m[0] + 2.5, m[1]), Q(*mistura(t, e, .86))], .5, PELE_L, .8, 6)
    # ossos: braço, antebraço e dedos, mais grossos perto do punho
    def osso(c, w0, w1, nos=()):
        c = [Q(*p) for p in c]; N = len(c)
        for i in range(N - 1): G.traco([c[i], c[i + 1]], w0 + (w1 - w0) * i / N + 1.5, INK)
        for i in range(N - 1): G.traco([c[i], c[i + 1]], w0 + (w1 - w0) * i / N, OSSO)
        for j in nos: q = oval(c[j], w0 * .62, w0 * .62, n=18); G.fill(q, OSSO); G.contorno(q, .6)
    osso(c5, 2.3, .9, (10, 20)); osso(c4, 2.3, .9, (10, 20)); osso(c3, 2.7, 1, (10, 20))
    osso(catmull([pun, (88, -40), (104, -52)], 6), 1.5, .9)
    osso(catmull([ombro, (32, 2), cot], 6), 5, 4); osso(catmull([cot, (60, -12), pun], 6), 4.4, 3.2)
    for c, w in ((oval(Q(*cot), 3.4, 3.4, n=20), .8), (oval(Q(*pun), 3.3, 3.3, n=20), .8)): G.fill(c, OSSO); G.contorno(c, w)
    ante = [Q(*p) for p in [(46, 12), (58, -14), (66, -38), (70, -38), (63, -11), (51, 14)]]; G.hachura(ante, 20, 1.5, lambda p: 1, .5, op=.45)
    G.curva([Q(68, -42), Q(66, -51), Q(70, -57)], 3.4, INK); G.curva([Q(68, -42), Q(66, -51), Q(70, -57)], 2, OSSO); G.curva([Q(70, -57), Q(75, -58.5), Q(77, -54)], 1.5, PAPER)
    borda = [Q(*p) for p in b34 + b45 + b5t]; G.traco(borda, 1.1); G.traco([Q(*p) for p in frente], 1.1)
    # perna, dentro da pele, e o pé com as garras
    osso(catmull([(8, 40), (17, 50), torn], 6), 3, 2)
    for i in range(5):
        x, y = torn[0] - 3 + i * 1.9, torn[1] + 1; G.curva([Q(x, y), Q(x + (i - 2) * .5, y + 6), Q(x + (i - 2) * .9 - .8, y + 10)], 1.9, INK); G.curva([Q(x, y), Q(x + (i - 2) * .5, y + 6)], 1, OSSO)
asa(-1, .97); asa(1)

# ---------- corpo ----------
cor = forma(T([(-17, -20), (-21, -2), (-20, 18), (-14, 38), (-6, 48), (0, 50), (6, 48), (14, 38), (20, 18), (21, -2), (17, -20), (0, -28)]), 10)
sh = luz(cor, (-.7, -.5)); G.fill(cor, PELO)
pei = forma(T([(-10, -14), (-12, 4), (-9, 24), (0, 36), (9, 24), (12, 4), (10, -14)]), 8); G.fill(pei, PELO_L, .55)
dc = lambda p: 90 + (p[0] - CX) * -1.6 - 7
G.pelo(cor, 420, dc, (4, 7.5), cor=PELO_L, op=.85, w=.55, escuro=lambda p: 1 - sh(p) * .6); G.pelo(cor, 460, dc, (3.5, 7), op=.62, w=.45, escuro=lambda p: .4 + sh(p) * .6)
G.hachura(cor, -38, 2, sh, .6, op=.45); G.pontilhado(cor, 90, sh)
for p in cor[::2]:
    a = math.radians(dc(p) + random.uniform(-18, 18)); G.traco([p, (p[0] + 4.5 * math.cos(a), p[1] + 4.5 * math.sin(a))], .6, INK, .85)

# ---------- orelhas ----------
for s in (-1, 1):
    o = forma(T([(s * 9, -52), (s * 13, -68), (s * 23, -78), (s * 30, -68), (s * 29, -52), (s * 20, -42)]), 9); G.fill(o, PELE)
    d = forma(T([(s * 14, -52), (s * 17, -65), (s * 23, -72), (s * 26, -65), (s * 25, -53), (s * 19, -46)]), 9); G.fill(d, PELE_L); G.hachura(d, 70, 1.7, luz(d, (-.5, .8)), .42, op=.55)
    for j in range(4): a, b = (s * (17 + j * 2), -50), (s * (19.5 + j * 2), -60 + j); G.traco(T([a, b]), .5, PELE_D, .8)
    G.hachura(o, 30, 1.9, luz(o), .55, op=.45); G.contorno(o, 1.1); tr = forma(T([(s * 15, -46), (s * 15.5, -56), (s * 18, -57), (s * 18.5, -47)]), 6); G.fill(tr, LISTRA); G.contorno(tr, .7)

# ---------- cabeça ----------
cab = forma(T([(0, -60), (-13, -56), (-22, -44), (-22, -30), (-14, -19), (-7, -12), (0, -10), (7, -12), (14, -19), (22, -30), (22, -44), (13, -56)]), 10)
G.fill(cab, PELO); sc = luz(cab, (-.6, -.7)); foc = P(0, -26)
dr = lambda p: math.degrees(math.atan2(p[1] - foc[1], p[0] - foc[0]))
G.pelo(cab, 240, dr, (3, 5.5), cor=PELO_L, op=.8, w=.5); G.pelo(cab, 280, dr, (2.5, 5), op=.6, w=.42); G.hachura(cab, -35, 1.9, sc, .62, op=.45)
for s in (-1, 1):      # as quatro listras: duas largas sobre os olhos, duas finas nas bochechas
    l1 = forma(T([(s * 2.5, -33), (s * 5, -44), (s * 11, -54), (s * 15, -54), (s * 11, -44), (s * 6, -34)]), 8); G.fill(l1, LISTRA); G.pelo(l1, 34, dr, (2, 4), op=.5, w=.4); G.contorno(l1, .6, op=.7)
    l2 = forma(T([(s * 8, -22), (s * 15, -28), (s * 21, -36), (s * 21, -31), (s * 15, -23), (s * 9, -19)]), 8); G.fill(l2, LISTRA); G.pelo(l2, 20, dr, (2, 4), op=.5, w=.4); G.contorno(l2, .6, op=.7)
G.contorno(cab, 1.1)
for p in cab[::3]:
    a = math.radians(dr(p) + random.uniform(-20, 20)); G.traco([p, (p[0] + 3.6 * math.cos(a), p[1] + 3.6 * math.sin(a))], .55, INK, .85)
for s in (-1, 1):
    x, y = P(s * 12.5, -36); G.fill(oval((x, y), 5.6, 5.2), PELO_D); G.fill(oval((x, y), 4.5, 4.5), "#0e0a0a"); G.contorno(oval((x, y), 4.5, 4.5), .8); G.fill(oval((x - 1.4, y - 1.6), 1.4, 1.3, n=16), PAPER); G.fill(oval((x + 1.5, y + 1.5), .6, .6, n=10), PAPER, .7)
foc_ = forma(T([(-8, -26), (-9, -18), (-5, -12), (0, -10), (5, -12), (9, -18), (8, -26), (0, -30)]), 8); G.fill(foc_, PELO_L); G.pontilhado(foc_, 40, lambda p: .8, r=(.35, .7)); G.contorno(foc_, .7, op=.75)
fl = forma(T([(0, -44), (-3.4, -36), (-5.6, -28), (-4.6, -23.5), (0, -22), (4.6, -23.5), (5.6, -28), (3.4, -36)]), 8); G.fill(fl, NARIZ); G.hachura(fl, 80, 1.3, luz(fl), .5, op=.5); G.contorno(fl, 1); G.traco(T([(0, -41), (0, -29)]), .6)
for s in (-1, 1): G.fill(oval(P(s * 2.1, -25.4), 1.1, 1.3, n=14), INK)
G.curva(T([(-7, -18), (-3.5, -15.4), (0, -16.8), (3.5, -15.4), (7, -18)]), 1.1)
for s in (-1, 1): G.fill(T([(s * 3.8, -15.8), (s * 2.3, -16), (s * 3, -12.8)]), PAPER); G.contorno(T([(s * 3.8, -15.8), (s * 2.3, -16), (s * 3, -12.8)]), .5)
for s in (-1, 1):
    for j in range(3): G.curva(T([(s * 6.5, -20 + j * 1.6), (s * 13, -19 + j * 3), (s * 19, -17 + j * 4.5)]), .4, LISTRA, .8)

G.salvar(OUT)
