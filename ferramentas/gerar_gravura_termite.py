#!/usr/bin/env python3
"""Gera img/jogos/arte/termite-cicd-gravura.svg: um cupim-de-montículo alado (Cornitermes cumulans, a aleluia da
revoada), de perfil, com as quatro asas iguais e nervuradas, os olhos compostos e as antenas em contas, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra
e pontilhado. Atrás, em creme, o cupinzeiro em corte com as câmaras ligadas em sequência (montar, testar, empacotar e
publicar): o assunto do jogo. Paleta do Termite.cicd. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_termite.py [saida.svg]"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, mascara, peca, poly

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/termite-cicd-gravura.svg"
INK, PAPER, ACC = "#1c0e08", "#f7ead6", "#efb02e"
CORPO, CORPO_L, CORPO_D = "#a9622c", "#d9964e", "#5a2c12"
PERNA, ASA = "#c98a48", "#ecd9ac"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=4001)
M = mascara(G, "tm", 170, 96, 190)

# ---------- fundo: cupinzeiro em corte, com as câmaras em sequência ----------
f = [f'<g {M}><g fill="none" stroke="{PAPER}" stroke-width="1" opacity=".5" stroke-linejoin="round">']
f.append(f'<path d="{poly(forma([(44, 236), (56, 160), (84, 86), (128, 28), (170, 10), (212, 28), (256, 86), (286, 160), (298, 236)], 8))}"/>')
f.append(f'<path stroke-dasharray="3 3" d="{poly(forma([(56, 236), (68, 162), (94, 94), (134, 40), (170, 24), (206, 40), (246, 94), (274, 162), (286, 236)], 8))}"/>')
cam = [(103, 104), (130, 66), (169, 46), (207, 65)]
for (x, y), (u, v) in zip(cam, cam[1:]):
    f.append(f'<path stroke="{ACC}" stroke-dasharray="4 3" d="M{x},{y} Q{(x + u) / 2},{(y + v) / 2 - 8} {u},{v}"/>')
f.append('</g>')
sinais = ['<path d="M-7,4 h14 M-7,-1 h14 M-4,-7 h8 v6 h-8z"/>', '<path d="M-6,0 l4,5 l8,-10"/>',
          '<path d="M0,-7 l7,3.6 v7 l-7,3.6 l-7,-3.6 v-7z M-7,-3.4 l7,3.6 l7,-3.6 M0,.2 v7"/>', '<path d="M0,7 v-13 M-5,-1 l5,-6 l5,6"/>']
for (x, y), s in zip(cam, sinais):
    f.append(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="12.5" fill="#2b1a13" stroke="{PAPER}" stroke-width="1" opacity=".75"/><g transform="translate({x} {y}) scale(.86)" fill="none" stroke="{ACC}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" opacity=".85">{s}</g>')
f.append('</g>')
G.add("".join(f))
G.chao(34, 306, 212, n=46, cor=PAPER, op=.4)

# ---------- asas: quatro iguais, mais compridas que o corpo ----------
ASAS = []
def asa(base, ang, comp, op):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (base[0] + (u * ca - v * sa) * comp, base[1] + (u * sa + v * ca) * comp)
    pol = forma([P(0, 0), P(.22, -.085), (P(.55, -.15)), P(.85, -.13), P(1, -.03), P(.93, .07), P(.62, .105), P(.26, .06)], 8)
    G.fill(pol, ASA, op)
    ASAS.append(1); G.add(f'<clipPath id="tm-asa{len(ASAS)}"><path d="{poly(pol)}"/></clipPath><g clip-path="url(#tm-asa{len(ASAS)})">')
    # nervuras: a da frente grossa, as outras em leque, com ramos finos até a borda de trás
    G.curva([P(0, 0), P(.3, -.075), P(.6, -.105), P(.95, -.055)], .9, CORPO_D, .9)
    G.curva([P(.02, 0), P(.35, -.035), P(.7, -.045), P(.97, -.01)], .6, CORPO_D, .8)
    for k in range(9):
        t = .16 + k * .085
        G.curva([P(t, -.02 - .02 * t), P(t + .08, .018), P(t + .15, .052 + .03 * math.sin(math.pi * t))], .4, CORPO_D, .7)
    for k in range(8):
        t = .3 + k * .075
        G.traco([P(t, -.078 - .02 * math.sin(math.pi * t)), P(t + .035, -.04)], .3, CORPO_D, .6)
    G.add("</g>"); G.contorno(pol, 1.0, INK)
asa((152, 138), -31, 158, .72); asa((160, 141), -21, 156, .76)

# ---------- pernas do lado de lá ----------
def perna(pts, w, cor):
    for a, b, e in zip(pts, pts[1:], (1, .74, .5)):
        G.traco([a, b], w * e + 1.3, INK); G.traco([a, b], w * e, cor)
    x, y = pts[-1]; G.traco([(x, y), (x - 5, y + 1.5)], 1, INK)
    (x1, y1), (x2, y2) = pts[1], pts[2]
    for k in range(2, 7):
        t = k / 7; G.traco([(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t), (x1 + (x2 - x1) * t - 2.6, y1 + (y2 - y1) * t + 1.4)], .4, INK, .8)
for p in ([(122, 164), (106, 152), (92, 184), (76, 208)], [(142, 166), (152, 152), (160, 186), (152, 209)], [(162, 164), (190, 156), (212, 188), (226, 209)]):
    perna(p, 3.4, CORPO_D)

# ---------- abdome com dez segmentos ----------
eixo = catmull([(158, 154), (186, 160), (216, 168), (246, 174)], 10); N = 10
raio = lambda t: 13 + 9.5 * math.sin(math.pi * min(1, .12 + t * .86)) - 5 * t
def pt(t):
    k = min(int(t * (len(eixo) - 1)), len(eixo) - 2); r = t * (len(eixo) - 1) - k; a, b = eixo[k], eixo[k + 1]
    d = math.hypot(b[0] - a[0], b[1] - a[1]); return (a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r), ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
sup, inf = [], []
for k in range(15):
    t = k / 14; p, d = pt(t); w = raio(t) * (1 - .34 * max(0, (t - .72) / .28) ** 2)
    sup.append((p[0] + d[1] * w, p[1] - d[0] * w)); inf.append((p[0] - d[1] * w, p[1] + d[0] * w))
abd = forma(sup + [(251, 175)] + inf[::-1], 4)
peca(G, abd, CORPO, pontos=260, passo=2.0, contorno=1.2)
for k in range(1, N):
    t = k / N; p, d = pt(t); w = raio(t) * .97 * (1 - .34 * max(0, (t - .72) / .28) ** 2)
    c = [(p[0] + d[1] * w, p[1] - d[0] * w), (p[0] + d[0] * 5, p[1] + d[1] * 5), (p[0] - d[1] * w, p[1] + d[0] * w)]
    G.curva(c, .9, CORPO_D); G.curva([(x + 1.6, y + .3) for x, y in c], .6, CORPO_L, .9)
    G.traco([(p[0] - d[1] * w * .45 + d[0] * 5, p[1] + d[0] * w * .45), (p[0] - d[1] * w * .45 + d[0] * 10, p[1] + d[0] * w * .45 + 1)], .4, INK, .6)

# ---------- tórax ----------
for pol in (forma([(140, 138), (156, 134), (170, 142), (172, 158), (160, 169), (144, 167), (138, 154)], 6),
            forma([(122, 136), (136, 131), (149, 138), (152, 155), (142, 168), (126, 166), (119, 152)], 6)):
    peca(G, pol, CORPO, pontos=90, passo=1.9, contorno=1.1)
asa((144, 137), -9, 164, .9); asa((154, 141), 3, 158, .92)
prono = forma([(106, 134), (120, 127), (134, 133), (137, 150), (128, 162), (112, 161), (104, 148)], 6)
peca(G, prono, "#8d4d20", pontos=80, passo=1.9, contorno=1.2)

# ---------- cabeça ----------
def antena(x, y, ang, curva):
    a = math.radians(ang)
    for i in range(16):
        r = 2.7 - i * .06
        o = oval((x, y), r * 1.05, r * .86, math.degrees(a)); G.fill(o, CORPO_L); G.contorno(o, .55)
        x += math.cos(a) * r * 1.9; y += math.sin(a) * r * 1.9; a += math.radians(curva)
antena(78, 132, 232, 4)
G.fill(forma([(66, 158), (52, 161), (46, 169), (56, 168), (70, 166)], 6), CORPO_D); G.contorno(forma([(66, 158), (52, 161), (46, 169), (56, 168), (70, 166)], 6), .9)
cab = forma([(112, 146), (108, 129), (92, 121), (74, 125), (63, 139), (62, 154), (72, 166), (90, 168), (106, 161)], 8)
peca(G, cab, CORPO, pontos=170, passo=1.9, contorno=1.3)
labro = forma([(64, 150), (57, 156), (59, 165), (69, 168), (74, 160), (71, 152)], 6)
peca(G, labro, CORPO_L, pontos=26, passo=1.8, contorno=.9, cruzada=False)
G.curva([(72, 166), (80, 162), (88, 164)], .7)
for k in range(3): G.curva([(74 + k * 4, 170 - k), (68 + k * 3, 175), (62 + k * 5, 176 + k * 2)], 1.1, CORPO_D)
# olho composto, com facetas, e ocelo
olho = oval((86, 142), 8.6, 9.4)
G.fill(oval((86, 142), 10.4, 11.2), CORPO_L); G.contorno(oval((86, 142), 10.4, 11.2), .6)
G.fill(olho, "#190b06"); G.escamas(olho, 2.2, 1.0, None, .35, .55, CORPO_L)
G.fill(oval((82.6, 137.6), 2.3, 2.9, 20), PAPER, .95); G.contorno(olho, 1)
G.fill(oval((97, 130), 1.9, 2.2), PAPER); G.contorno(oval((97, 130), 1.9, 2.2), .6)
antena(72, 139, 214, 4.5)

# ---------- pernas do lado de cá ----------
for p in ([(116, 160), (98, 158), (84, 190), (62, 212)], [(134, 164), (126, 150), (124, 190), (108, 213)], [(154, 166), (178, 160), (186, 192), (200, 213)]):
    perna(p, 4.2, PERNA)
G.salvar(OUT)
