#!/usr/bin/env python3
"""Gera img/jogos/arte/bear-price-gravura.svg: um urso-de-óculos (Tremarctos ornatus), o Gabriel do jogo, sentado de
frente entre bromélias, no estilo das gravuras de história natural do século XIX: contorno a traço, pelo em traços curtos,
hachura no lado da sombra e pontilhado. As marcas da espécie: pelo quase preto, focinho curto e claro, orelhas pequenas e
redondas, os "óculos" creme que não fecham em volta dos olhos e descem até a garganta e o peito, corpo atarracado e garras
longas. Atrás, discreto, o assunto do jogo: um biscoito partido em custo, imposto e sobra, e uma etiqueta de preço.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_bear.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/bear-price-gravura.svg"
INK, PAPER, OURO = "#1d0f0a", "#fff6e6", "#f2bd4b"
PELO, PELO_L, PELO_D, CREME, NARIZ, FOLHA = "#4a3024", "#8a6248", "#24140d", "#f0dfbd", "#171010", "#5f9079"
G = Gravura((0, 0, 340, 250), INK, PAPER, seed=4107)

# ---------- fundo: o biscoito do preço em três pedaços e a etiqueta ----------
def setor(cx, cy, r, a0, a1, afasta):
    m = math.radians((a0 + a1) / 2); cx += math.cos(m) * afasta; cy += math.sin(m) * afasta; n = max(3, int((a1 - a0) / 6))
    return [(cx, cy)] + [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r * (1 + .025 * math.sin(i * 2.6)), cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r) for i in range(n + 1)]
G.add('<g>')
for a0, a1, cor in ((-90, 126, "#d99a5e"), (126, 142, "#f2bd4b"), (142, 270, "#bfe3cf")):
    s = setor(58, 62, 38, a0, a1, 3.5); G.fill(s, cor, .75); G.hachura(s, -30, 3, luz(s), .5, op=.45, cor=INK); G.contorno(s, 1, PAPER, .9)
et = [(262, 56), (276, 42), (322, 42), (322, 98), (262, 98)]
G.fill(et, PAPER, .9); G.contorno(et, 1.1, INK, .8); G.add(f'<circle cx="276" cy="54" r="3.2" fill="none" stroke="{INK}" stroke-width="1"/>')
G.curva([(276, 54), (266, 44), (268, 32), (278, 33), (280, 44), (276, 54)], .9, OURO, .9)
G.add(f'<text x="292" y="84" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="26" fill="#a92e3b">R$</text></g>')

# ---------- chão e bromélias ----------
G.chao(30, 310, 236, 60, PAPER, .5)
for bx, by, k in ((46, 236, 1), (300, 238, .95)):
    for a in (-168, -12, -150, -30, -132, -48, -112, -68, -90):
        folha(G, (bx, by), 56 * k * random.uniform(.85, 1.05), a, FOLHA if a % 4 else "#7fae95", INK, .085)
    for j in range(5): folha(G, (bx, by - 24 * k), 20 * k, -150 + j * 30, "#c94453", INK, .16)

def pelagem(pol, n, d, cor=PELO, comp=(3.5, 7), w=1.2, fonte=(-.55, -.8)):
    sh = luz(pol, fonte); G.fill(pol, cor); G.pelo(pol, n, d, comp, op=.6, w=.5, cor=PELO_L); G.pelo(pol, n, d, comp, sh, op=.75, w=.5, cor=PELO_D)
    G.hachura(pol, -35, 2.1, sh, .6, op=.45); G.contorno(pol, w); return sh

# ---------- corpo sentado, com as pernas para a frente ----------
corpo = forma([(170, 96), (206, 104), (232, 134), (243, 176), (238, 214), (212, 236), (170, 240), (128, 236), (102, 214), (97, 176), (108, 134), (134, 104)], 8)
pelagem(corpo, 900, lambda p: 90 + (p[0] - 170) * .35)
for s in (-1, 1):
    coxa = forma([(170 + s * x, y) for x, y in ((44, 184), (70, 180), (88, 196), (92, 220), (78, 238), (46, 240), (34, 222), (34, 200))], 8)
    pelagem(coxa, 260, lambda p, s=s: 90 - s * 35)
    sola = oval((170 + s * 66, 222), 17, 19, s * 14); G.fill(sola, "#6b4a3a"); G.hachura(sola, -35, 2, luz(sola), .5, op=.5); G.contorno(sola, 1)
    alm = oval((170 + s * 66, 229), 10.5, 7.5, s * 10); G.fill(alm, "#2f1c15"); G.contorno(alm, .7)
    for k in range(5):
        a = math.radians(-90 + (k - 2) * 25 + s * 14); x, y = 170 + s * 66 + math.cos(a) * 13.5, 223 + math.sin(a) * 14
        G.fill(oval((x, y), 3, 3.4), "#2f1c15"); G.traco([(x + math.cos(a) * 4, y + math.sin(a) * 4), (x + math.cos(a) * 10, y + math.sin(a) * 10)], 1.7, CREME)

# ---------- babador creme: desce da garganta ao peito ----------
peito = forma([(150, 116), (170, 122), (190, 116), (196, 134), (186, 152), (177, 170), (170, 180), (165, 166), (155, 152), (145, 134)], 8)
G.fill(peito, CREME); G.pelo(peito, 170, lambda p: 90, (3, 6), op=.7, w=.45, cor="#a98558"); G.pelo(peito, 60, lambda p: 90, (3, 6), luz(peito), op=.5, w=.45)

# ---------- braços pousados na barriga ----------
for s in (-1, 1):
    br = forma([(170 + s * x, y) for x, y in ((52, 116), (68, 132), (72, 162), (58, 186), (34, 200), (16, 200), (14, 186), (32, 176), (42, 158), (40, 134))], 8)
    pelagem(br, 260, lambda p, s=s: 90 + s * 22)
    # pata da frente: dorso, cinco dedos de pelo e uma garra curva saindo de cada dedo
    for k in range(5):
        x, y = 170 + s * (15.5 + k * 5.4), (200.5, 203, 203.6, 202.4, 199)[k]
        gar = [(x - 1.9, y + 2.5), (x + 1.9, y + 2.5), (x + 1.3 - s * .8, y + 7), (x - s * 2.6, y + 11), (x - 1.3 - s * .4, y + 6.5)]
        G.fill(gar, CREME); G.contorno(gar, .55)
    for k in range(5):
        x, y = 170 + s * (15.5 + k * 5.4), (200.5, 203, 203.6, 202.4, 199)[k]
        ded = oval((x, y - 1), 3.3, 5); G.fill(ded, PELO); G.pelo(ded, 9, lambda p: 90, (2, 3.5), op=.7, w=.45, cor=PELO_L); G.contorno(ded, .8)
    dorso = forma([(170 + s * x, y) for x, y in ((12, 188), (24, 183), (38, 183), (43, 192), (39, 199), (26, 202), (14, 200))], 7)
    G.fill(dorso, PELO); G.pelo(dorso, 90, lambda p, s=s: 90 + s * 12, (3, 5.5), op=.65, w=.5, cor=PELO_L); G.pelo(dorso, 40, lambda p, s=s: 90 + s * 12, (3, 5), luz(dorso), op=.7, w=.5, cor=PELO_D)

# ---------- cabeça larga, orelhas pequenas ----------
for s in (-1, 1):
    o = oval((170 + s * 39, 36), 13, 13); pelagem(o, 70, lambda p, s=s: -90 + s * 20, comp=(2, 4)); i = oval((170 + s * 38, 39), 7, 7.5); G.fill(i, "#2b1811"); G.pelo(i, 24, lambda p: -90, (2, 4), op=.6, cor=PELO_L)
cab = forma([(170, 27), (192, 29), (209, 43), (217, 62), (226, 84), (217, 91), (218, 101), (206, 105), (198, 115), (170, 122), (142, 115), (134, 105), (122, 101), (123, 91), (114, 84), (123, 62), (131, 43), (148, 29)], 8)
pelagem(cab, 620, lambda p: math.degrees(math.atan2(p[1] - 78, p[0] - 170)), comp=(3, 6), w=.95)
# óculos: arcos creme abertos para dentro, que descem pela bochecha até a garganta
for s in (-1, 1):
    oc = forma([(170 + s * x, y) for x, y in ((9, 46), (20, 40), (33, 44), (41, 56), (42, 74), (36, 92), (24, 106), (14, 112), (18, 98), (29, 86), (33, 72), (31, 59), (24, 51), (15, 52), (8, 60))], 7)
    G.fill(oc, CREME); G.pelo(oc, 90, lambda p, s=s: math.degrees(math.atan2(p[1] - 70, p[0] - 170 - s * 18)), (2, 4.5), op=.7, w=.42, cor="#a98558")
foc = forma([(170, 68), (184, 72), (192, 86), (188, 101), (170, 109), (152, 101), (148, 86), (156, 72)], 8)
G.fill(foc, "#dcc096"); G.pelo(foc, 130, lambda p: math.degrees(math.atan2(p[1] - 78, p[0] - 170)), (2, 4), op=.6, w=.42, cor="#94704a"); G.hachura(foc, -35, 2, luz(foc), .62, op=.4); G.contorno(foc, .7, INK, .5)
for s in (-1, 1):
    e = oval((170 + s * 20, 65), 5.4, 5.8); G.fill(e, INK); G.add(f'<circle cx="{168.4 + s * 20}" cy="63" r="1.7" fill="{PAPER}"/>'); G.curva([(170 + s * 13, 60), (170 + s * 20, 57), (170 + s * 27, 61)], .9, INK, .9)
nariz = forma([(158, 78), (170, 75), (182, 78), (180, 87), (170, 92), (160, 87)], 7); G.fill(nariz, NARIZ); G.contorno(nariz, .8); G.curva([(163, 79.5), (170, 78), (176, 79.5)], .9, PAPER, .55)
for s in (-1, 1): G.add(f'<ellipse cx="{170 + s * 5}" cy="85" rx="2.2" ry="1.5" fill="#000"/>')
G.traco([(170, 92), (170, 98)], 1, INK); G.curva([(156, 98), (163, 103), (170, 98), (177, 103), (184, 98)], 1.1, INK)
G.salvar(OUT)
