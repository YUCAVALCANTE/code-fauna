#!/usr/bin/env python3
"""Gera img/jogos/arte/lynx-ai-gravura.svg: um lince-euroasiático (Lynx lynx), a Lynx do jogo, andando de perfil sobre
uma pedra com neve, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a
traço, pelo em traços curtos, hachura no lado da sombra e pontilhado. As marcas da espécie estão todas lá: os pincéis
pretos nas pontas das orelhas, a barba facial em leque com as barras pretas, o focinho curto com almofadas dos bigodes,
as pernas longas (as de trás mais altas, então a garupa fica acima da cernelha), as patas largas, as pintas (pequenas
no dorso, grandes no flanco e na coxa) e a cauda curta com a ponta toda preta. Atrás, discreto, em creme, lilás e
prata, uma prova de redação com um número circulado em vermelho e uma lupa que confere a fonte: o assunto do jogo (uso
crítico de IA no trabalho, na Redação Boreal). Paleta do Lynx.ai. Desenho original, feito por código para ser
reproduzível.
Uso: python3 ferramentas/gerar_gravura_lynx.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, dentro, caixa

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/lynx-ai-gravura.svg"
INK, PAPER, LILAS, PRATA, RUBI = "#0b0c22", "#f1edfb", "#c3a6f2", "#d3d8e2", "#ff7a66"
PELO, PELO_L, PELO_D, PELO_F, CREME, PRETO = "#b8996f", "#dcc6a0", "#6f5539", "#8a7254", "#efe5cf", "#1c1b22"
G = Gravura((0, 0, 320, 250), INK, PAPER, seed=2804)
M = mascara(G, "lx", 250, 50, 170)

# ---------- fundo: a prova da redação, com o número circulado e a lupa ----------
G.add(f'<g {M}><g transform="rotate(-4 250 46)">'
      f'<rect x="196" y="8" width="104" height="80" rx="2" fill="{CREME}" fill-opacity=".08" stroke="{PAPER}" stroke-width=".8" opacity=".7"/>'
      f'<text x="204" y="20" font-family="monospace" font-size="6" fill="{LILAS}" opacity=".9">PROVA 07</text>'
      f'<g stroke="{PAPER}" stroke-width=".9" opacity=".5" stroke-dasharray="3 1.6">'
      '<path d="M204,30 h86 M204,38 h48 M274,38 h16 M204,46 h80 M204,54 h70 M204,62 h86 M204,70 h44 M204,78 h60"/></g>'
      f'<text x="256" y="40.5" font-family="monospace" font-size="7" fill="{PAPER}" opacity=".85">40%</text>'
      f'<ellipse cx="264" cy="38" rx="12" ry="6.5" fill="none" stroke="{RUBI}" stroke-width="1.1"/>'
      f'<path d="M276,36 C286,32 292,24 296,16" fill="none" stroke="{RUBI}" stroke-width=".8"/>'
      f'<path d="M296,16 l0,-8 l8,3 l-8,3" fill="{RUBI}" fill-opacity=".85"/>'
      f'<text x="290" y="34" font-family="serif" font-size="7" fill="{RUBI}">?</text>'
      '</g></g>')
G.add(f'<g fill="none" stroke="{PRATA}" opacity=".85" {M}><circle cx="286" cy="104" r="12" stroke-width="1.5"/>'
      f'<path d="M294.5,112.5 l11,11" stroke-width="3.2" stroke-linecap="round"/>'
      f'<path d="M280,104 l4,4 l8,-9" stroke="{LILAS}" stroke-width="1.6" stroke-linecap="round"/></g>')

# ---------- pedra com neve e capim seco (some nas bordas, sem corte reto) ----------
G.add('<defs><radialGradient id="lxp-l" cx="165" cy="214" r="170" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
      '<linearGradient id="lxp-v" x1="0" y1="222" x2="0" y2="250" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
      '<mask id="lxp-m2"><rect width="320" height="250" fill="url(#lxp-v)"/></mask>'
      '<mask id="lxp-m"><rect width="320" height="250" fill="url(#lxp-l)" mask="url(#lxp-m2)"/></mask></defs>')
G.add('<g mask="url(#lxp-m)">')
pedra = forma([(-6, 234), (20, 220), (70, 214), (150, 216), (230, 214), (290, 218), (326, 226), (326, 252), (-6, 252)], 6)
G.fill(pedra, "#3b3f57")
G.hachura(pedra, 20, 2.2, lambda p: (p[1] - 214) / 30, .3, op=.5, cor=INK)
neve = forma([(-6, 232), (24, 219), (72, 213), (150, 215), (232, 213), (292, 217), (326, 225), (326, 231), (290, 225), (230, 222), (150, 224), (70, 223), (20, 228), (-6, 238)], 6)
G.fill(neve, CREME, .92)
G.contorno(pedra, .9, INK, .9)
for x in list(range(8, 70, 9)) + list(range(268, 318, 8)):
    G.curva([(x, 228), (x + random.uniform(-3, 3), 216), (x + random.uniform(-6, 6), 206)], .55, PELO_L, .55)
G.add('</g>')

# ---------- pernas do lado de lá (mais escuras, atrás do corpo) ----------
def perna(pts_contorno, cor, escura=False):
    p = forma(pts_contorno, 6)
    sh = luz(p, (-.5, -.85))
    G.fill(p, cor)
    G.pelo(p, 70, lambda q: 95, (2.5, 5), op=.45, w=.38, cor=PELO_D)
    G.hachura(p, -60, 1.8, (lambda q: 1) if escura else sh, .55, op=.45 if escura else .5)
    G.contorno(p, 1.1)
    return p

def pata(cx, y, larg, cor):
    p = forma([(cx - larg, y - 2), (cx - larg * .8, y - 8), (cx + larg * .7, y - 9), (cx + larg, y - 2), (cx + larg * .6, y + 1), (cx - larg * .7, y + 1)], 5)
    G.fill(p, cor); G.contorno(p, 1.0)
    for d in (-.45, 0, .45):
        G.traco([(cx + d * larg - 1, y - 4), (cx + d * larg - 1.5, y + .5)], .5, INK, .7)

# dianteira de lá, recuada
perna([(128, 128), (144, 130), (147, 170), (147, 213), (136, 215), (132, 172)], PELO_F, True)
pata(141, 218, 10, PELO_F)
# traseira de lá, avançada
perna([(194, 120), (214, 124), (216, 148), (224, 170), (216, 212), (204, 214), (208, 176), (196, 150)], PELO_F, True)
pata(210, 218, 10, PELO_F)

# ---------- cauda curta, com a ponta toda preta ----------
cauda = forma([(240, 92), (254, 94), (266, 104), (271, 116), (265, 121), (256, 113), (245, 106)], 6)
G.fill(cauda, PELO)
G.pelo(cauda, 30, lambda q: 55, (2.5, 4.5), op=.5, w=.4, cor=PELO_D)
ponta = forma([(258, 106), (266, 104), (271, 116), (265, 121), (256, 113)], 5)
G.fill(ponta, PRETO)
G.contorno(cauda, 1.1)

# ---------- corpo: cernelha mais baixa que a garupa, ventre fundo ----------
corpo = forma([(104, 104), (120, 94), (146, 96), (176, 98), (206, 90), (230, 86), (246, 96), (250, 114), (242, 132),
               (222, 138), (196, 140), (168, 144), (140, 148), (116, 144), (102, 128), (100, 114)], 10)
sh = luz(corpo, (-.4, -.9))
G.fill(corpo, PELO)
# ventre e peito mais claros
G.fill(forma([(104, 124), (116, 140), (146, 147), (176, 143), (206, 138), (200, 133), (170, 136), (140, 139), (114, 132)], 6), CREME, .75)
G.pelo(corpo, 420, lambda q: 160 + (q[1] - 120) * .6, (3, 6.5), op=.5, w=.4, cor=PELO_D)
G.pelo(corpo, 120, lambda q: 170, (3, 6), op=.45, w=.4, cor=PELO_L)
# pintas: pequenas e alongadas no dorso, grandes e redondas no flanco
for _ in range(150):
    x0, x1, y0, y1 = caixa(corpo); q = (random.uniform(x0, x1), random.uniform(y0, y1))
    if not dentro(q, corpo) or q[1] > 134 or q[0] < 112: continue
    grande = q[1] > 108 and q[0] > 140
    rx = random.uniform(2.0, 3.2) if grande else random.uniform(1.0, 1.8)
    ry = rx * random.uniform(.6, .85)
    G.add(f'<ellipse cx="{q[0]:.1f}" cy="{q[1]:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({random.uniform(-25, 25):.0f} {q[0]:.1f} {q[1]:.1f})" fill="{PELO_D}" opacity=".85"/>')
G.hachura(corpo, -30, 2.0, sh, .55, op=.5)
G.hachura(corpo, 32, 2.8, sh, .74, op=.35, w=.4)
G.pontilhado(corpo, 260, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.3)

# ---------- coxa e perna de trás do lado de cá (longa, jarrete alto) ----------
coxa = forma([(212, 94), (238, 88), (252, 106), (255, 132), (254, 158), (257, 178), (251, 190), (246, 213), (233, 215), (236, 192), (235, 179), (221, 160), (209, 140), (205, 114)], 8)
shc = luz(coxa, (-.5, -.85))
G.fill(coxa, PELO)
G.pelo(coxa, 160, lambda q: 100 + (q[0] - 228) * 1.2, (3, 6), op=.5, w=.4, cor=PELO_D)
for c, r in [((222, 112), 3.0), ((236, 104), 2.6), ((232, 124), 3.2), ((245, 120), 2.4), ((218, 130), 2.6), ((240, 140), 2.8), ((230, 146), 2.2), ((246, 162), 1.8), ((243, 198), 1.4)]:
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r}" ry="{r * .78:.1f}" fill="{PELO_D}" opacity=".9"/>')
G.hachura(coxa, -40, 1.9, shc, .55, op=.5)
G.pontilhado(coxa, 90, lambda p: shc(p) ** 1.5)
G.curva([(210, 104), (226, 96), (244, 98)], .7, INK, .5)
G.curva([(246, 168), (250, 180), (248, 188)], .7, INK, .6)  # jarrete
G.contorno(coxa, 1.2)
pata(240, 218, 12, PELO_L)

# ---------- perna da frente do lado de cá (avançada, grossa, pata larga) ----------
frente = forma([(101, 112), (126, 112), (131, 138), (123, 170), (121, 210), (106, 212), (106, 172), (103, 142)], 8)
shf = luz(frente, (-.5, -.85))
G.fill(frente, PELO)
G.fill(forma([(104, 142), (111, 142), (110, 200), (107, 204)], 5), CREME, .6)
G.pelo(frente, 120, lambda q: 95, (3, 5.5), op=.5, w=.4, cor=PELO_D)
for c, r in [((116, 138), 2.0), ((120, 152), 1.8), ((114, 170), 1.6), ((118, 188), 1.4)]:
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r}" ry="{r * .8:.1f}" fill="{PELO_D}" opacity=".9"/>')
G.hachura(frente, -55, 1.9, shf, .55, op=.5)
G.curva([(124, 116), (128, 132), (122, 146)], .7, INK, .55)  # borda da escápula
G.contorno(frente, 1.2)
pata(114, 217, 13, PELO_L)

# ---------- cabeça de perfil: pincéis, barba facial, focinho curto ----------
# a cabeça inteira um pouco maior, presa no pescoço
G.add('<g transform="translate(120 106) scale(1.14) translate(-120 -106)">')
# orelha de lá (atrás), com pincel
G.fill(forma([(102, 74), (110, 52), (118, 76)], 4), PELO_F); G.contorno(forma([(102, 74), (110, 52), (118, 76)], 4), 1.0)
G.traco([(110, 54), (111, 40), (113, 34)], 1.4, PRETO)
# barba facial (leque de pelo longo que desce da bochecha), por trás da cabeça
barba = forma([(76, 104), (80, 120), (84, 134), (93, 127), (97, 144), (105, 131), (112, 147), (117, 130), (126, 139), (127, 118), (122, 100), (100, 98)], 6)
G.fill(barba, CREME)
for p in catmull([(80, 112), (88, 130), (98, 136), (108, 138), (118, 134), (122, 122)], 5):
    G.traco([(p[0] - 2, p[1] - 10), (p[0] + random.uniform(-1.5, 1.5), p[1] + random.uniform(-1, 2))], .5, PELO_D, .7)
# barras pretas da barba
for a, b in [((96, 112), (104, 132)), ((104, 110), (112, 134)), ((112, 108), (118, 128))]:
    G.traco([a, ((a[0] + b[0]) / 2 + 1.5, (a[1] + b[1]) / 2), b], 1.5, PRETO, .9)
G.contorno(barba, .9)
# crânio e focinho
cab = forma([(66, 100), (70, 88), (82, 78), (98, 72), (114, 76), (124, 88), (124, 104), (114, 114), (96, 118), (80, 118), (70, 112)], 8)
shh = luz(cab, (-.4, -.9))
G.fill(cab, PELO)
G.pelo(cab, 150, lambda q: 185 - (q[1] - 95) * .5, (2, 4), op=.5, w=.36, cor=PELO_D)
# focinho e queixo claros, com as almofadas dos bigodes
G.fill(forma([(64, 102), (70, 96), (80, 98), (84, 108), (80, 116), (70, 114)], 6), CREME, .92)
for k in range(3):
    for j in range(4):
        G.add(f'<circle cx="{72 + j * 2.6:.1f}" cy="{101.5 + k * 2.6:.1f}" r=".55" fill="{INK}" opacity=".75"/>')
# testa com as listras pretas finas
for k in range(3):
    G.curva([(92 + k * 4, 76 + k * .5), (96 + k * 4, 82), (102 + k * 4, 86)], .7, PRETO, .7)
G.hachura(cab, -30, 1.7, shh, .6, op=.45)
G.contorno(cab, 1.2)
# nariz, boca e queixo
G.add(f'<path d="M62,98 q2,-4 7,-2 l-1,5 q-4,1 -6,-3z" fill="#8a5a55" stroke="{INK}" stroke-width=".8"/>')
G.curva([(66, 104), (68, 109), (74, 111), (80, 110)], .9, INK, .9)
G.curva([(70, 114), (76, 117), (84, 116)], .7, INK, .6)
# olho: aro claro, íris âmbar, pupila vertical e a linha de lágrima
G.add(f'<path d="M82,88 q5,-5 11,-1 q-5,5 -11,1z" fill="{CREME}" stroke="none"/>')
G.add(f'<path d="M83,88 q4.5,-4 9.5,-1 q-4.5,4 -9.5,1z" fill="#d8b04a" stroke="{INK}" stroke-width=".9"/>')
G.add(f'<ellipse cx="88" cy="87.6" rx=".9" ry="2.2" fill="{INK}"/><circle cx="86.6" cy="86.4" r=".6" fill="{PAPER}"/>')
G.curva([(83, 89), (80, 94), (78, 100)], .8, PRETO, .8)
# bigodes
for k in range(4):
    G.curva([(70, 104 + k * 1.5), (54 - k, 102 + k * 3), (40 - k * 2, 104 + k * 5)], .4, PAPER, .75)
# orelha de cá: triângulo alto, borda escura, mancha clara e o pincel preto longo
orelha = forma([(104, 78), (114, 50), (124, 80)], 4)
G.fill(orelha, PELO)
G.fill(forma([(108, 74), (114, 58), (120, 76)], 4), PELO_D, .9)
G.fill(forma([(110, 52), (114, 50), (118, 52), (116, 60), (112, 60)], 3), PRETO)
G.contorno(orelha, 1.1)
G.traco([(114, 51), (115, 36), (118, 28)], 1.8, PRETO)
G.traco([(114, 52), (117, 38), (121, 32)], .8, PRETO, .9)
G.add('</g>')

G.salvar(OUT)
