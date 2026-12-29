#!/usr/bin/env python3
"""Gera img/jogos/arte/eel-grid-gravura.svg: um poraquê (Electrophorus voltai), o Eel do jogo, nadando sob a água escura
do igapó, no estilo das gravuras de história natural do século XIX: contorno a traço, hachura no lado da sombra, pontilhado.
As marcas da espécie no desenho: corpo cilíndrico e comprido, cabeça larga e achatada, olho pequeno, ventre alaranjado,
nadadeira peitoral curta, sem dorsal, e a nadadeira anal que corre por baixo quase até a ponta da cauda. Atrás, discreto,
o assunto do jogo: a palafita com a janela acesa, a placa solar e o poste da vila.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_eel.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, tubo, catmull, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/eel-grid-gravura.svg"
INK, PAPER = "#0b1719", "#f3eee0"
PELE, PELE_L, PELE_D, VENTRE, VENTRE_D, NAD = "#5a4636", "#b59c80", "#1c130e", "#e0702f", "#8a3411", "#8f6a4c"
MADEIRA, TELHA, AGUA = "#9b7650", "#b4552c", "#7fa3a3"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4301)

# ---------- fundo: palafita, placa solar, poste e linha d'água ----------
def pau(x0, y0, x1, y1, w, cor=MADEIRA):
    p = [(x0 - w, y0), (x0 + w, y0), (x1 + w, y1), (x1 - w, y1)]; G.fill(p, cor); G.hachura(p, 88, 1.7, luz(p), .5, op=.5); G.contorno(p, .7, INK, .85)
G.add('<g transform="translate(56 22.9) scale(.78)">')   # a vila fica menor e mais baixa: o selo "Jogar agora" do pôster passa por cima
for x in (222, 244, 268, 290): pau(x, 58, x, 104, 2)
p = [(216, 30), (297, 30), (297, 59), (216, 59)]; G.fill(p, "#c9b793"); G.hachura(p, 90, 5, lambda q: 1, .5, op=.4); G.hachura(p, -35, 2.4, luz(p), .55, op=.4); G.contorno(p, .9)
p = [(207, 33), (228, 8), (286, 8), (307, 33)]; G.fill(p, TELHA); G.hachura(p, 0, 4, lambda q: 1, .5, op=.45); G.hachura(p, -50, 2.2, luz(p), .55, op=.4); G.contorno(p, 1)
p = [(236, 13), (270, 13), (275, 27), (233, 27)]; G.fill(p, "#23404a"); G.contorno(p, .8)
for k in range(1, 4): G.traco([(236 + 8.5 * k, 13), (233 + 10.5 * k, 27)], .5, PAPER, .7)
G.traco([(234.5, 20), (272.5, 20)], .5, PAPER, .7)
for x, c in ((228, "#f5c13a"), (270, "#f5c13a")):
    p = [(x, 38), (x + 15, 38), (x + 15, 51), (x, 51)]; G.fill(p, c); G.contorno(p, .8); G.traco([(x + 7.5, 38), (x + 7.5, 51)], .6)
p = [(249, 38), (263, 38), (263, 59), (249, 59)]; G.fill(p, "#4a3524"); G.contorno(p, .8)
p = [(210, 59), (303, 59), (303, 64), (210, 64)]; G.fill(p, MADEIRA); G.hachura(p, 0, 1.6, luz(p), .4, op=.5); G.contorno(p, .8)
pau(120, 4, 121, 104, 2.2); pau(104, 13, 136, 13, 0); p = [(102, 12), (139, 12), (139, 15.5), (102, 15.5)]; G.fill(p, MADEIRA); G.contorno(p, .7)
for x in (106, 134): G.fill(oval((x, 10), 2, 2.6), PAPER); G.contorno(oval((x, 10), 2, 2.6), .6)
G.curva([(134, 9), (172, 23), (216, 32)], .8, PAPER, .8); G.curva([(106, 9), (32, 40), (-39, 41)], .8, PAPER, .8)
pau(-46, 36, -46, 104, 1.5); p = [(-58, 42), (-34, 42), (-34, 44.6), (-58, 44.6)]; G.fill(p, MADEIRA); G.contorno(p, .6)   # poste mais longe: o fio não pode começar do nada
for x in (-55, -38): G.fill(oval((x, 40.4), 1.5, 2), PAPER); G.contorno(oval((x, 40.4), 1.5, 2), .5)
G.add('</g>')
for _ in range(80):
    y = random.choice((101, 104, 107, 111, 116)) + random.uniform(-1, 1); x = random.uniform(2, 318); G.traco([(x, y), (x + random.uniform(8, 26), y + random.uniform(-.4, .4))], random.uniform(.5, 1), AGUA, random.uniform(.4, .9))
for x, h in ((234, 12), (267, 12)):
    for k in range(4): G.traco([(x - 1 + k, 107 + k * 4), (x + 15 - k * 2, 107 + k * 4)], 1.1, "#f5c13a", .7 - k * .14)

# ---------- corpo: da cauda (direita) à cabeça (esquerda) ----------
esp = [(326, 146), (306, 134), (282, 133), (258, 146), (236, 170), (208, 192), (174, 200), (142, 190), (116, 168), (92, 151), (62, 146)]
larg = [.3, 4.8, 9.5, 12.5, 15, 17, 18.5, 19.5, 20, 20, 19]
corpo, eixo, la, lb = tubo(esp, larg, 9)
baixo = la if sum(p[1] for p in la) > sum(p[1] for p in lb) else lb; cima = lb if baixo is la else la
N = len(eixo)
# nadadeira anal: franja ondulada por baixo, da barriga à cauda
ini, fim = 0, int(N * .80); fr = []
for i in range(ini, fim):
    (x, y), (bx, by) = eixo[i], baixo[i]; d = math.hypot(bx - x, by - y) or 1; t = (i - ini) / (fim - ini); k = min(1, .06 + t * 5, (1 - t) * 6) * (4 + 8.5 * math.sin(math.pi * min(1, t * 1.02)) ** .7) * (1 + .13 * math.sin(i * .9))
    fr.append((bx + (bx - x) / d * k, by + (by - y) / d * k))
nad = [baixo[i] for i in range(ini, fim)] + fr[::-1]; G.fill(nad, NAD); G.contorno(nad, .9)
for i in range(ini, fim):
    a, b = baixo[i], fr[i - ini]; G.traco([a, (a[0] + (b[0] - a[0]) * .92 + .8, a[1] + (b[1] - a[1]) * .92)], .5, INK, .6)
G.fill(corpo, PELE)
# ventre laranja: faixa de baixo, mais larga na garganta
q0 = int(N * .30); mis = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
ven = [baixo[i] for i in range(q0, N)] + [mis(eixo[i], baixo[i], 1 - .62 * min(1, (i - q0) / (N * .45))) for i in range(N - 1, q0 - 1, -1)]
G.fill(ven, VENTRE)
def sombra(q):
    i = min(range(0, N, 2), key=lambda j: (eixo[j][0] - q[0]) ** 2 + (eixo[j][1] - q[1]) ** 2); (x, y), (bx, by) = eixo[i], baixo[i]; d = math.hypot(bx - x, by - y) or 1
    return max(0, min(1, .5 + .5 * ((q[0] - x) * (bx - x) + (q[1] - y) * (by - y)) / d / d))
G.hachura(corpo, -52, 2.1, sombra, .56, op=.55); G.hachura(corpo, 14, 2.9, sombra, .8, op=.45, w=.45)
G.pontilhado(corpo, 620, lambda q: .15 + .7 * sombra(q) ** 1.5, op=.6); G.pontilhado(corpo, 300, lambda q: max(0, .75 - sombra(q)) ** 1.2, (.35, .85), .8, PELE_L)
# anéis de músculo, em arco sobre o dorso, e a linha lateral
for i in range(6, N - 14, 4):
    a, m, b = cima[i], eixo[i], baixo[i]; j = max(0, i - 2); G.curva([a, (mis(a, eixo[j], .55)), mis(eixo[j], b, .1)], .55, PELE_D, .6, 5)
G.traco([mis(eixo[i], cima[i], .12) for i in range(8, N - 8)], .7, PELE_L, .7)
G.traco([mis(eixo[i], cima[i], .74) for i in range(4, N - 4)], 1.3, PELE_L, .55)
G.contorno(corpo, 1.5); G.traco(cima, .7, "#d9c6a8", .55)

# ---------- cabeça larga e achatada ----------
cab = forma([(98, 133), (84, 128), (66, 127), (46, 130), (29, 137), (19, 146), (17, 153), (23, 160), (38, 167), (58, 171), (78, 172), (92, 173), (100, 160), (102, 146)], 9)
G.fill(cab, PELE); garg = forma([(19, 154), (34, 157), (54, 158), (72, 157), (90, 160), (99, 163), (93, 173), (76, 172), (56, 171), (36, 167), (23, 160)], 8); G.fill(garg, VENTRE)
sc = luz(cab, (-.25, -.95)); G.hachura(cab, -52, 2, sc, .6, op=.5); G.pontilhado(cab, 230, lambda q: .2 + .6 * sc(q), op=.6); G.pontilhado(cab, 110, lambda q: max(0, .7 - sc(q)), (.4, .9), .85, PELE_L)
_k = min(range(len(cab)), key=lambda i: abs(cab[i][0] - 88) + (cab[i][1] > 140) * 999); _r = cab[_k:] + cab[:_k]; _f = next(i for i, q in enumerate(_r) if q[0] >= 88 and i > 9)
_b = [q for q in baixo[::-1] if q[0] > _r[_f - 1][0] + 5 and q[1] > _r[_f - 1][1] - 1]; G.curva(_r[_f - 9:_f:3] + _b[:7:3], 1.5); G.traco(_r[:_f], 1.5)
_d = [q for q in cima[::-1] if 84 < q[0] < 170 and q[1] < 190]
for i in range(0, len(_d) - 2, 2): G.traco(_d[i:i + 3], max(.7, 1.6 - i * .05), INK)   # sem risco atrás da cabeça: ela continua no dorso
G.curva([(24, 141), (42, 132), (66, 129.5), (90, 130.5)], .9, "#d9c6a8", .7)
G.curva([(18, 153), (28, 155.5), (42, 155), (54, 151.5)], 1.5); G.curva([(54, 151.5), (57, 154), (56, 157)], .8)
for k in range(3): G.curva([(30 + k * 7, 160 + k), (42 + k * 7, 161.5 + k), (54 + k * 7, 161 + k)], .5, VENTRE_D, .8)
G.fill(oval((43, 142), 4.4, 4), PELE_D); G.fill(oval((43, 142), 3.3, 3), "#e8c25a"); G.fill(oval((42.7, 142), 1.7, 1.8), "#000"); G.add(f'<circle cx="41.9" cy="141" r=".8" fill="{PAPER}"/>'); G.contorno(oval((43, 142), 4.4, 4), .7)
G.fill(oval((24, 146), 1.3, .9), PELE_D)
for a in ((33, 135), (52, 134), (60, 142), (55, 146), (68, 135), (72, 144), (80, 137), (66, 150), (30, 149)): G.fill(oval(a, .9, .9), PAPER, .85)   # poros sensores
# abertura da guelra e nadadeira peitoral
G.curva([(92, 143), (97, 152), (95, 163)], 1.4)
pt = forma([(97, 156), (107, 151), (118, 154), (124, 163), (120, 172), (109, 173), (99, 166)], 8); G.fill(pt, NAD)
for a in (-22, -6, 10, 26, 42): r = math.radians(a); G.traco([(99, 160), (99 + math.cos(r) * 20, 160 + math.sin(r) * 17)], .55, INK, .7)
G.hachura(pt, -50, 2.2, luz(pt), .6, op=.4); G.contorno(pt, 1.1)

# ---------- fundo do igapó: folhas afundadas, bolhas e ondas ----------
G.chao(6, 330, 226, 34, AGUA, .4)
for x, y, l, a in ((28, 224, 24, -12), (62, 230, 20, 160), (246, 226, 26, 10), (292, 222, 22, 172), (316, 230, 18, -20)): folha(G, (x, y), l, a, "#6f7c46", INK)
for x, y, r in ((14, 130, 2.4), (9, 120, 1.7), (17, 113, 1.2)): G.contorno(oval((x, y), r, r), .8, AGUA)
G.salvar(OUT)
