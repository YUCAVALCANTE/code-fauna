#!/usr/bin/env python3
"""Gera img/jogos/arte/pangolin-db-gravura.svg: um pangolim-do-cabo (Smutsia temminckii) de perfil, no estilo das gravuras de
história natural do século XIX: contorno a traço, hachura no lado da sombra e pontilhado. As marcas da espécie: escamas grandes e
sobrepostas, com estrias e ponta para trás, da testa à ponta da cauda grossa; focinho comprido e barriga sem escamas; o andar nas
patas de trás, com as da frente recolhidas e unhas longas. Nas mãos e no chão, o assunto do jogo: pedras de mosaico, cada uma de
um jeito, para guardar juntas. Desenho original, feito por código. Uso: python3 ferramentas/gerar_gravura_pangolin.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, luz, catmull, dentro, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/pangolin-db-gravura.svg"
INK, PAPER = "#1d110a", "#faf8f2"
ESC, ESC_L, ESC_D, PELE, PELE_D, UNHA = "#a5703f", "#c9975f", "#6d4325", "#ecdcb8", "#b79c70", "#f3e9d0"
TELHA, AGUA, OCRE, CREME, AZUL = "#b5482f", "#6fae9e", "#d9a94e", "#efe4c9", "#4d7a9c"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=5001)
E, DX, DY = .434, 22, 7
T = lambda pts: [(x * E + DX, y * E + DY) for x, y in pts]
for a, b, n in ((14, 318, 26), (40, 326, 12), (120, 332, 8)): G.chao(a, b - random.uniform(0, 14), 224, n, cor=PAPER)


def pedra(pol, cor, esp=3.2):
    """Pedra de mosaico: face com um fio de luz, lado grosso embaixo à direita."""
    G.fill([(x + esp * .7, y + esp) for x, y in pol], INK); G.fill(pol, cor)
    c = (sum(p[0] for p in pol) / len(pol), sum(p[1] for p in pol) / len(pol)); sh = luz(pol)
    G.hachura(pol, -35, 1.8, sh, .6, op=.5); G.traco([(c[0] + (x - c[0]) * .74, c[1] + (y - c[1]) * .74) for x, y in pol[:max(3, len(pol) // 3)]], .9, PAPER, .6); G.contorno(pol, .8)


def quadra(x, y, l, giro, k=0):
    a = math.radians(giro); q = [(-l, -l * .9), (l * (.9 + k), -l), (l, l * .92), (-l * .92, l * (1 - k))]
    return [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in q]


# ---------- as pedras no chão, cada uma de uma cor e de um corte ----------
for x, y, l, a, c, k in ((34, 214, 9, 4, TELHA, .1), (58, 215, 8.4, -8, CREME, 0), (80, 214, 9, 6, AGUA, .12), (103, 216, 7.6, -5, OCRE, .05), (45, 195, 8.6, -12, AZUL, .08), (68, 195.5, 8.4, 9, OCRE, 0), (56, 177, 8.2, 18, AGUA, .1)):
    pedra(quadra(x, y, l, a, k), c)

# ---------- cauda, corpo e as escamas, das de trás para as da frente ----------
CAU = [(420, 300), (500, 322), (580, 366), (650, 414), (712, 440), (704, 470), (640, 482), (560, 474), (480, 452), (410, 420)]
COR = [(196, 206), (214, 150), (262, 116), (330, 110), (400, 140), (452, 200), (478, 280), (476, 360), (440, 420), (380, 436), (330, 420), (292, 380), (256, 330), (216, 270)]
cau, cor = forma(T(CAU), 8), forma(T(COR), 8)
G.fill(cau, ESC_D)
dentro_ = [(x + (160 - x) * (.22 if x < 160 else .05), y + (110 - y) * .1) for x, y in cor]; G.fill(dentro_, ESC_D)      # o fundo fica recuado: a borda do corpo é das escamas
dorso = catmull(T([(200, 184), (262, 128), (330, 120), (398, 150), (450, 208), (480, 284), (532, 332), (600, 378), (664, 420), (712, 446)]), 24)
ss = [0]
for a, b in zip(dorso, dorso[1:]): ss.append(ss[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
def em(k):
    i = min(len(ss) - 1, next((j for j, v in enumerate(ss) if v >= k), len(ss) - 1)); a, b = dorso[max(0, i - 9)], dorso[min(len(dorso) - 1, i + 9)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    return dorso[i], ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
perto = lambda p: dentro(p, cau) or dentro(p, cor) or dentro((p[0], p[1] + 5), cor)
k, j = ss[-1] - 4, 0
while k > 1:
    (x, y), (tx, ty) = em(k); u = k / ss[-1]; t = 13.8 * (1 - .42 * max(0, u - .5) * 2)
    for m in range(8, -1, -1):
        off = (m + (.5 if j % 2 else 0)) * t * 1.24 + t * .18; px, py = x - ty * off, y + tx * off
        if not perto((px, py)) or ((px - DX) / E < 330 and (py - DY) / E > 262 + ((px - DX) / E - 250) * .9): continue
        R = lambda a, b: (px + a * tx - b * ty, py + a * ty + b * tx)
        e = catmull([R(-t * .7, -t * .6), R(t * .25, -t * .64), R(t * .8, -t * .34), R(t * 1.1, 0), R(t * .8, t * .34), R(t * .25, t * .64), R(-t * .7, t * .6)], 4, closed=True)
        escuro = min(1, .22 + m * .11 + max(0, u - .62) * .5)
        G.fill(e, ESC_L if escuro < .36 else ESC)
        for s in (-.42, -.2, .02, .24, .44): G.traco([R(-t * .55, t * s), R(t * (.84 - abs(s) * .9), t * s * .72)], .42, ESC_D, .75)      # as estrias de crescimento
        if escuro > .4: G.hachura(e, 62, 1.9 - escuro * .5, lambda p: 1, .5, op=.3 + escuro * .3, w=.45)
        G.hachura(e, 74, 2.3, lambda p: 1 if (p[0] - px) * -ty + (p[1] - py) * tx > t * .1 else 0, .5, op=.42, w=.42); G.contorno(e, .68); G.curva([R(t * .2, -t * .44), R(t * .68, -t * .24), R(t * .9, 0)], .7, PAPER, .4, 4)
    k -= t * 1.06; j += 1

# ---------- a outra pata de trás, meio passo à frente ----------
def dedos(x0, y, n, passo):
    for i in range(n):
        u = forma(T([(x0 + i * passo, y), (x0 - 8 + i * passo, y - 9), (x0 + 2 + i * passo, y - 19), (x0 + 16 + i * passo, y - 14), (x0 + 22 + i * passo, y - 1)]), 5); G.fill(u, UNHA); G.contorno(u, .7)
tras = forma(T([(318, 400), (366, 400), (372, 440), (352, 470), (356, 488), (262, 490), (268, 474), (304, 460), (312, 430)]), 8); G.fill(tras, ESC_D); G.hachura(tras, -35, 2, lambda p: 1, .5, op=.45); G.contorno(tras, .9); dedos(258, 491, 4, 22)

# ---------- barriga sem escamas, coxa e pé ----------
bar = forma(T([(222, 250), (262, 270), (300, 318), (336, 372), (362, 428), (324, 438), (280, 396), (254, 336), (216, 280)]), 8)
G.fill(bar, PELE); sb = luz(bar, (.7, -.4)); G.hachura(bar, 50, 2, sb, .5, op=.45); G.pelo(bar, 90, lambda p: 62, (2.5, 5), w=.45, op=.55, cor=PELE_D); G.pontilhado(bar, 90, sb); 
frente = catmull(T([(214, 262), (222, 292), (254, 338), (280, 397), (324, 438), (362, 430)]), 8); G.traco(frente, .9)
for a, b in (((240, 262), 34), ((262, 274), 40), ((284, 300), 46), ((304, 326), 50), ((322, 352), 52), ((338, 378), 56), ((352, 406), 60)):      # escamas do flanco, por cima da barriga
    (x, y), r = T([a])[0], math.radians(b + 92); R = lambda u, v: (x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r))
    e = catmull([R(-9, -6.4), R(1, -6.8), R(7, -3.6), R(9.4, 0), R(7, 3.6), R(1, 6.8), R(-9, 6.4)], 4, closed=True); G.fill(e, ESC)
    for v in (-4, -2, 0, 2, 4): G.traco([R(-7, v), R(7 - abs(v) * .8, v * .7)], .42, ESC_D, .8)
    G.hachura(e, 62, 1.6, lambda p: 1, .5, op=.45, w=.45); G.contorno(e, .68)
cox = forma(T([(376, 346), (428, 350), (452, 404), (436, 452), (420, 480), (426, 500), (326, 502), (332, 486), (368, 470), (364, 420), (350, 384)]), 8)
G.fill(cox, ESC); sc = luz(cox); G.hachura(cox, -35, 2, sc, .55, op=.5); G.pontilhado(cox, 60, sc); G.contorno(cox, .95)
for q, c in (([(388, 360), (424, 366), (436, 398), (410, 412), (382, 394)], ESC_L), ([(372, 408), (412, 416), (420, 446), (392, 456), (374, 440)], ESC_L), ([(384, 458), (414, 456), (410, 482), (382, 484)], ESC)):
    q = forma(T(q), 5); G.fill(q, c); G.hachura(q, 70, 1.9, luz(q), .5, op=.5, w=.45); G.contorno(q, .7)
dedos(320, 503, 4, 25)


# ---------- braço de trás, pedra nas mãos, cabeça, braço da frente ----------
def braco(pts, escamas, cor_):
    b = forma(T(pts), 8); G.fill(b, cor_); s = luz(b); G.hachura(b, -30, 1.9, s, .5, op=.55); G.contorno(b, .9)
    for q in escamas: q = forma(T(q), 5); G.fill(q, ESC_L); G.hachura(q, 64, 1.9, luz(q), .5, op=.5, w=.45); G.contorno(q, .7)
def unha(pts):
    u = tubo(T(pts), [2.3, 1.9, .5], 6)[0]; G.fill(u, UNHA); G.contorno(u, .7)
braco([(296, 300), (254, 344), (200, 376), (146, 390), (122, 382), (124, 368), (150, 360), (196, 350), (240, 312), (276, 284)], [[(206, 352), (228, 342), (238, 350), (214, 368), (196, 368)], [(170, 364), (192, 356), (196, 372), (168, 380), (154, 374)]], ESC_D)
pedra(forma(T([(110, 332), (122, 304), (154, 296), (184, 310), (190, 342), (168, 368), (134, 368), (112, 350)]), 5), TELHA, 2)
for i in range(3): unha([(142 - i * 11, 380 - i * 3), (127 - i * 9, 372 - i * 6), (122 - i * 6, 352 - i * 8)])
cab = forma(T([(206, 212), (168, 214), (126, 231), (82, 257), (46, 281), (37, 297), (54, 306), (100, 303), (146, 303), (192, 293), (222, 270), (236, 226)]), 8)
G.fill(cab, PELE); sh = luz(cab, (-.2, -.9)); G.hachura(cab, -24, 1.9, sh, .58, op=.5); G.pontilhado(cab, 120, sh); G.pelo(cab, 46, lambda p: 168, (2, 4), escuro=sh, w=.4, op=.5, cor=PELE_D); G.contorno(cab, 1)
for q, c in (([(238, 190), (206, 200), (190, 222), (214, 238), (244, 230)], ESC), ([(190, 209), (158, 215), (148, 233), (178, 242), (196, 229)], ESC_L), ([(148, 221), (118, 234), (114, 247), (142, 248), (154, 237)], ESC), ([(112, 240), (86, 254), (91, 263), (114, 257)], ESC_L)):
    q = forma(T(q), 5); G.fill(q, c); G.hachura(q, 20, 1.8, luz(q), .5, op=.5, w=.45); G.contorno(q, .7)
ox, oy = T([(140, 265)])[0]
G.fill(oval((ox, oy), 6, 5.2), UNHA); G.fill(oval((ox - .4, oy), 4, 4), "#2a160a"); G.contorno(oval((ox, oy), 6, 5.2), 1); G.add(f'<circle cx="{ox - 1.8:.1f}" cy="{oy - 1.5:.1f}" r="1.25" fill="{PAPER}"/>')
G.curva([(ox - 7.4, oy - 1.2), (ox - 3, oy - 6), (ox + 3, oy - 6.2), (ox + 7.6, oy - 1.4)], .6)
nz = oval(T([(46, 290)])[0], 4.2, 3.3, -20); G.fill(nz, INK); G.curva(T([(58, 300), (92, 296), (126, 291)]), 1.3)
ore = forma(T([(194, 248), (208, 238), (222, 246), (221, 264), (210, 274), (199, 268)]), 6); G.fill(ore, PELE_D); G.hachura(ore, 60, 1.5, luz(ore), .35, op=.6); G.contorno(ore, .8)
G.curva(T([(201, 264), (202, 252), (210, 246), (216, 252), (211, 260), (208, 267)]), .7); G.pelo(ore, 14, lambda p: 200, (2, 3.5), w=.4, op=.6)
braco([(262, 262), (286, 284), (276, 318), (236, 350), (200, 366), (180, 362), (178, 338), (204, 330), (230, 306), (244, 276)], [[(256, 268), (280, 288), (272, 312), (246, 300)], [(240, 304), (267, 316), (242, 342), (219, 324)]], ESC)
for i in (2, 1, 0): unha([(200, 338 + i * 9), (176, 328 + i * 11), (151, 336 + i * 13)])

G.salvar(OUT)
