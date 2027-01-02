#!/usr/bin/env python3
"""Gera img/jogos/arte/groundhog-cast-gravura.svg: uma marmota (Marmota monax) em pé na beira da toca, de perfil, no estilo das
gravuras de história natural do século XIX: contorno a traço, hachura no lado da sombra, pontilhado e pelo em traços curtos.
As marcas da espécie: corpo atarracado, cabeça chata com focinho claro e curto, orelha pequena e redonda, dentes da frente à
mostra, pelo grisalho com o peito e os braços puxados para o ruivo, patas escuras e cauda curta e peluda. O assunto do jogo está
na sombra, que cai comprida no chão, e na linha: cheia no que já passou, tracejada e com faixa no que vem.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_groundhog.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/groundhog-cast-gravura.svg"
INK, PAPER, OURO = "#14181f", "#fcfaf3", "#f2c14b"
PELO, PELO_L, PELO_D, RUIVO, RUIVO_L, PATA, CLARO = "#8a6a4b", "#cdb391", "#4d3826", "#a85f34", "#cf8d58", "#2f241c", "#efe4cd"
TERRA, TERRA_L, VERDE = "#8a6947", "#b89468", "#8a9a5b"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5101)

# ---------- a série atrás: cheia até hoje, tracejada e com faixa daqui para a frente ----------
X0, X1 = 8, 98
passado = [(X0 + k * 7.5, 92 - k * 1.5 - 17 * math.sin(k * math.pi / 3) + random.uniform(-3, 3)) for k in range(13)]
futuro = [(234 + k * 8, 62 - k * 1.1 - 15 * math.sin((k + .6) * math.pi / 3.2)) for k in range(13)]
faixa = [(x, y - 7 - k * 1.5) for k, (x, y) in enumerate(futuro)], [(x, y + 7 + k * 1.5) for k, (x, y) in enumerate(futuro)]
G.fill(catmull(faixa[0], 6) + catmull(faixa[1], 6)[::-1], OURO, .2)
for lado in faixa: G.curva(lado, .6, OURO, .6, 6)
G.traco(passado, 1.5, PAPER, .85)
for p in passado: G.fill(oval(p, 2, 2, n=14), PAPER)
c = catmull(futuro, 12)
for i in range(0, len(c) - 7, 12): G.traco(c[i:i + 8], 1.9, OURO)

# ---------- chão, monte de terra da toca e a sombra comprida ----------
solo = catmull([(4, 226), (30, 214), (62, 203), (104, 204), (160, 211), (226, 212), (290, 215), (336, 222)], 10) + catmull([(330, 231), (240, 236), (150, 237), (60, 235), (10, 231)], 8)
G.fill(solo, TERRA); G.hachura(solo, 8, 2.1, lambda p: (p[1] - 200) / 36, .45, op=.5); G.pontilhado(solo, 260, lambda p: .7, op=.6); G.pontilhado(solo, 120, lambda p: .7, op=.8, cor=TERRA_L)
G.contorno(solo, 1.1)
som = forma([(150, 214), (190, 209), (230, 210.5), (252, 210), (268, 213), (292, 214), (314, 217.5), (320, 221), (306, 224), (284, 224), (266, 222.5), (238, 226), (196, 225), (156, 222)], 8)      # corpo, braço e cabeça deitados
G.fill(som, INK, .62); G.hachura(som, 4, 1.5, lambda p: 1, .5, op=.7)
toca = forma([(18, 222), (26, 209), (44, 203), (62, 206), (70, 216), (64, 226), (40, 230), (24, 228)], 8)
G.fill(toca, INK); G.contorno(toca, 1.2)
for k in range(34):      # a beira da toca: terra revirada
    a = math.radians(168 + k * 6); x, y = 44 + 28 * math.cos(a), 217 + 14 * math.sin(a)
    s = random.uniform(.5, 1.5); x += random.uniform(-3, 3); y += random.uniform(-3.5, 1.5); t = [(x + 4 * s * math.cos(q) * random.uniform(.7, 1.15), y + 2.8 * s * math.sin(q) * random.uniform(.7, 1.15)) for q in (.3, 1.3, 2.4, 3.4, 4.3, 5.4)]
    G.fill(t, random.choice([TERRA, TERRA, TERRA_L, "#a07b53"])); G.hachura(t, -30, 1.3, luz(t), .5, op=.6); G.contorno(t, .55)

# ---------- cauda curta e peluda ----------
cau = forma([(112, 186), (96, 186), (80, 193), (66, 205), (60, 214), (72, 217), (92, 214), (112, 210)], 8)
G.fill(cau, PELO_D); G.pelo(cau, 220, lambda p: 152, (6, 12), cor=PELO_L, op=.55, w=.5); G.pelo(cau, 200, lambda p: 150, (6, 11), op=.8, w=.55); G.contorno(cau, .7, op=.6)
for p in cau[10:60:2]:
    a = math.radians(random.uniform(140, 176)); G.traco([p, (p[0] + 7 * math.cos(a), p[1] + 7 * math.sin(a))], .6, INK, .85)

# ---------- corpo ----------
cor = forma([(126, 72), (113, 98), (101, 130), (95, 162), (97, 192), (110, 210), (140, 215), (168, 212), (183, 194), (187, 166), (181, 134), (173, 106), (168, 84)], 10)
sh = luz(cor, (-.75, -.55)); G.fill(cor, PELO)
ven = forma([(168, 88), (173, 106), (181, 134), (187, 166), (183, 194), (170, 208), (158, 196), (154, 166), (152, 132), (154, 104)], 8); G.fill(ven, RUIVO)
dir_ = lambda p: 98 + (140 - p[0]) * .28
G.pelo(cor, 520, dir_, (5, 9), cor=PELO_L, op=.75, w=.55, escuro=lambda p: .95 if p[0] < 150 else .25)
G.pelo(cor, 620, dir_, (4, 8), op=.6, w=.45); G.pelo(forma([(150, 100), (160, 104), (160, 196), (148, 190), (146, 130)], 6), 130, lambda p: 92, (6, 10), cor=RUIVO_L, op=.7, w=.55); G.pelo(ven, 150, lambda p: 84, (4, 8), cor=RUIVO_L, op=.8, w=.55)
G.hachura(cor, -38, 2, sh, .6, op=.5); G.hachura(cor, 30, 2.8, sh, .74, op=.35); G.pontilhado(cor, 160, sh)
G.contorno(cor, 1.1)
for p in cor[14:78:2]:      # pelo que passa do contorno das costas
    a = math.radians(dir_(p) + random.uniform(8, 30)); G.traco([p, (p[0] + 5.5 * math.cos(a), p[1] + 5.5 * math.sin(a))], .55, INK, .8)

# ---------- coxa e pé de trás ----------
cox = forma([(118, 168), (138, 158), (160, 168), (168, 190), (160, 208), (136, 214), (114, 208), (108, 188)], 8)
G.fill(cox, PELO); G.pelo(cox, 170, lambda p: 75 + (p[1] - 185) * -.6, (4, 8), cor=PELO_L, op=.7, w=.5); G.pelo(cox, 190, lambda p: 75, (4, 8), op=.6, w=.45); G.hachura(cox, -38, 2, luz(cox, (-.6, -.6)), .58, op=.5); G.curva([(118, 168), (138, 158), (160, 168), (168, 190), (161, 207)], 1)
def pe(x, y):
    f = forma([(x, y), (x + 4, y - 9), (x + 26, y - 10), (x + 42, y - 5), (x + 46, y + 1), (x + 20, y + 3)], 6); G.fill(f, PATA); G.hachura(f, 10, 1.6, lambda p: 1, .5, op=.5, cor=PELO); G.contorno(f, .9)
    for i in range(4):
        a = (x + 31 + i * 5, y - 4 + i * 1.1); G.traco([(a[0] - 6, a[1] - 2), a], .5, PELO_L, .7); G.curva([a, (a[0] + 5, a[1] + 1), (a[0] + 7.5, a[1] + 5.5)], 1.5, CLARO)
pe(134, 215)


# ---------- braços: cotovelo junto do corpo, mãos pendidas na frente do peito ----------
def braco(dx, dy, cor_):
    p = [(144, 110), (150, 102), (160, 106), (166, 120), (174, 131), (194, 133), (194, 144), (178, 150), (160, 145), (148, 130)]; b = forma([(x + dx, y + dy) for x, y in p], 8)
    G.fill(b, cor_); G.pelo(b, 120, lambda p: 82 if p[0] < 164 + dx else 10, (4, 7), cor=RUIVO_L, op=.8, w=.5); G.pelo(b, 90, lambda p: 82 if p[0] < 164 + dx else 10, (3, 6), op=.6, w=.45); G.hachura(b, -38, 1.9, luz(b), .55, op=.5); G.curva([(x + dx, y + dy) for x, y in p[3:6]], 1); G.curva([(x + dx, y + dy) for x, y in p[6:]], 1)      # sem traço no ombro: o braço nasce do pelo
    m = forma([(188 + dx, 133 + dy), (199 + dx, 134 + dy), (206 + dx, 141 + dy), (204 + dx, 149 + dy), (195 + dx, 149 + dy), (188 + dx, 144 + dy)], 6); G.fill(m, PATA); G.contorno(m, .9)
    for i in range(4): x, y = 194 + dx + i * 3.6, 148 + dy - i * 1.5; G.curva([(x, y), (x + 1.5, y + 5), (x - .6, y + 9.5)], 1.35, CLARO)
braco(7, -8, "#7d4526"); braco(0, 0, RUIVO)

# ---------- cabeça chata, focinho curto e claro ----------
cab = forma([(121, 76), (122, 56), (132, 41), (150, 33), (170, 33), (187, 39), (202, 46), (212, 53), (216, 63), (213, 75), (203, 84), (187, 92), (168, 97), (146, 98), (130, 91)], 10)
G.fill(cab, PELO); sc = luz(cab, (-.3, -.95))
topo = forma([(124, 60), (132, 42), (150, 34), (170, 34), (187, 40), (204, 49), (188, 52), (168, 49), (148, 50), (134, 60)], 8); G.fill(topo, PELO_D)
foc = forma([(190, 53), (204, 50), (212, 55), (215, 64), (212, 75), (202, 83), (187, 84), (181, 73), (184, 61)], 8); G.fill(foc, CLARO)
bo = forma([(150, 74), (168, 72), (184, 80), (178, 91), (160, 95), (146, 88)], 8); G.fill(bo, PELO_L, .75)
dc = lambda p: 180 - (p[1] - 62) * 1.1
G.pelo(cab, 260, dc, (3, 6.5), cor=PELO_L, op=.7, w=.5, escuro=lambda p: .25 if dentro(p, topo) else (.05 if dentro(p, foc) else .9)); G.pelo(cab, 330, dc, (3, 6), op=.6, w=.42, escuro=lambda p: .1 if dentro(p, foc) else 1)
G.hachura(cab, -28, 1.9, sc, .62, op=.5); G.pontilhado(foc, 40, lambda p: .8, r=(.4, .7)); G.curva([(121, 78), (122, 56), (132, 41), (150, 33), (170, 33), (187, 39), (202, 46), (212, 53), (216, 63), (213, 75), (203, 84), (187, 92), (172, 97)], 1.1)
nuca = forma([(122, 80), (150, 90), (174, 92), (168, 106), (140, 108), (118, 100)], 6); G.pelo(nuca, 110, lambda p: 105, (6, 10), cor=PELO_L, op=.8, w=.55); G.pelo(nuca, 130, lambda p: 105, (5, 9), op=.7, w=.5)
for p in cab[120:150:2] + cab[0:22:2]:
    a = math.radians(random.uniform(100, 150)); G.traco([p, (p[0] + 4.5 * math.cos(a), p[1] + 4.5 * math.sin(a))], .55, INK, .8)
ore = forma([(135, 54), (133, 43), (139, 35), (148, 36), (151, 45), (147, 54)], 8); G.fill(ore, PELO); G.hachura(ore, 60, 1.4, luz(ore), .3, op=.6); G.contorno(ore, 1); G.curva([(139, 51), (138, 43), (143, 40), (147, 46)], .8); G.pelo(ore, 26, lambda p: 250, (2, 4), cor=PELO_L, op=.9, w=.5)
ox, oy = 177, 55
G.fill(oval((ox, oy), 6.4, 5.4, 12), PELO_L); G.fill(oval((ox, oy), 4.7, 4.5), "#120d0a"); G.contorno(oval((ox, oy), 4.7, 4.5), .9); G.fill(oval((ox - 1.5, oy - 1.7), 1.35, 1.25, n=16), PAPER)
G.curva([(ox - 7.4, oy - .4), (ox - 3, oy - 5.4), (ox + 3.4, oy - 5), (ox + 7, oy + .6)], 1)
nz = forma([(206, 51), (214, 52), (218, 57.5), (215, 63), (208, 61)], 6); G.fill(nz, INK); G.traco([(210, 54), (213.6, 54.6)], .8, PAPER, .8)
G.curva([(214, 63), (211, 70), (202, 73.5), (190, 78)], 1.2)
for x in (203.4, 207.4):      # os dentes da frente
    d = [(x, 71.5), (x + 3.7, 70.3), (x + 3.7, 78.6), (x + .5, 79.4)]; G.fill(d, PAPER); G.contorno(d, .75)
for i, (dy, L) in enumerate(((-7, 30), (-1, 35), (5, 33), (11, 27))): G.curva([(197 + i, 64 + i * 2.2), (197 + i - L * .1 + 16, 62 + i * 2.2 + dy * .6), (197 + L * .86, 63 + dy * 1.7)], .55, PAPER, .9)

# ---------- capim na beira ----------
for x0, y0 in ((84, 234), (118, 236), (212, 236), (236, 235), (326, 229), (12, 229)):
    for _ in range(8):
        a = random.uniform(-16, 16); h_ = random.uniform(7, 15); x = x0 + random.uniform(-7, 7); G.curva([(x, y0), (x + a * .25, y0 - h_ * .6), (x + a * .7, y0 - h_)], .95, VERDE)

G.salvar(OUT)
