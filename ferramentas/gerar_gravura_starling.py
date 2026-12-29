#!/usr/bin/env python3
"""Gera img/jogos/arte/starling-vec-gravura.svg: um estorninho-comum (Sturnus vulgaris) na plumagem de inverno, pousado num
galho, no estilo das gravuras de história natural do século XIX: contorno a traço, penas em fileiras, hachura no lado da
sombra e pontilhado. As marcas da espécie: corpo compacto, bico comprido e pontudo, cauda curta, asa triangular, pintas
claras em ponta de lança e reflexo verde e roxo. Atrás, a revoada ao anoitecer e o assunto do jogo: uma ave de consulta,
em vermelho, ligada às suas vizinhas mais próximas. Desenho original, feito por código.
Uso: python3 ferramentas/gerar_gravura_starling.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/starling-vec-gravura.svg"
INK, PAPER, VERM = "#0d0c0d", "#f4efe2", "#d8412f"
PENA, VERDE, ROXO, ASA, BORDA, PINTA = "#34363c", "#3f7d6b", "#7a5a94", "#2a2422", "#b98f5e", "#efe3c6"
GALHO, GALHO_D, FOLHA = "#8a6a48", "#3a2817", "#6f7c46"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4401)

# ---------- a revoada: uma faixa que mergulha atrás da ave; o alto direito fica livre para o selo do pôster ----------
def avezinha(x, y, t, a, cor, op=1):
    r = math.radians(a); c, s = math.cos(r) * t, math.sin(r) * t
    e = random.uniform(.75, 1.15)   # abertura das asas
    p = [(1.15, 0), (.7, -.2), (.35, -.24), (.1, -.75 * e), (-.55, -1.35 * e), (-.35, -.6 * e), (-.35, -.2), (-1, -.3), (-.86, 0), (-1, .3), (-.35, .2), (-.2, .5 * e), (-.3, 1.05 * e), (.2, .6 * e), (.38, .22), (.7, .18)]
    G.fill([(x + u * c - v * s, y + u * s + v * c) for u, v in p], cor, op)
def faixa(t):   # t de 0 a 1, da esquerda para a direita
    x = 4 + 332 * t; return x, 44 + 34 * math.sin(t * 5.2 - .5) + 52 * t ** 2
QX, QY = 276, 132
for _ in range(330):
    t = random.random(); x, y = faixa(t); L = 9 + 13 * math.sin(math.pi * t) ** 2 + 8 * t
    y += random.gauss(0, L); d = abs(y - faixa(t)[1]) / L
    if y < 8 or y > 178 or (x > 236 and y < 62) or math.hypot(x - QX, y - QY) < 54: continue
    avezinha(x, y, random.uniform(3.2, 6.4), 180 + random.uniform(-28, 28), PAPER, round(max(.28, .85 - .28 * d), 2))
viz = [(QX + D * math.cos(math.radians(a)), QY + D * math.sin(math.radians(a))) for a, D in ((-160, 39), (-114, 35), (-66, 39), (-18, 38), (36, 37), (98, 34))]
for x, y in viz: G.traco([(QX + (x - QX) * .4, QY + (y - QY) * .4), (QX + (x - QX) * .74, QY + (y - QY) * .74)], 1, VERM, .95)
for i, (x, y) in enumerate(viz): avezinha(x, y, 8.4, 175 + i * 9, VERM)
avezinha(QX, QY, 14, 186, VERM)

# ---------- o galho ----------
def galho(eixo, larg):
    e = catmull(eixo, 12); n = len(e); a, b = [], []
    for i, (x, y) in enumerate(e):
        q = e[min(i + 1, n - 1)]; p = e[max(i - 1, 0)]; dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy) or 1
        k = i / (n - 1) * (len(larg) - 1); j = min(int(k), len(larg) - 2); w = larg[j] + (larg[j + 1] - larg[j]) * (k - j) + math.sin(i * .9) * .35
        a.append((x - dy / d * w, y + dx / d * w)); b.append((x + dy / d * w, y - dx / d * w))
    pol = a + b[::-1]; G.fill(pol, GALHO); G.hachura(pol, 4, 1.9, lambda q: 1, .5, op=.4, cor=GALHO_D); G.hachura(pol, -55, 2.1, luz(pol, (-.1, -1)), .55, op=.6); G.contorno(pol, 1.1)
galho([(236, 208), (254, 200), (272, 188)], [3.4, 2.4, 1])
galho([(100, 212), (82, 200), (70, 182)], [3, 2.2, .9])
galho([(54, 221), (84, 215), (130, 211), (200, 212), (262, 205), (334, 192)], [2.4, 5.6, 6.6, 6, 4.6, 1.6])
G.curva([(116, 209), (124, 213), (136, 212)], .8, GALHO_D, .9); G.contorno(oval((226, 211), 4.4, 2.6, -6), .8, GALHO_D)
for x, y, l, a in ((272, 188, 19, -28), (260, 196, 16, -120), (70, 182, 19, -112), (74, 189, 17, -30), (334, 192, 1, 0), (306, 197, 19, 34), (108, 217, 17, 118)):
    if l > 5: folha(G, (x, y), l, a, FOLHA, INK)

# ---------- a cauda, atrás de tudo: curta e reta ----------
cauda = forma([(176, 168), (190, 160), (226, 212), (229, 226), (220, 230), (209, 226), (186, 192)], 6)
G.fill(cauda, ASA); G.hachura(cauda, -30, 1.8, luz(cauda), .5, op=.5)
for k in range(5): G.curva([(182 + k * 2.4, 172 - k * 1.2), (200 + k * 3, 198 - k * 2), (211 + k * 3.6, 226 + (1.5 if k in (1, 2) else 0) - k * 1.6)], .8, BORDA, .85)
G.contorno(cauda, 1.2)

# ---------- pernas e pés no galho ----------
def perna(x0, y0, x1, y1):
    for w, c in ((4.2, INK), (2.9, "#b5654a")): G.traco([(x0, y0), (x1, y1)], w, c)
    for k in range(5): t = .15 + k * .17; G.traco([(x0 + (x1 - x0) * t - 1.3, y0 + (y1 - y0) * t), (x0 + (x1 - x0) * t + 1.3, y0 + (y1 - y0) * t + .5)], .45, INK, .8)
    for dx, dy in ((-13, 3), (-9, 7), (-2, 8.5), (10, 5)):
        p = [(x1, y1), (x1 + dx * .55, y1 - 1.6 + dy * .2), (x1 + dx, y1 + dy)]
        for w, c in ((3.5, INK), (2.3, "#b5654a")): G.curva(p, w, c)
        G.curva([(x1 + dx, y1 + dy), (x1 + dx * 1.14, y1 + dy + 1.2), (x1 + dx * 1.16, y1 + dy + 3)], 1.1)
perna(146, 170, 140, 204); perna(164, 174, 163, 205)

# ---------- corpo ----------
corpo = forma([(116, 52), (133, 46), (150, 53), (160, 70), (176, 92), (192, 122), (198, 152), (190, 176), (170, 184), (146, 180), (122, 164), (106, 140), (100, 114), (103, 92), (104, 74), (107, 60)], 10)
G.fill(corpo, PENA)
def reflexo(c, rx, ry, rot, cor, dentro_de, op):   # brilho furta-cor: camadas que somem para fora, sempre dentro da forma
    for k in range(7):
        e = [q for q in oval(c, rx * (1 - k * .11), ry * (1 - k * .11), rot, 90) if dentro(q, dentro_de)]
        if len(e) > 8: G.fill(e, cor, op)
reflexo((126, 96), 32, 26, 20, ROXO, corpo, .13); reflexo((130, 148), 32, 34, -20, VERDE, corpo, .13); reflexo((134, 60), 20, 12, 10, VERDE, corpo, .07)
sc = luz(corpo, (-.8, -.45))
G.hachura(corpo, 62, 2, sc, .56, op=.6); G.hachura(corpo, 12, 2.6, sc, .72, op=.5)
G.pelo(corpo, 520, lambda p: 78 + (p[0] - 130) * .35 - max(0, 80 - p[1]) * .8, (3, 6.5), w=.5, op=.6)
G.pelo(corpo, 200, lambda p: 78 + (p[0] - 130) * .35, (2.5, 5), lambda p: max(0, .8 - sc(p)), w=.5, op=.8, cor="#9fc9bd")
# penas da garganta, compridas e pontudas
for k in range(26):
    x, y = random.uniform(106, 140), random.uniform(84, 122)
    if dentro((x, y), corpo) and dentro((x, y + 11), corpo): G.traco([(x, y), (x - 1.5, y + 11)], .7, INK, .8); G.traco([(x + 1, y + .5), (x - .9, y + 9)], .5, "#c9b6dc", .7)
# pintas em ponta de lança, menores na cabeça e maiores no ventre
vistas = []
for _ in range(1600):
    x, y = random.uniform(100, 196), random.uniform(60, 180); t = max(0, min(1, (y - 60) / 110)); m = 4.6 + 5.6 * t
    if not (dentro((x - 2.5, y), corpo) and dentro((x + 2.5, y), corpo) and dentro((x, y + 4), corpo) and dentro((x, y - 3), corpo)) or any(math.hypot(x - a, y - b) < m for a, b in vistas) or math.hypot(x - 119, y - 64) < 8: continue
    vistas.append((x, y)); e = .75 + 1.15 * t; a = math.radians(-12 + (x - 130) * -.3); c, s = math.cos(a), math.sin(a)
    G.fill([(x + (u * c - v * s) * e, y + (u * s + v * c) * e) for u, v in ((0, -2.4), (1.5, .7), (.8, 1.7), (0, 1.1), (-.8, 1.7), (-1.5, .7))], PINTA, .95)
G.contorno(corpo, 1.6)

# ---------- asa triangular, fechada ----------
asa = forma([(143, 96), (158, 88), (176, 100), (192, 128), (203, 162), (212, 200), (207, 206), (192, 192), (172, 172), (152, 146), (142, 118)], 9)
G.fill(asa, ASA); reflexo((160, 110), 18, 20, -30, VERDE, asa, .12)
sa = luz(asa, (-.8, -.4)); G.hachura(asa, 58, 1.9, sa, .55, op=.55)
for f in range(4):   # coberteiras em fileiras, com a ponta clara
    for k in range(5 + f):
        x, y = 151 + k * 5.6 + f * 1.6, 104 + f * 9.5 + k * 3.4 - max(0, k - 2) * .6
        if dentro((x + 2, y + 5), asa) and dentro((x - 3, y), asa): G.curva([(x - 3, y), (x - 1, y + 5.5), (x + 2.2, y + 6.4), (x + 4.4, y + 2)], .8, BORDA, .95); G.fill(oval((x + .6, y + 5.2), 1.1, .9), PINTA)
for k in range(8):   # rêmiges: cada uma com a borda parda e a haste
    a, b, c = (156 + k * 4.2, 146 - k * 4), (178 + k * 3.2, 168 - k * 3.2), (194 + k * 2.2, 190 - k * 1.2 + k * .5)
    G.curva([a, b, (c[0] + 5, c[1] + 7) if k < 4 else c], 1.1, BORDA, .95); G.curva([(a[0] + 2.2, a[1] - .8), (b[0] + 1.8, b[1] - 1), c], .5, INK, .9)
G.contorno(asa, 1.5); G.traco(asa[2:24], .8, "#9fc9bd", .5)

# ---------- cabeça: olho, brida e bico comprido e pontudo ----------
G.fill(forma([(104, 62), (112, 60), (117, 64), (112, 69), (104, 69)], 6), INK, .75)
sup = [(107, 58), (96, 60), (82, 65), (70, 70.5), (88, 69.5), (106, 67.5)]; inf = [(106, 67.5), (88, 69.8), (72, 71.6), (86, 74), (105, 74.5)]
for p, cor in ((sup, "#d9a93c"), (inf, "#b98528")): G.fill(p, cor); G.contorno(p, 1)
G.hachura(sup, -20, 1.6, luz(sup, (0, -1)), .6, op=.5); G.curva([(103, 60.5), (92, 63), (80, 67)], .7, "#f6dc92", .9); G.fill(oval((100, 63), 1.7, .8, -14), INK)
G.fill(oval((119, 63), 5, 4.8), INK); G.contorno(oval((119, 63), 5, 4.8), .8, "#a89a86"); G.fill(oval((119, 63), 3.6, 3.5), "#4a2c1a"); G.fill(oval((119, 63), 2.2, 2.2), "#000"); G.add(f'<circle cx="117.7" cy="61.6" r="1.1" fill="{PAPER}"/>')
G.salvar(OUT)
