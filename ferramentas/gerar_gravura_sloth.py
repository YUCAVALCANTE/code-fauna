#!/usr/bin/env python3
"""Gera img/jogos/arte/sloth-invest-gravura.svg: uma preguiça-de-coleira (Bradypus torquatus), a Sloth do jogo, pendurada num
galho de embaúba, no estilo das gravuras de história natural do século XIX: contorno a traço, pelo em traços compridos, hachura
no lado da sombra e pontilhado. As marcas da espécie: juba preta comprida que sai da nuca e cai pelos ombros, rosto claro com a
faixa escura dos olhos, focinho curto e preto, pelo grosso que cai para as costas e três garras longas em cada mão e pé.
Atrás, discreto, o assunto do jogo: a curva dos juros compostos, com uma folha maior a cada ano.
Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_sloth.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, folha, tubo, dentro, catmull

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/sloth-invest-gravura.svg"
INK, PAPER, OURO = "#1a120b", "#fffaf0", "#f0b95a"
PELO, PELO_L, PELO_D, JUBA, ROSTO, GARRA = "#b3946a", "#ead3a6", "#5a4128", "#2a1f18", "#e6cd9e", "#f0dfbd"
CASCA, CASCA_D, FOLHA, FOLHA_L = "#a3876a", "#48341f", "#7d9f5c", "#a7c07c"
G = Gravura((0, 0, 340, 250), INK, PAPER, seed=4611)

# ---------- fundo: a curva dos juros compostos; a cada ano, uma folha maior ----------
def curva(t): return 84 + 240 * t, 232 - 9 * (math.exp(2.72 * t) - 1)
G.traco([(78, 236), (332, 236)], 1.1, PAPER, .55)
pts = [curva(i / 60) for i in range(61)]
G.traco(pts, 1.8, OURO, .9)
for i in range(11):
    x, y = curva(i / 10)
    G.traco([(x, 233), (x, 239)], .9, PAPER, .6)
    if i: G.g.append(f'<path d="M{x:.1f},{y + 3:.1f}V233" stroke="{PAPER}" stroke-width=".7" stroke-dasharray="1.5 3" opacity=".5"/>')
    if i not in (4, 5, 6, 7): folha(G, (x, y), 7 + 2.1 * i, -118 + i * 2, OURO if i == 10 else FOLHA_L, INK, .24)

# ---------- pelagem: traços compridos, claros na luz e escuros na sombra ----------
def pelagem(pol, n, d, cor=PELO, comp=(6, 13), w=1.2, fonte=(-.45, -.85), cl=PELO_L, es=PELO_D):
    sh = luz(pol, fonte); G.fill(pol, cor)
    G.pelo(pol, n, d, comp, lambda p: 1.1 - sh(p), op=.75, w=.75, cor=cl); G.pelo(pol, n, d, comp, sh, op=.7, w=.7, cor=es)
    G.hachura(pol, -35, 2.4, sh, .66, op=.4)
    if w: G.contorno(pol, w)
    return sh
def membro(esp, larg, n):
    pol, eixo, a, b = tubo(esp, larg, 8)
    def d(p):   # o pelo acompanha o membro, da garra para o corpo
        k = min(range(len(eixo) - 1), key=lambda i: (eixo[i][0] - p[0]) ** 2 + (eixo[i][1] - p[1]) ** 2)
        return math.degrees(math.atan2(eixo[k + 1][1] - eixo[k][1], eixo[k + 1][0] - eixo[k][0])) + (8 if p[0] > eixo[k][0] else -8)
    pelagem(pol, n, d, w=0)
    k = int(len(a) * .7); G.traco(a[:k], 1.2); G.traco(b[:k], 1.2)   # o contorno some no corpo, sem tampa
    for lado in (a, b):
        for x, y in lado[k - 2::2]:
            for _ in range(3):
                g = math.radians(d((x, y)) + random.uniform(-16, 16)); L = random.uniform(5, 11); q = (x + random.uniform(-2, 2), y + random.uniform(-4, 2)); G.traco([q, (q[0] + math.cos(g) * L, q[1] + math.sin(g) * L)], .8, random.choice((PELO, PELO_L, PELO_D)), .9)
    (x0, y0), (x1, y1) = a[-1], b[-1]
    for j in range(26):   # e a ponta do membro se desfaz em pelo
        t = j / 25; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; g = math.radians(d((x, y)) + random.uniform(-14, 14)); L = random.uniform(8, 17)
        G.traco([(x - math.cos(g) * 7, y - math.sin(g) * 7), (x + math.cos(g) * L, y + math.sin(g) * L)], 1.1, random.choice((PELO, PELO, PELO_L, PELO_D)), .95)
    return pol
def topo(x): return 62 + 7 * math.sin(x / 62) - 5
def mao(x, r):   # a pata fica embaixo do galho; as três garras nascem do pelo, sobem pela frente e dobram por cima, afinando
    y0 = topo(x)
    for k in (-1, 0, 1):
        gx = x + k * 5.4 - 1.5; e = catmull([(gx - .4, y0 + 18), (gx - .8, y0 + 8), (gx - .2, y0 - 1), (gx + 2.6, y0 - 5.6), (gx + 6.4, y0 - 5.8), (gx + 9.6, y0 - 2.2)], 7)
        n = len(e); a, b = [], []
        for i, (px, py) in enumerate(e):
            q, o = e[min(i + 1, n - 1)], e[max(i - 1, 0)]; dx, dy = q[0] - o[0], q[1] - o[1]; d = math.hypot(dx, dy) or 1; w = 2.15 * (1 - (i / (n - 1)) ** 1.7) + .12
            a.append((px - dy / d * w, py + dx / d * w)); b.append((px + dy / d * w, py - dx / d * w))
        g = a + b[::-1]; G.fill(g, GARRA); G.traco(b[2:-3], .5, "#a98a5e", .8); G.contorno(g, .75)
    m = forma([(x - r * .8, y0 + 13.5), (x, y0 + 11.5), (x + r * .8, y0 + 13.5), (x + r, y0 + 21), (x + r * .8, y0 + 30), (x, y0 + 33), (x - r * .8, y0 + 30), (x - r, y0 + 21)], 6)
    G.fill(m, PELO)
    for cor, n, w in ((PELO_L, 80, .8), (PELO_D, 55, .7)): G.pelo(m, n, lambda p: 92, (4, 9), op=.75, w=w, cor=cor)
    for k in range(17):   # tufos que cobrem a raiz das garras
        q = x + (k / 16 - .5) * 2 * r * .92; L = random.uniform(5, 9); t = y0 + 11 + abs(k - 8) * .28
        G.traco([(q, t), (q + random.uniform(-1.2, 1.2), t + L)], 1, random.choice((PELO, PELO_L, PELO_D)))

# ---------- membros de trás (do outro lado do galho) ----------
membro([(168, 82), (166, 92), (156, 112), (146, 132)], [6.5, 9, 11, 13], 230)
membro([(276, 80), (276, 90), (268, 108), (252, 130)], [6.5, 9.5, 12, 14], 230)

# ---------- o galho de embaúba, com os anéis das folhas caídas ----------
def ponta(x): return min(1, max(.06, (x - 4) / 46), max(.06, (337 - x) / 40)) ** .7   # as pontas afinam
ga = [(x, topo(x) + 6 - 6 * ponta(x) + 1.1 * math.sin(x * .31) * ponta(x)) for x in range(4, 340, 3)]; gb = [(x, topo(x) + 6 + (7 - x * .012 + 1.1 * math.sin(x * .27 + 1)) * ponta(x)) for x in range(4, 340, 3)]
gal = ga + gb[::-1]; G.fill(gal, CASCA)
G.hachura(gal, 2, 2, lambda p: 1 if p[1] > topo(p[0]) + 6 else 0, .5, op=.65, cor=CASCA_D); G.hachura(gal, 68, 2.2, lambda p: 1 if p[1] > topo(p[0]) + 8 else 0, .5, op=.5)
for x in (74, 206, 256): G.curva([(x, topo(x)), (x + 3, topo(x) + 6), (x + 1, topo(x) + 13)], 1.1, CASCA_D, .9); G.curva([(x + 3, topo(x)), (x + 6, topo(x) + 6), (x + 4, topo(x) + 13)], .6, CASCA_D, .8)
G.contorno(gal, 1.2)
def embauba(cx, cy, r, a0, n=8, cor=FOLHA):   # folha em leque, de lobos compridos
    for k in range(n):
        folha(G, (cx, cy), r * (1 - .25 * abs(k - (n - 1) / 2) / n * 2), a0 + k * 200 / (n - 1), cor if k % 2 else FOLHA_L, INK, .17)
    G.fill(oval((cx, cy), 2.4, 2.4), CASCA_D)
G.curva([(30, topo(30) + 10), (28, 84), (36, 100)], 2, CASCA_D); embauba(36, 100, 34, -10)

# ---------- corpo: uma rede pendurada, de barriga para cima ----------
corpo = forma([(132, 108), (156, 122), (190, 130), (226, 124), (252, 108), (272, 112), (284, 134), (278, 164), (254, 190), (218, 204), (178, 202), (142, 186), (118, 160), (114, 130)], 10)
pelagem(corpo, 1000, lambda p: 90 + (p[0] - 198) * -.42, comp=(8, 17))
for _ in range(120):   # as pontas do pelo grosso passam do contorno, embaixo
    i = random.randint(int(len(corpo) * .5), int(len(corpo) * .9)); x, y = corpo[i]; L = random.uniform(5, 11); a = math.radians(90 + (x - 198) * -.42 + random.uniform(-9, 9))
    G.traco([(x, y - 3), (x + math.cos(a) * L, y + math.sin(a) * L)], .9, random.choice((PELO, PELO_L, PELO_D)), .95)
# ---------- membros da frente ----------
membro([(236, 80), (238, 94), (246, 122), (256, 150)], [7.5, 11, 15, 20], 330)
membro([(118, 84), (121, 94), (128, 116), (140, 146)], [7.5, 10.5, 14, 19], 330)

# ---------- juba preta: sai da nuca e cai para os ombros ----------
juba = forma([(78, 104), (92, 92), (114, 90), (136, 102), (152, 122), (164, 150), (166, 178), (156, 200), (147, 190), (138, 206), (128, 192), (116, 204), (108, 188), (94, 192), (90, 174), (76, 168), (72, 140)], 8)
G.fill(juba, JUBA); dj = lambda p: 62 + (150 - p[0]) * .45
G.pelo(juba, 420, dj, (9, 20), op=.8, w=.8, cor="#0d0805"); G.pelo(juba, 210, dj, (9, 18), lambda p: 1.1 - luz(juba)(p), op=.8, w=.7, cor="#93755a")
for _ in range(70):
    i = random.randint(int(len(juba) * .35), int(len(juba) * .82)); x, y = juba[i]; a = math.radians(dj((x, y)) + random.uniform(-10, 10)); L = random.uniform(5, 12)
    G.traco([(x, y - 3), (x + math.cos(a) * L, y + math.sin(a) * L)], 1, JUBA)
# ---------- cabeça redonda, de frente, um pouco inclinada ----------
R = math.radians(-9); HX, HY = 104, 134
def P(x, y): return HX + x * math.cos(R) - y * math.sin(R), HY + x * math.sin(R) + y * math.cos(R)
def F(l, n=9): return forma([P(*q) for q in l], n)
raio = lambda p: math.degrees(math.atan2(p[1] - P(0, 6)[1], p[0] - P(0, 6)[0]))
cab = F([(0, -32), (18, -29), (31, -16), (34, 3), (28, 20), (15, 30), (0, 33), (-15, 30), (-28, 20), (-34, 3), (-31, -16), (-18, -29)])
pelagem(cab, 420, raio, comp=(4, 9), w=0)
for i in range(len(cab)):
    a = math.radians(raio(cab[i]) + random.uniform(-14, 14)); L = random.uniform(3, 7); x, y = cab[i]; G.traco([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], .8, random.choice((PELO_D, PELO, PELO_L)))
rosto = F([(0, -17), (14, -16), (24, -7), (26, 5), (20, 17), (10, 24), (0, 26), (-10, 24), (-20, 17), (-26, 5), (-24, -7), (-14, -16)])
G.fill(rosto, ROSTO); G.pelo(rosto, 260, raio, (2.5, 5), op=.55, w=.5, cor="#a07c4e"); G.hachura(rosto, -35, 2.2, luz(rosto), .66, op=.35)
for s in (-1, 1):   # faixa escura que desce do olho para o lado do rosto
    fx = F([(s * x, y) for x, y in ((5, -5), (11, -8), (18, -4), (26, 4), (28, 11), (22, 11), (13, 5), (6, 2))], 7)
    G.fill(fx, "#4a3323"); G.pelo(fx, 46, lambda p, s=s: 90 - s * 58, (3, 6), op=.8, w=.55, cor="#1c110a")
    o = P(s * 10.5, -1.4)
    G.fill(oval(o, 4.7, 4.6), "#140c07"); G.fill(oval(o, 3.7, 3.6), "#5b3317"); G.fill(oval(o, 2.3, 2.3), "#080402"); G.add(f'<circle cx="{o[0] - 1.3:.1f}" cy="{o[1] - 1.5:.1f}" r="1.25" fill="#fff"/>')
    G.curva([P(s * 5.5, -2), P(s * 10, -6.8), P(s * 15.5, -3.5)], 1, INK)
foc = F([(0, 1), (7, 4), (11, 11), (8, 18), (0, 20.5), (-8, 18), (-11, 11), (-7, 4)], 8); G.fill(foc, "#cda772"); G.pelo(foc, 60, raio, (1.8, 3.4), op=.55, w=.45, cor=PELO_D)
nz = F([(0, 4), (6, 5), (7.6, 9), (4, 12.4), (0, 13.4), (-4, 12.4), (-7.6, 9), (-6, 5)], 7); G.fill(nz, "#17100c"); G.curva([P(-4, 6.2), P(0, 5.4), P(4, 6.2)], .9, "#8f7d6d")
for s in (-1, 1): G.fill(oval(P(s * 3, 9.8), 1.2, .9), "#000")
G.traco([P(0, 13), P(0, 16)], .8); b = catmull([P(-14, 13.8), P(-8, 16.8), P(0, 17.8), P(8, 16.8), P(14, 13.8)], 6); n = len(b) - 1
G.fill([(x, y - .55 * math.sin(math.pi * i / n)) for i, (x, y) in enumerate(b)] + [(x, y + .5 * math.sin(math.pi * i / n) + .12) for i, (x, y) in enumerate(b)][::-1], INK, .9)
for q in b[1::2]: G.traco([(q[0], q[1] - 1.6), (q[0] + (q[0] - HX) * .09, q[1] + 2.2)], .5, "#a07c4e", .85)
for q in b[2::4]: G.traco([(q[0], q[1] + .4), (q[0] + (q[0] - HX) * .12, q[1] + 3.6)], .5, "#7a5a36", .7)
   # o "sorriso" da espécie
# ---------- garras por cima do galho ----------
for x, r in ((168, 8.6), (276, 8.8), (118, 9.6), (236, 9.8)): mao(x, r)
G.salvar(OUT)
