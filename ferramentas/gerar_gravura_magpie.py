#!/usr/bin/env python3
"""Gera img/jogos/arte/magpie-rec-gravura.svg: uma pega-rabuda (Pica pica) de perfil, pousada na borda de uma capa de disco, no
estilo das gravuras de história natural do século XIX: contorno a traço, hachura no lado da sombra, penas em escama e pontilhado.
As marcas da espécie: cabeça, peito e dorso pretos, a mancha branca do ombro e a barriga branca, a asa com brilho azul e a cauda
comprida e em degraus, de reflexo verde. Embaixo, o assunto do jogo: o disco que sai da capa, com o sulco e o selo amarelo.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_magpie.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/magpie-rec-gravura.svg"
INK, PAPER = "#0d0a10", "#fffaf0"
PRETO, PRETO_L, PRETO_D = "#26283a", "#6d7690", "#14131d"
AZUL, AZUL_L, VERDE, VERDE_L = "#1f5f8f", "#7cc0e0", "#1f6a5d", "#7fcbb2"
BRANCO, CINZA, AMARELO, AMARELO_D, VERM, VERM_D, PERNA = "#fbf3e2", "#b9b2a8", "#f2b62c", "#b57e12", "#c8402f", "#7e2219", "#3b3a46"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5401)
mist = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

# ---------- o disco, meio fora da capa ----------
DX, DY, R = 192, 183, 52
def arco(r, a0, a1, n=50): return [(DX + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), DY + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def corta(pts): return [p for p in pts if p[1] < 236]
disco = corta(oval((DX, DY), R, R, n=180)); G.fill(disco, PRETO_D); 
for k in range(10):
    r = R - 3 - k * 2.9; a = [p for p in arco(r, -95, 46, 90) if p[1] < 234]; G.traco(a, .5, PRETO_L, .75 if k % 4 else 1)
for a0, a1 in ((-62, -44), (-38, -33), (20, 34)):      # o brilho que atravessa os sulcos
    for k in range(14): G.traco(arco(R - 4 - k * 2, a0 + k * .15, a1 - k * .15, 8), 1, PAPER, .32)
for r, c in ((19, AMARELO), (2.4, INK)): G.fill(oval((DX, DY), r, r), c)
G.traco(arco(15, -90, 90, 30), .6, AMARELO_D); G.traco(arco(11.5, -90, 90, 30), .6, AMARELO_D); G.contorno(oval((DX, DY), 19, 19), .9); G.contorno(disco, 1.6, PAPER, .9); G.contorno(disco, 1)

# ---------- a capa: cartão vermelho com raios amarelos, gasto nos cantos ----------
A, B, C, D = (67, 133), (173, 127), (179, 233), (73, 238)
capa = [A, B, C, D]; G.fill(capa, VERM)
S = (123, 183)
def raio(a):
    for q in range(1, 900):
        p = (S[0] + q * .4 * math.cos(a), S[1] + q * .4 * math.sin(a))
        if not dentro(p, capa): return p
    return p
for k in range(0, 24, 2):
    a, b = math.radians(k * 15 - 4), math.radians(k * 15 + 11); G.fill([S, raio(a), raio((a + b) / 2), raio(b)], AMARELO)
G.hachura(capa, 62, 2.6, luz(capa), .6, op=.4); G.hachura(capa, -28, 3.2, luz(capa), .78, op=.35); G.pontilhado(capa, 260, lambda p: .5, r=(.3, .8), op=.4); G.pontilhado(capa, 90, lambda p: .5, r=(.4, 1), op=.6, cor=PAPER)
for r, c in ((27, PRETO_D), (24, BRANCO), (19, AMARELO), (6, PRETO_D)): G.fill(oval(S, r, r), c)
G.hachura(oval(S, 24, 24), 62, 2, luz(oval(S, 24, 24)), .58, op=.45)
G.contorno([(A[0] + 5, A[1] + 5), (B[0] - 5, B[1] + 5), (C[0] - 5, C[1] - 5), (D[0] + 5, D[1] - 5)], .9, PAPER, .8)
lombo = [A, B, (B[0] - 1, B[1] + 2.6), (A[0] + 1, A[1] + 2.6)]; G.fill(lombo, PAPER, .9); G.contorno(capa, 1.5)

G.add('<g transform="translate(2 -9)">')
# ---------- cauda: penas em degrau, as do meio mais compridas; a raiz é larga e coberta de penas curtas ----------
BASE = (196, 108)
k_raiz = lambda k: (4 - k) * 2.3      # cada pena nasce um pouco abaixo da outra
def rectriz(L, desvio, larg, k):
    ang = math.radians(27 + desvio); d = (math.cos(ang), math.sin(ang)); n = (-d[1], d[0])
    bx, by = BASE[0] - k_raiz(k) * .9, BASE[1] + k_raiz(k) * 1.0
    esp = [(bx + d[0] * L * t + n[0] * 5 * math.sin(t * math.pi) * -1, by + d[1] * L * t + n[1] * 5 * math.sin(t * math.pi) * -1) for t in (0, .25, .5, .75, .94, 1)]
    pol, c, e, f = tubo(esp, [larg * .9, larg, larg, larg, larg * .8, .8], 10)
    G.fill(pol, PRETO if k % 2 else VERDE); N = len(c)
    for i in range(6, N - 1):
        for lado, cor in ((e, VERDE_L), (f, AZUL_L if k % 2 else VERDE_L)):
            j = max(0, i - 4); G.traco([c[j], lado[i]], .55, cor if i % 3 else INK, .7)
    G.hachura(pol, 100, 2, luz(pol, (.2, -.9)), .6, op=.5); G.traco(c, 1.2, INK); G.traco(c, .55, PAPER, .85); G.contorno(pol, 2.6, PAPER, .55); G.contorno(pol, 1.1)
for k, (L, dv, w) in enumerate(((74, 13, 5), (92, 9.5, 5.4), (110, 6, 5.8), (128, 2.5, 6.2), (146, -1, 7))): rectriz(L, dv, w, k)

# ---------- pernas: atrás da barriga, dedos agarrados na borda da capa ----------
def perna(calc, pe):
    (hx, hy), (x, y) = calc, pe
    can = tubo([calc, ((hx + x) / 2 + 1, (hy + y) / 2), pe], [3, 2.3, 2.6])[0]; G.contorno(can, 2.4, PAPER, .7); G.fill(can, PERNA)
    for k in range(1, 6): t = k / 6; X, Y = hx + (x - hx) * t, hy + (y - hy) * t; G.traco([(X - 2.2, Y - .4), (X + 1.6, Y + .5)], .6, PRETO_L)
    G.contorno(can, .9)
    for dx, dy in ((9, 3.5), (-3, 7.5), (-9, 6), (-13, 3)):
        u = [(x, y - 1), (x + dx * .55, y - 2.6), (x + dx, y + dy * .45), (x + dx * 1.08, y + dy)]
        for w, c in ((4.9, INK), (3, PERNA), (.7, PRETO_L)): G.curva(u, w, c)
        for w, c in ((2.2, INK), (.9, CINZA)): G.curva([(x + dx * 1.08, y + dy), (x + dx * 1.15, y + dy + 2.5), (x + dx * 1.04, y + dy + 4.4)], w, c)
perna((157, 120), (152, 137)); perna((138, 121), (130, 138))

# ---------- corpo inteiro: a silhueta preta e, por cima, a barriga branca ----------
corpo = forma([(83, 51), (88, 41), (98, 34.5), (110, 34), (121, 39), (128, 49), (134, 60), (146, 69), (166, 79), (186, 92), (203, 106), (200, 115), (184, 119), (164, 124), (143, 125), (122, 118), (106, 104), (98, 88), (94, 74), (87, 64), (83, 57)], 10)
G.contorno(corpo, 4, PAPER, .75); G.fill(corpo, PRETO); sh = luz(corpo, (-.45, -.85))
barr = forma([(107, 101), (118, 103), (132, 101), (150, 100), (172, 104), (188, 110), (184, 119), (164, 124), (143, 125), (122, 118)], 9); G.fill(barr, BRANCO)
G.pelo(barr, 130, lambda p: 24, (4, 8), lambda p: luz(barr)(p), .5, .6); G.hachura(barr, 24, 2, luz(barr, (-.2, -1)), .62, op=.5)
DIR = lambda p: 70 if p[0] < 112 and p[1] > 62 else (22 if p[1] < 62 else 34)
cab = [p for p in corpo]
G.pelo(cab, 620, lambda p: DIR(p), (3, 6), lambda p: 0 if dentro(p, barr) else .35 + .65 * (1 - sh(p)), .55, .8, PRETO_L)
G.pelo(cab, 420, lambda p: DIR(p), (3, 6), lambda p: 0 if dentro(p, barr) else .3 + sh(p), .55, .9, INK)
G.pelo(cab, 90, lambda p: DIR(p), (2.5, 5), lambda p: 0 if dentro(p, barr) else max(0, .55 - sh(p)) * 1.6, .55, .8, AZUL_L)
for i in range(30):      # a divisa entre o peito preto e a barriga: penas que entram umas nas outras
    x = 106 + i * 2.5; y = 101 + 2 * math.sin(i) - (x - 106) * .015; G.traco([(x, y - 3), (x + 4, y + 3.4 + random.random() * 3)], 1.2, PRETO_D)
G.contorno(corpo, 1.4)

sub_ = forma([(172, 105), (190, 104), (206, 107), (216, 114), (213, 121), (198, 124), (180, 123), (170, 119), (176, 112)], 8)      # o preto sob a base da cauda
G.fill(sub_, PRETO); G.pelo(sub_, 90, lambda p: 24, (4, 8), None, .55, .8, PRETO_L); G.pelo(sub_, 90, lambda p: 24, (4, 8), None, .6, .9, INK)
for i in range(9): y = 107 + i * 1.9; G.traco([(172 + abs(i - 4) * .5, y), (179, y + 2)], 1.3, PRETO_D)
G.curva([(182, 123.3), (198, 124), (213, 121), (216, 114), (206, 107)], 1.2)

# ---------- asa dobrada: ombro branco, coberteiras escuras e rêmiges de brilho azul ----------
def remige(a, b, c, larg, cor, cl):
    pol, e, l1, l2 = tubo([a, b, c], [larg * .7, larg, .7], 12); G.fill(pol, cor)
    for i in range(3, len(e) - 1):
        j = max(0, i - 3); G.traco([e[j], l1[i]], .5, cl, .8 if i % 3 else .4); G.traco([e[j], l2[i]], .5, INK, .6)
    G.traco(e, .9, INK); G.traco(e, .4, PAPER, .8); G.contorno(pol, .9)
for k in range(7):      # primárias, debaixo: as mais compridas passam da barriga
    remige((158 - k * 2, 101 + k * .8), (182 - k * 3, 108 + k * .9), (215 - k * 7, 119 + k * .1), 3.1, PRETO if k % 2 else AZUL, AZUL_L)
for k in range(6):      # secundárias, com o brilho azul inteiro
    remige((134 + k * 2.6, 78 + k * 3.7), (160 + k * 1.2, 88 + k * 3.1), (193 - k * 2.6, 103.5 + k * 1.9), 4.3, AZUL, AZUL_L)
for f in range(3):      # coberteiras em três fileiras
    for k in range(7 - f):
        x, y = 120 + f * 9 + k * 3.4, 71 + f * 2.5 + k * 4.6; r = 4.6
        p = forma([(x - r, y - 2), (x + r * .5, y - 3), (x + r * 1.7, y + 2.4), (x + r * .7, y + 4.3), (x - r * .7, y + 2.5)], 6); G.fill(p, PRETO if f < 2 else AZUL); G.hachura(p, 20, 1.3, lambda q: 1, .5, op=.6, cor=PRETO_L if f < 2 else AZUL_L); G.contorno(p, .8)
ombro = forma([(117, 64), (130, 63.5), (146, 71), (163, 81), (176, 91), (163, 91.5), (146, 86), (130, 79), (118, 72)], 9); G.fill(ombro, BRANCO); G.contorno(ombro, 1)
G.pelo(ombro, 70, lambda p: 30, (4, 8), lambda p: luz(ombro)(p), .5, .65); 
for k in range(3):
    for j in range(6):
        x, y = 124 + j * 7 + k * 2, 67.5 + j * 3.6 + k * 4.2
        if dentro((x, y), ombro): G.curva([(x - 2.6, y), (x + 1, y + 2.6), (x + 3.6, y + .8)], .55, INK, .7, 4)
for i in range(9): x, y = 163 + i * 1.5, 82 + i * 1.15; G.traco([(x, y), (x + 5, y + 3)], .9, BRANCO)

# ---------- cabeça: bico forte com as cerdas sobre a narina, e o olho atento ----------
CANTO = (91, 56.5)
inf = forma([CANTO, (82, 56), (73, 56.2), (67.5, 57.6), (74, 59.8), (83, 61), (94, 61.5), (96, 58)], 7); sup = forma([(94, 46), (82, 46.4), (73, 49), (66, 54), (64.8, 57.4), (71, 55.6), (80, 55), CANTO, (96, 52)], 7)
for q in (inf, sup): G.contorno(q, 3, PAPER, .75)
for q in (inf, sup): G.fill(q, PERNA); G.hachura(q, 8, 1.3, luz(q), .5, op=.8, w=.6); G.contorno(q, 1)
G.curva([(86, 47.6), (78, 49.2), (70, 52.6)], 1, PRETO_L); G.curva([CANTO, (80, 55.6), (69, 56.8)], 1)
G.fill(forma([(99, 44), (91, 45), (88.5, 49), (90, 56), (91.5, 62.5), (99, 63)], 7), PRETO)      # a face cobre a base do bico
for k in range(34):      # cerdas: compridas sobre a narina, curtas na base de baixo
    y = 44.6 + k * .55; L = (9 - k * .25 if k < 16 else 3) + random.random() * 2.4; x = 96 + random.random() * 2 - (1.5 if k > 24 else 0); G.curva([(x, y - .4), (x - L * .6, y - .2), (x - 4 - L, y + 1)], .8, INK if k % 3 else PRETO_L, 1, 4)
ox, oy = 101.5, 48.5
G.fill(oval((ox, oy), 6, 5.2), PRETO_D); G.contorno(oval((ox, oy), 5.4, 4.8), .7, PRETO_L); G.fill(oval((ox, oy), 4, 4), "#4a2c16"); G.fill(oval((ox, oy), 2.8, 2.8), INK); G.fill(oval((ox - 1.3, oy - 1.4), 1.2, 1.1, n=14), PAPER)
G.curva([(95, 45), (101, 42.4), (108, 45.5)], 1, PRETO_L)

G.add('</g>')
G.salvar(OUT)
