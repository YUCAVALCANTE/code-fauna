#!/usr/bin/env python3
"""Gera img/jogos/arte/collie-dev-gravura.svg: uma border collie, a Collie do jogo, sentada de frente no pasto, no estilo
das gravuras de história natural do século XIX: contorno a traço, pelo longo em traços curtos, hachura no lado da sombra.
As marcas da raça no desenho: preta e branca, listra branca na testa, uma orelha em pé e a outra dobrada, juba e peito
claros, patas brancas, ponta da cauda branca e olhar fixo. Atrás, discreto, o assunto do jogo: a lousa com as linhas que
saem e as que entram, e uma ovelha esperando para voltar pela porteira.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_collie.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, folha, dentro as G_dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/collie-dev-gravura.svg"
INK, PAPER, GIZ = "#0c1512", "#f6f2e6", "#f8d568"
PRETO, PRETO_L, PRETO_D, BRANCO, SOMBRA, MADEIRA, FOLHA = "#2a3134", "#8b999c", "#0d1214", "#f3eee0", "#8d948c", "#a9774a", "#6f9d7c"
G = Gravura((0, 0, 340, 250), INK, PAPER, seed=4203)
esp = lambda pts, s=1, cx=185: [(cx + s * x, y) for x, y in pts]

def pelagem(pol, n, d, comp=(4, 9), w=1.1, claro=False):
    sh = luz(pol, (-.55, -.8)); base, a, b = (BRANCO, SOMBRA, "#5e665f") if claro else (PRETO, PRETO_L, PRETO_D)
    G.fill(pol, base); G.pelo(pol, n, d, comp, op=.62, w=.5, cor=a); G.pelo(pol, n // 2, d, comp, sh, op=.7, w=.5, cor=b)
    G.hachura(pol, -35, 2.3, sh, .64, op=.35 if claro else .45); G.contorno(pol, w)

def brilho(pol, w=.75, comp=4.5):
    """Luz de borda: fios claros rente ao contorno, em cima e à esquerda, para o preto não sumir no fundo escuro."""
    sh = luz(pol, (-.55, -.8))
    for (x, y), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if sh((x, y)) > .52: continue
        d = math.hypot(x2 - x, y2 - y) or 1; ux, uy = (x2 - x) / d, (y2 - y) / d
        for _ in range(max(1, int(d / 1.1))):
            t = random.random() * d; a, b = x + ux * t - uy * 1.2, y + uy * t + ux * 1.2; k = random.uniform(.6, 1.2) * comp
            G.traco([(a, b), (a + ux * k - uy * k * .35, b + uy * k + ux * k * .35)], w, "#a9b6b8", .85)

# ---------- fundo: lousa com o que saiu e o que entrou, cerca e ovelha ----------
for x in (13, 105):
    p = [(x - 3.5, 100), (x, 95), (x + 3.5, 100), (x + 3.5, 232), (x - 3.5, 232)]; G.fill(p, MADEIRA); G.hachura(p, 88, 2, luz(p), .5, op=.5); G.contorno(p, .8, INK, .8)
q = [(7, 106), (111, 106), (111, 184), (7, 184)]; G.fill(q, MADEIRA); G.hachura(q, 0, 2, luz(q), .45, op=.4); G.contorno(q, 1)
q = [(13, 112), (105, 112), (105, 178), (13, 178)]; G.fill(q, "#17332d"); G.contorno(q, .8)
for k, (s, c, ini, fim) in enumerate((("=", PAPER, 30, 78), ("-", "#ffaa98", 36, 90), ("+", "#a3e6ad", 36, 98), ("+", "#a3e6ad", 36, 72), ("=", PAPER, 30, 60))):
    y = 122 + k * 11.5
    if s != "=": G.traco([(18, y), (24, y)], 1.6, c)
    if s == "+": G.traco([(21, y - 3), (21, y + 3)], 1.6, c)
    G.curva([(ini, y), ((ini + fim) / 2, y - .8), (fim, y + .3)], 2, c, .55 if s == "=" else .95)
# ovelha ao longe, atrás da cerca
la = forma([(290, 179), (298, 168), (311, 164), (324, 167), (333, 176), (334, 188), (326, 197), (310, 200), (295, 196), (288, 189)], 7)
for x in (299, 306, 317, 323): G.traco([(x, 192), (x, 232)], 3.4, INK); G.traco([(x, 192), (x, 231)], 2.2, '#5b676a')
G.fill(la, BRANCO, .95)
for _ in range(64):
    x, y = random.uniform(290, 343), random.uniform(155, 198)
    if ((x - 311) / 21) ** 2 + ((y - 182) / 16) ** 2 < .95: G.curva([(x - 2.4, y + 1), (x - 1.4, y - 1.6), (x + 1.4, y - 1.6), (x + 2.4, y + 1)], .55, "#6d746c", .8)
G.contorno(la, .9)
c = forma([(282, 169), (289, 165), (296, 170), (295, 181), (288, 189), (282, 182)], 7); G.fill(c, PRETO); G.contorno(c, .8); G.add(f'<circle cx="286" cy="175" r="1.1" fill="{PAPER}"/>')
o = forma([(295, 170), (303, 168), (305, 172), (297, 175)], 6); G.fill(o, PRETO); G.contorno(o, .6)
for x in (280, 334):
    p = [(x - 3.5, 170), (x, 165), (x + 3.5, 170), (x + 3.5, 230), (x - 3.5, 230)]; G.fill(p, MADEIRA); G.hachura(p, 88, 2, luz(p), .5, op=.5); G.contorno(p, .8, INK, .8)
for y in (186, 202, 217):
    p = [(275, y), (339, y - 1.5), (339, y + 5), (275, y + 6)]; G.fill(p, MADEIRA); G.hachura(p, 2, 1.8, luz(p), .5, op=.45); G.contorno(p, .7, INK, .8)

# ---------- chão ----------
G.chao(24, 318, 237, 60, PAPER, .5)
for x, k in ((40, .8), (92, 1), (296, 1), (322, .7)):
    for a in (-118, -100, -82, -64): folha(G, (x, 238), 20 * k * random.uniform(.8, 1.1), a, FOLHA, INK, .07)

# ---------- cauda, com a ponta branca ----------
cau = forma([(226, 216), (240, 220), (248, 210), (250, 194), (253, 178), (263, 166), (271, 176), (275, 194), (274, 212), (266, 230), (250, 240), (232, 239)], 8)
pelagem(cau, 240, lambda p: -78 if p[0] > 246 and p[1] < 222 else -20)
for _ in range(520):  # o branco nasce em mechas dentro do preto, sem linha na divisa
    x, y = random.uniform(249, 276), random.uniform(168, 208); q = (x + (x - 262) * .1, y - random.uniform(6, 11))
    if all(G_dentro(k, cau) for k in ((x, y), q)) and y < 197 + random.random() * 10: G.traco([(x, y), ((x + q[0]) / 2 + .6, (y + q[1]) / 2), q], 1.5, random.choice((BRANCO, BRANCO, BRANCO, "#d5d6c9")))
for _ in range(26):
    x, y = random.uniform(252, 273), random.uniform(180, 206); G.traco([(x, y), (x + .5, y - 6)], .45, "#5e665f", .8)
G.contorno(cau, 1.1); brilho(cau)

# ---------- corpo sentado ----------
corpo = forma(esp([(0, 104), (30, 112), (48, 138), (58, 172), (64, 206), (58, 236), (0, 240), (-58, 236), (-64, 206), (-58, 172), (-48, 138), (-30, 112)]), 8)
pelagem(corpo, 820, lambda p: 90 - (p[0] - 185) * .35); brilho(corpo)
for s in (-1, 1):
    cx = forma(esp([(38, 178), (56, 180), (68, 198), (70, 222), (60, 238), (36, 239), (28, 222), (28, 196)], s), 8); pelagem(cx, 230, lambda p, s=s: 90 - s * 28); brilho(cx, .65, 4)
    pe = forma(esp([(30, 230), (44, 224), (62, 226), (70, 234), (64, 242), (36, 243), (28, 238)], s), 7); pelagem(pe, 60, lambda p, s=s: 90 - s * 70, (2, 4), .9, True)
    for x in (46, 54, 62): G.traco(esp([(x, 234), (x + 1, 241)], s), .8)

# ---------- patas da frente e peito branco ----------
for s in (-1, 1):
    pa = forma(esp([(6, 172), (26, 168), (30, 192), (27, 216), (31, 232), (28, 243), (6, 243), (3, 232), (7, 214)], s), 8); pelagem(pa, 150, lambda p: 90, (3, 7), 1, True)
    for x in (11, 17, 23): G.traco(esp([(x, 235), (x + .5, 242)], s), .9)
peito = [(185 + x, y) for x, y in forma([(-26, 92), (0, 100), (26, 92), (36, 112), (36, 134), (29, 154), (18, 172), (0, 188), (-18, 172), (-29, 154), (-36, 134), (-36, 112)], 8)]
G.fill(peito, BRANCO)
for (x, y) in peito[::2]:  # mechas de tamanhos desiguais por cima do preto, sem contorno contínuo
    if y < 100: continue
    for _ in range(2):
        a = math.radians(90 - (x - 185) * 1.1 + random.uniform(-16, 16)); k = random.uniform(6, 13); b = random.uniform(1.6, 2.8)
        x0, y0 = x - math.cos(a) * 4 + random.uniform(-1.5, 1.5), y - math.sin(a) * 4
        m = [(x0 - b * math.sin(a), y0 + b * math.cos(a)), (x0 + math.cos(a) * k * .6 - b * .5 * math.sin(a), y0 + math.sin(a) * k * .6 + b * .5 * math.cos(a)), (x0 + math.cos(a) * k, y0 + math.sin(a) * k), (x0 + b * math.sin(a), y0 - b * math.cos(a))]
        G.fill(m, BRANCO); G.traco(m[1:], .5, INK, .55)
sh = luz(peito, (-.55, -.8)); G.pelo(peito, 420, lambda p: 90 - (p[0] - 185) * .7, (5, 11), op=.62, w=.5, cor=SOMBRA); G.pelo(peito, 190, lambda p: 90 - (p[0] - 185) * .7, (5, 11), sh, op=.7, w=.5, cor="#5e665f")
G.hachura(peito, -35, 2.3, sh, .64, op=.3)

# ---------- orelhas: a esquerda em pé, a direita dobrada ----------
e1 = forma([(150, 56), (145, 36), (143, 14), (150, 9), (163, 20), (175, 38), (170, 54)], 8); pelagem(e1, 110, lambda p: -100, (3, 6)); brilho(e1, .65, 3.5)
d1 = forma([(155, 48), (150, 32), (149, 19), (158, 28), (167, 42)], 7); G.fill(d1, "#a8796b"); G.pelo(d1, 34, lambda p: -96, (4, 8), op=.8, w=.5, cor=BRANCO); G.contorno(d1, .5, INK, .6)
e2 = forma([(196, 46), (204, 26), (217, 17), (231, 22), (241, 38), (247, 54), (238, 56), (229, 49), (222, 58), (206, 58)], 8); pelagem(e2, 130, lambda p: 50, (3, 6)); brilho(e2, .7, 4)
G.curva([(206, 32), (216, 26), (228, 30), (236, 42)], .8, PRETO_L, .8)

# ---------- cabeça ----------
cab = forma([(185, 34), (205, 37), (220, 50), (226, 68), (225, 86), (216, 101), (203, 113), (185, 120), (167, 113), (154, 101), (145, 86), (144, 68), (150, 50), (165, 37)], 8)
cab = [(x + (math.sin(i * 1.9) * 1.6 if y > 74 else 0), y) for i, (x, y) in enumerate(cab)]
pelagem(cab, 560, lambda p: math.degrees(math.atan2(p[1] - 66, p[0] - 185)), (4, 8), .9); brilho(cab, .65, 4)
# listra branca da testa que abre no focinho
li = forma([(185, 34), (190, 44), (191, 58), (195, 70), (208, 82), (211, 96), (203, 109), (185, 117), (167, 109), (159, 96), (162, 82), (175, 70), (179, 58), (180, 44)], 8)
G.fill(li, BRANCO); G.pelo(li, 170, lambda p: -90 if p[1] < 66 else math.degrees(math.atan2(p[1] - 78, p[0] - 185)), (3, 6), op=.6, w=.45, cor=SOMBRA); G.hachura(li, -35, 2.2, luz(li), .66, op=.35)
for s in (-1, 1):
    G.fill(oval((185 + s * 20, 68), 7.2, 6.6), PRETO_D); G.fill(oval((185 + s * 20, 68), 5.6, 5.4), "#e0a030"); G.contorno(oval((185 + s * 20, 68), 5.6, 5.4), .8)
    G.fill(oval((185 + s * 19.4, 68), 2.9, 3.1), "#000"); G.add(f'<circle cx="{183.2 + s * 19.4:.1f}" cy="66" r="1.4" fill="{PAPER}"/>')
    G.curva(esp([(12, 61), (20, 57.5), (28, 61)], s), 1.1, PRETO_L, .9)
    for k in range(3): G.curva(esp([(13, 98 + k * 3), (24, 97 + k * 4), (34, 99 + k * 5.5)], s), .45, INK, .6)
nar = forma([(174, 80), (185, 77.5), (196, 80), (195, 87), (185, 92.5), (175, 87)], 7); G.fill(nar, "#12100f"); G.contorno(nar, .8); G.curva([(178, 81.4), (185, 80), (192, 81.4)], .9, PAPER, .55)
G.traco([(185, 92), (185, 98)], 1); G.curva([(172, 98), (178, 103), (185, 98.5), (192, 103), (198, 98)], 1.2)
G.salvar(OUT)
