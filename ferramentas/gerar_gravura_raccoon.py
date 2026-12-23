#!/usr/bin/env python3
"""Gera img/jogos/arte/raccoon-ml-gravura.svg: um mão-pelada (Procyon cancrivorus) de quatro, farejando um caranguejo, no estilo
das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo em traços
curtos, hachura no lado da sombra, pontilhado, a máscara estreita que some atrás do olho, o pelo da nuca virado
para a frente, as pernas compridas com mãos e pés de pelo curto e a cauda com anéis bem marcados. Atrás, em creme e âmbar, um gráfico
de dispersão com duas classes de pontos e a fronteira de decisão: o assunto do jogo (machine learning clássico).
Paleta do Raccoon.ml. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_raccoon.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, dentro, caixa

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/raccoon-ml-gravura.svg"
INK, PAPER, AMBAR = "#0b0b22", "#f1efe6", "#f0b44c"
PELO, PELO_L, PELO_D, PRETO, BRANCO = "#8f877a", "#cbc1ad", "#5c5349", "#1f1d1d", "#ece6d8"
G = Gravura((0, 0, 330, 250), INK, PAPER, seed=1780)
M = mascara(G, "rc", 96, 64, 130)
from gravura_base import poly
nclip = [0]


def recorte(pol):
    """clip-path com a forma: as linhas de volume ficam dentro do bicho."""
    nclip[0] += 1
    G.add(f'<clipPath id="rc-c{nclip[0]}"><path d="{poly(pol)}"/></clipPath>')
    return f'clip-path="url(#rc-c{nclip[0]})"'


def volume(pol, linhas, op=.42, w=.45):
    """Hachura que acompanha a forma: arcos atravessando o corpo, só no lado da sombra."""
    G.add(f'<g {recorte(pol)} fill="none" stroke="{INK}" stroke-width="{w}" opacity="{op}" stroke-linecap="round">' +
          "".join(f'<path d="{line(catmull(l, 8))}"/>' for l in linhas) + '</g>')


def franja(pts, n, comp, ang):
    """Mechas de pelo saindo do contorno (costas, nuca)."""
    cs = catmull(pts, 12)
    for _ in range(n):
        a = random.randrange(len(cs) - 1); p = cs[a]
        t = math.radians(ang + random.uniform(-25, 25)); L = random.uniform(*comp)
        G.curva([p, (p[0] + math.cos(t) * L * .5 + random.uniform(-1, 1), p[1] + math.sin(t) * L * .5), (p[0] + math.cos(t) * L, p[1] + math.sin(t) * L)], .5, INK, .75)


# ---------- fundo (à esquerda, atrás da cauda): dispersão com duas classes e a fronteira ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".4" {M}><path d="M16,8 V100 H128"/>' +
      "".join(f'<path d="M{x},108 v3"/>' for x in range(30, 128, 20)) + "".join(f'<path d="M16,{y} h-3"/>' for y in range(18, 100, 20)) + '</g>')
pts_a, pts_b = [], []
while len(pts_a) < 15:
    q = (random.gauss(52, 14), random.gauss(80, 12))
    if 20 < q[0] < 126 and 12 < q[1] < 96 and q[1] > 22 + (q[0] - 16) * .62: pts_a.append(q)
while len(pts_b) < 15:
    q = (random.gauss(108, 15), random.gauss(34, 13))
    if 20 < q[0] < 126 and 12 < q[1] < 96 and q[1] < 22 + (q[0] - 16) * .62 - 6: pts_b.append(q)
G.add(f'<g fill="{PAPER}" opacity=".6" {M}>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9"/>' for x, y in pts_a) + '</g>')
G.add(f'<g fill="none" stroke="{AMBAR}" stroke-width="1.1" opacity=".85" {M}>' + "".join(f'<rect x="{x - 2:.1f}" y="{y - 2:.1f}" width="4" height="4" transform="rotate(45 {x:.1f} {y:.1f})"/>' for x, y in pts_b) + '</g>')
G.add(f'<path d="{line(catmull([(22, 18), (56, 38), (92, 62), (128, 86)], 8))}" fill="none" stroke="{AMBAR}" stroke-width="1.3" stroke-dasharray="4 3" opacity=".8" {M}/>')

# ---------- chão de lama na beira do mangue ----------
G.chao(14, 292, 233, 46, PAPER, .45)
lama = forma([(70, 237), (130, 230), (200, 229), (262, 229), (298, 233), (294, 243), (240, 245), (140, 244), (76, 243)], 8)
G.hachura(lama, 0, 1.6, lambda q: 1, .5, op=.35, w=.45, cor=PAPER)

# daqui em diante o bicho e o caranguejo são desenhados virados para a esquerda e espelhados no fim
G.add('<g transform="translate(330 0) scale(-1 1)">')

# ---------- caranguejo-uçá sob o focinho ----------
G.add(f'<ellipse cx="40" cy="231" rx="20" ry="3.2" fill="{INK}" opacity=".35"/>')
for s_ in (1, -1):
    for k in range(4):
        b = (40 + s_ * 9, 219 + k * 1.6)
        j = (b[0] + s_ * (9 + k * 2), b[1] - 7 + k * .6)
        pe = (j[0] + s_ * (4 + k * 1.2), 231)
        G.traco([b, j], 1.6, INK); G.traco([b, j], .8, "#8a5a44")
        G.traco([j, pe], 1.3, INK); G.traco([j, pe], .6, "#8a5a44")
carap = forma([(25, 218), (29, 210), (40, 207), (51, 210), (55, 218), (50, 224), (40, 226), (30, 224)], 8)
G.fill(carap, "#7a4b3a"); G.hachura(carap, 20, 1.3, lambda q: 1 if q[1] > 217 else 0, .5, op=.55)
G.pontilhado(carap, 50, lambda q: .8, op=.6); G.contorno(carap, .9)
G.curva([(32, 213), (40, 211), (48, 213)], .5, INK, .6)
for x in (36, 44):
    G.traco([(x, 209), (x - 1 if x < 40 else x + 1, 203)], .8, INK); G.add(f'<circle cx="{x - 1 if x < 40 else x + 1}" cy="202.6" r="1.3" fill="{INK}"/>')
for s_ in (1, -1):
    braco = [(40 + s_ * 8, 212), (40 + s_ * 14, 206), (40 + s_ * 16, 200)]
    G.traco(braco, 2.2, INK); G.traco(braco, 1.1, "#8a5a44")
    palma = oval((40 + s_ * 17, 196), 5.4, 3.8, -s_ * 50); G.fill(palma, "#93573f"); G.hachura(palma, 40, 1.1, lambda q: 1, .5, op=.4); G.contorno(palma, .7)
    G.curva([(40 + s_ * 19, 193), (40 + s_ * 22, 189), (40 + s_ * 20, 186)], 1.1, INK)
    G.curva([(40 + s_ * 16, 193), (40 + s_ * 18, 188), (40 + s_ * 19, 186)], .9, INK)

# ---------- cauda com anéis ----------
A_ = catmull([(222, 106), (250, 108), (276, 126), (296, 156), (306, 196)], 6)
B_ = catmull([(228, 126), (246, 128), (266, 146), (284, 174), (292, 204)], 6)
cauda = A_ + [(302, 210), (295, 211)] + B_[::-1]
G.fill(cauda, PELO)
n_ = len(A_)
for k in range(1, 6):
    i = int(k / 6 * (n_ - 1)); i2 = min(i + 2, n_ - 1)
    G.fill([A_[i], A_[i2], B_[i2], B_[i]], PRETO, .88)
G.fill([(297, 192), (306, 196), (302, 212), (295, 213), (291, 202)], PRETO)
G.pelo(cauda, 170, lambda q: math.degrees(math.atan2(q[1] - 150, q[0] - 236)) + 90, (2.5, 5), op=.5, w=.4, cor=PELO_L)
G.hachura(cauda, -20, 1.6, luz(cauda, (-.6, -.6)), .5, op=.45)
G.pontilhado(cauda, 60, lambda q: luz(cauda, (-.6, -.6))(q))
franja([(296, 166), (304, 184), (306, 196)], 14, (2, 4), 10)
G.contorno(cauda, 1.1)


def mao(x, y, comp, op=1, cor="#4a403a", pele="#8b7b70"):
    """Mão ou pé nu (pelo curtíssimo, pele escura), espalmado no chão, com cinco dedos compridos abertos em leque para a frente."""
    palma = forma([(x + comp * .3, y - 6), (x + comp * .36, y - 1), (x + comp * .02, y + 1), (x - comp * .1, y - 2), (x - comp * .02, y - 6)], 5)
    G.fill(palma, cor, op); G.contorno(palma, .7)
    base = (x - comp * .1, y - 2.5)
    for k in range(5):
        t = math.radians(146 + k * 9)
        L = comp * (.5 + (.1 if k in (1, 2, 3) else 0))
        b0 = (base[0] + math.cos(t) * 2, base[1] + math.sin(t) * 2 * .6 + 1)
        b1 = (base[0] + math.cos(t) * L, min(y + 1.2, base[1] - math.sin(t) * L * .9 + 1.5 + k * 1.6))
        G.traco([b0, b1], 2.6, INK, op); G.traco([b0, b1], 1.5, pele, op)
        G.add(f'<circle cx="{b1[0]:.1f}" cy="{b1[1]:.1f}" r=".8" fill="{INK}" opacity="{op}"/>')


def perna(pts, cor, op=1, linhas=(), escuro=False, lados=None, sh_corpo=None):
    """Perna que nasce de dentro do corpo: em cima, a mesma hachura do flanco (sem costura); o contorno corre
    só pelas laterais, da barriga para baixo (lados = listas de pontos de cada lateral)."""
    pol = forma(pts, 6)
    sh = luz(pol, (-.5, -.85))
    G.fill(pol, cor, op)
    G.pelo(pol, 70, lambda q: 96, (2, 4), op=.45, w=.35, cor=PELO_L if not escuro else PELO)
    if sh_corpo:
        G.hachura(pol, -30, 1.8, sh_corpo, .55, op=.5)
        G.hachura(pol, 32, 2.52, sh_corpo, .74, op=.35, w=.4)
        G.pontilhado(pol, 40, lambda q: sh_corpo(q) ** 1.5)
    else:
        G.hachura(pol, 72, 1.4, sh, .45, op=.5)
        G.pontilhado(pol, 40, lambda q: sh(q) ** 1.4)
    if linhas: volume(pol, linhas, .4)
    for l in (lados or []): G.traco(catmull(l, 6), 1.0)


# pernas do outro lado, mais escuras
perna([(118, 150), (134, 150), (139, 170), (134, 184), (130, 204), (132, 212), (128, 223), (121, 223), (121, 212), (119, 202), (118, 184), (114, 164)], PELO_D, .97, escuro=True,
      lados=[[(139, 168), (134, 184), (130, 204), (132, 212), (128, 223)], [(114, 166), (118, 184), (119, 202), (121, 212), (121, 223)]])
mao(127, 229, 20, .95, "#3a312c")
perna([(208, 150), (232, 148), (242, 182), (248, 202), (237, 225), (226, 225), (234, 205), (222, 186), (210, 170)], PELO_D, .97, escuro=True,
      lados=[[(238, 166), (242, 182), (248, 202), (237, 225)], [(212, 170), (222, 186), (234, 205), (226, 225)]])
mao(232, 231, 22, .95, "#2e2723", pele="#4f433c")

# ---------- corpo: costas arqueadas, anca mais alta que o ombro ----------
corpo = forma([(98, 140), (114, 124), (140, 112), (170, 102), (200, 100), (224, 110), (236, 132), (232, 154), (212, 166), (176, 170), (140, 168), (114, 160)], 8)
SH_CORPO = peca(G, corpo, PELO, pelo=420, dir_pelo=lambda q: 80 + (q[0] - 160) * .3, comp=(3, 6.5), pontos=300, passo=1.8)
G.fill(forma([(114, 158), (140, 165), (176, 167), (206, 161), (180, 171), (138, 171)], 6), PELO_L, .5)
volume(corpo, [[(x - 3, 128), (x + 5, 150), (x + 1, 176)] for x in range(118, 236, 5)], .38)
franja([(114, 124), (140, 112), (170, 102), (200, 100), (224, 110)], 60, (2.5, 5), -95)
franja([(140, 168), (176, 170), (212, 166)], 30, (2, 4), 95)

# pernas do lado de cá: escápula e cotovelo na da frente, coxa e jarrete na de trás
perna([(102, 152), (126, 152), (133, 174), (127, 186), (122, 204), (125, 212), (120, 223), (109, 223), (110, 212), (107, 204), (106, 188), (101, 172)], PELO,
      linhas=[[(98, y), (116, y + 3), (134, y)] for y in range(178, 222, 5)], sh_corpo=SH_CORPO,
      lados=[[(131, 168), (133, 174), (127, 186), (122, 204), (125, 212), (120, 223)], [(101, 170), (106, 188), (107, 204), (110, 212), (109, 223)]])
mao(115, 229, 20)
perna([(196, 150), (228, 146), (236, 178), (242, 200), (230, 225), (218, 225), (227, 205), (214, 186), (200, 170)], PELO,
      linhas=[[(200, y), (222, y + 4), (246, y)] for y in range(180, 224, 5)], sh_corpo=SH_CORPO,
      lados=[[(233, 166), (236, 178), (242, 200), (230, 225)], [(203, 168), (214, 186), (227, 205), (218, 225)]])
G.curva([(232, 196), (238, 201), (234, 206)], .7, INK, .7)
G.curva([(126, 176), (130, 180), (126, 184)], .7, INK, .7)
# coxa e escápula marcadas só pela hachura, dentro do corpo
volume(corpo, [[(196 + k * 4, 118 + k), (214 + k * 2, 138), (222 + k, 164)] for k in range(6)], .35)
volume(corpo, [[(108 + k * 3, 136), (120 + k * 2, 148), (124 + k, 164)] for k in range(5)], .3)
mao(224, 231, 22, pele="#5e5048")

# ---------- cabeça: focinho curto, máscara estreita que some atrás do olho ----------
cab = forma([(56, 176), (60, 164), (70, 150), (84, 136), (100, 128), (114, 134), (120, 150), (112, 164), (94, 172), (72, 178)], 8)
peca(G, cab, PELO, pelo=170, dir_pelo=lambda q: 200 + (q[1] - 150) * .5, comp=(2, 4.2), pontos=140, passo=1.6)
volume(cab, [[(x - 2, 140), (x + 3, 158), (x, 180)] for x in range(62, 120, 4)], .3)
for pts in ([(84, 136), (86, 121), (95, 132)], [(95, 132), (100, 120), (106, 134)]):
    o = forma(pts + [((pts[0][0] + pts[2][0]) / 2, pts[0][1] + 2)], 5)
    G.fill(o, PELO_D); G.fill(forma([(pts[0][0] + 2, pts[0][1] - 1), (pts[1][0], pts[1][1] + 4), (pts[2][0] - 2, pts[2][1] - 1.5)], 4), BRANCO, .9)
    G.pelo(o, 10, lambda q: -90, (1.5, 3), op=.5, w=.35); G.contorno(o, .9)
G.fill(forma([(66, 162), (72, 154), (80, 148), (90, 146), (98, 147), (92, 151), (84, 155), (74, 161)], 6), PRETO)
G.fill(forma([(72, 147), (80, 141), (92, 139), (102, 142), (92, 144), (80, 147)], 6), BRANCO, .9)
G.fill(forma([(58, 172), (64, 165), (74, 163), (80, 170), (70, 177), (60, 178)], 6), BRANCO)
G.pelo(forma([(58, 172), (64, 165), (74, 163), (80, 170), (70, 177), (60, 178)], 6), 18, lambda q: 160, (1.5, 3), op=.4, w=.3)
G.add(f'<circle cx="84" cy="151" r="2.7" fill="#2a1e14" stroke="{PAPER}" stroke-width=".5" stroke-opacity=".5"/><circle cx="83.2" cy="150.2" r=".85" fill="{PAPER}"/>')
G.add(f'<ellipse cx="56" cy="176" rx="3.6" ry="3" fill="{PRETO}"/><circle cx="55" cy="175" r=".8" fill="{PAPER}" opacity=".6"/>')
G.curva([(57, 179), (64, 181), (72, 180)], .6, INK, .8)
for k in range(4): G.curva([(62, 174 + k * 1.4), (48 - k * 2, 174 + k * 3), (36 - k * 2, 174 + k * 5)], .4, PAPER, .55)
franja([(120, 150), (112, 164), (94, 172)], 20, (2, 3.5), 70)
# redemoinho da nuca: o pelo atrás das orelhas cresce virado para a frente (marca do mão-pelada)
c0 = (122, 132)
for k in range(16):
    t = math.radians(-160 + k * 14); r0 = 3 + (k % 3)
    a0 = (c0[0] + math.cos(t) * r0, c0[1] + math.sin(t) * r0 * .8)
    a1 = (a0[0] - 7 - (k % 4), a0[1] + math.sin(t) * 2 - 1)
    G.curva([a0, ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2 - 1.2), a1], .55, INK, .7)
G.curva([(130, 124), (122, 126), (114, 132)], .7, INK, .55)

G.add('</g>')

G.salvar(OUT)
