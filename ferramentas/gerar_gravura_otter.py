#!/usr/bin/env python3
"""Gera img/jogos/arte/otter-ops-gravura.svg: uma lontra-neotropical (Lontra longicaudis), a Otter do jogo, andando de
perfil sobre uma pedra de rio, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, pelo em traços curtos, hachura no lado da sombra e pontilhado. As marcas da espécie estão todas lá: o
corpo comprido e baixo, as pernas curtas, a cabeça achatada e larga com as orelhas pequenas e redondas, o focinho largo
com a almofada nua do nariz e os bigodes grossos, a garganta e o peito claros, prateados, o pelo castanho-escuro, os pés
com membrana entre os dedos e a cauda longa e grossa na base, afinando até a ponta. Atrás, discreto, em creme e amarelo,
um cronograma com barras de tarefas, o caminho crítico, um marco e a linha de hoje, sobre as linhas de uma carta
náutica: o assunto do jogo (gestão de projetos e processos, no porto de Luma). Paleta do Otter.ops. Desenho original,
feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_otter.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/otter-ops-gravura.svg"
INK, PAPER, AMARELO = "#071628", "#eef4fa", "#f5c842"
PELO, PELO_L, PELO_D, PELO_F, CREME, NARIZ = "#6e4c32", "#9c7552", "#3f2a1b", "#4f3826", "#e6dcc6", "#2a2622"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=3207)
M = mascara(G, "ot", 262, 56, 170)

# ---------- fundo: carta náutica e cronograma com caminho crítico ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".5" opacity=".28" {M}>'
      '<path d="M186,30 C230,22 280,30 336,20 M186,62 C236,52 290,64 336,52 M186,94 C232,86 284,98 336,86"/>'
      + "".join(f'<path d="M{x},6 V112" stroke-dasharray="1 3"/>' for x in range(196, 336, 17)) + '</g>')
G.add(f'<g font-family="serif" font-style="italic" font-size="6" fill="{PAPER}" opacity=".45" {M}>'
      '<text x="318" y="16">12</text><text x="226" y="58">9</text></g>')
barras = [(198, 40, 0), (222, 30, 1), (238, 44, 1), (264, 34, 0), (282, 30, 1)]
for i, (x, w, critico) in enumerate(barras):
    y = 18 + i * 17
    G.add(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="2.5" fill="{AMARELO if critico else PAPER}" '
          f'opacity="{.78 if critico else .32}" {M}/>')
# setas de dependência do caminho crítico
G.add(f'<g fill="none" stroke="{AMARELO}" stroke-width=".9" opacity=".85" {M}>'
      '<path d="M252,39.5 h4 v14 h-18"/><path d="M282,56.5 h4 v31 h-4"/><path d="M240,57 l-3,-2.2 v4.4z" fill="#f5c842"/></g>')
G.add(f'<g {M}><path d="M274,8 V112" stroke="{AMARELO}" stroke-width="1.1" stroke-dasharray="3 2" opacity=".9"/>'
      f'<rect x="318" y="88" width="8" height="8" transform="rotate(45 322 92)" fill="{AMARELO}" fill-opacity=".25" stroke="{AMARELO}" stroke-width="1.3"/></g>')

# ---------- rio e pedra (somem nas bordas, sem corte reto) ----------
G.add('<defs><radialGradient id="otp-l" cx="170" cy="200" r="190" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
      '<linearGradient id="otp-v" x1="0" y1="200" x2="0" y2="230" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
      '<mask id="otp-m2"><rect width="340" height="230" fill="url(#otp-v)"/></mask>'
      '<mask id="otp-m"><rect width="340" height="230" fill="url(#otp-l)" mask="url(#otp-m2)"/></mask></defs>')
G.add('<g mask="url(#otp-m)">')
for k in range(9):
    y = 184 + k * 5.5
    for _ in range(6):
        a = random.uniform(-10, 340); L = random.uniform(18, 60)
        pts = [(a + i * 5, y + math.sin(i * .8 + k) * 1.1) for i in range(int(L / 5))]
        if len(pts) > 1: G.traco(pts, .55, PAPER, .45 - k * .03)
pedra = forma([(-6, 206), (30, 196), (90, 190), (170, 192), (250, 189), (310, 194), (346, 202), (346, 232), (-6, 232)], 6)
G.fill(pedra, "#2c4258")
G.hachura(pedra, 18, 2.2, lambda p: (p[1] - 190) / 30, .3, op=.5, cor=INK)
molhado = forma([(-6, 205), (30, 195), (90, 189), (170, 191), (250, 188), (310, 193), (346, 201), (346, 205), (310, 198), (250, 194), (170, 197), (90, 196), (30, 201), (-6, 210)], 6)
G.fill(molhado, "#8fb0c8", .55)
G.contorno(pedra, .9, INK, .9)
for x in (14, 22, 318, 328):
    G.curva([(x, 206), (x + random.uniform(-3, 3), 192), (x + random.uniform(-5, 5), 180)], .6, "#7f9a6a", .6)
G.add('</g>')


def perna(pts, cor, escura=False):
    p = forma(pts, 6)
    sh = luz(p, (-.5, -.85))
    G.fill(p, cor)
    G.pelo(p, 50, lambda q: 95, (2, 4), op=.45, w=.36, cor=PELO_D)
    G.hachura(p, -60, 1.8, (lambda q: 1) if escura else sh, .55, op=.5 if escura else .45)
    G.contorno(p, 1.1)
    return p


def pe(cx, y, larg, cor):
    """Pé com membrana: cinco dedos curtos, a membrana entre eles e as unhas."""
    p = forma([(cx + larg * .9, y - 7), (cx + larg * .2, y - 8), (cx - larg * .7, y - 5), (cx - larg * 1.05, y - 1),
               (cx - larg * .9, y + 1.2), (cx + larg * .9, y + 1.2)], 5)
    G.fill(p, cor); G.contorno(p, 1.0)
    for d in (-.85, -.45, -.05, .35):
        G.traco([(cx + d * larg + 1.5, y - 5), (cx + d * larg, y + .8)], .45, INK, .65)
    for d in (-1.0, -.6, -.2, .2):
        G.traco([(cx + d * larg, y + 1), (cx + d * larg - 1.6, y + 1.6)], .7, INK, .9)


# ---------- pernas do lado de lá (mais escuras, atrás do corpo) ----------
perna([(126, 150), (142, 150), (144, 170), (140, 190), (128, 190), (128, 170)], PELO_F, escura=True)
pe(132, 192, 9, PELO_F)
perna([(214, 146), (232, 146), (236, 166), (246, 188), (232, 190), (222, 170)], PELO_F, escura=True)
pe(238, 192, 10, PELO_F)

# ---------- corpo comprido e cauda grossa que afina ----------
esp = [(92, 140), (112, 135), (140, 132), (170, 132), (198, 134), (220, 140), (240, 150), (264, 164), (290, 176), (316, 185), (334, 188)]
pol, sp, l1, l2 = tubo(esp, [16, 21, 24, 25, 25, 22, 15, 10, 6.5, 3.6, 1.4])


def dir_pelo(p):
    # o pelo deita para trás, seguindo a espinha
    i = min(range(len(sp)), key=lambda k: (sp[k][0] - p[0]) ** 2 + (sp[k][1] - p[1]) ** 2)
    j = min(i, len(sp) - 2)
    return math.degrees(math.atan2(sp[j + 1][1] - sp[j][1], sp[j + 1][0] - sp[j][0]))


sh = peca(G, pol, PELO, pelo=560, dir_pelo=dir_pelo, comp=(3, 6.5), pontos=320, fonte=(-.3, -1), contorno=0, cor_pelo=PELO_D)
# barriga um pouco mais clara e o dorso mais escuro
G.fill(forma([(116, 150), (150, 155), (190, 156), (214, 152), (206, 160), (160, 162), (120, 158)], 6), PELO_L, .45)
G.fill(forma([(110, 116), (150, 108), (196, 110), (222, 120), (196, 114), (150, 113), (116, 120)], 6), PELO_D, .45)
# brilho de pelo molhado no dorso
G.curva([(124, 116), (160, 110), (200, 114), (226, 124)], .8, PAPER, .35)
G.curva([(244, 150), (270, 162), (300, 174)], .6, PAPER, .3)
G.contorno(pol, 1.2)

# ---------- garganta e peito prateados (por baixo do pescoço, até o peito) ----------
garganta = forma([(46, 140), (64, 144), (84, 146), (100, 147), (114, 151), (110, 157), (96, 156), (78, 153), (60, 150), (46, 146)], 6)
G.fill(garganta, CREME, .95)
G.pelo(garganta, 50, lambda q: 10, (2, 4), op=.4, w=.35, cor=PELO_L)
G.curva([(48, 141), (70, 145), (96, 148), (112, 152)], .5, INK, .35)

# ---------- perna da frente e perna de trás do lado de cá ----------
coxa = forma([(186, 140), (214, 136), (222, 156), (210, 174), (208, 190), (192, 190), (192, 172), (182, 156)], 6)
shc = luz(coxa, (-.5, -.85))
G.fill(coxa, PELO)
G.pelo(coxa, 90, lambda q: 100, (2.5, 5), op=.5, w=.4, cor=PELO_D)
G.hachura(coxa, -55, 1.9, shc, .55, op=.5)
G.curva([(190, 146), (206, 140), (218, 150)], .7, INK, .55)
G.contorno(coxa, 1.2)
pe(198, 192, 11, PELO_L)
frente = forma([(100, 144), (120, 146), (124, 166), (118, 190), (104, 190), (104, 168)], 6)
shf = luz(frente, (-.5, -.85))
G.fill(frente, PELO)
G.pelo(frente, 60, lambda q: 95, (2.5, 4.5), op=.5, w=.4, cor=PELO_D)
G.hachura(frente, -55, 1.9, shf, .55, op=.5)
G.contorno(frente, 1.2)
pe(108, 192, 11, PELO_L)

# ---------- cabeça achatada e larga, de perfil ----------
cab = forma([(38, 128), (44, 119), (58, 113), (76, 111), (94, 115), (106, 126), (104, 140), (90, 148), (70, 149), (52, 145), (40, 138)], 8)
shh = luz(cab, (-.4, -.9))
G.fill(cab, PELO)
G.pelo(cab, 150, lambda q: 5 + (q[1] - 128) * .4, (2, 3.6), op=.5, w=.36, cor=PELO_D)
# focinho, lábio e queixo claros
G.fill(forma([(40, 134), (50, 136), (62, 140), (72, 146), (62, 148), (48, 144), (40, 139)], 5), CREME, .9)
G.hachura(cab, -30, 1.7, shh, .6, op=.45)
G.contorno(cab, 1.2)
# orelha pequena e redonda, baixa na lateral da cabeça
orelha = oval((92, 116), 4.6, 4, -20)
G.fill(orelha, PELO_D); G.contorno(orelha, .9)
G.curva([(90, 117), (92, 115), (94, 117)], .5, CREME, .7)
# almofada nua do nariz, larga
G.add(f'<path d="M35,124 q1,-5 7,-4 q4,1 4,6 q-1,4 -6,4 q-5,0 -5,-6z" fill="{NARIZ}" stroke="{INK}" stroke-width=".8"/>')
G.add(f'<path d="M37,124.5 q2,-1.5 4,0" fill="none" stroke="{PAPER}" stroke-width=".5" opacity=".6"/>')
G.add(f'<ellipse cx="38.4" cy="127.2" rx="1" ry=".7" fill="{INK}"/>')
# boca
G.curva([(41, 134), (48, 138), (58, 139)], .8, INK, .8)
# almofadas dos bigodes e bigodes grossos
for k in range(3):
    for j in range(4):
        G.add(f'<circle cx="{46 + j * 2.6:.1f}" cy="{127.5 + k * 2.4:.1f}" r=".55" fill="{INK}" opacity=".7"/>')
for k in range(5):
    G.curva([(48, 128 + k * 1.4), (32 - k, 124 + k * 3.2), (16 - k * 2, 126 + k * 5.5)], .55, PAPER, .8)
    if k < 3: G.curva([(54, 129 + k * 1.6), (70 + k * 2, 132 + k * 3), (78 + k * 3, 138 + k * 4)], .4, PAPER, .55)
# olho pequeno, alto e para a frente
G.add(f'<ellipse cx="62" cy="121" rx="2.8" ry="2.5" fill="{INK}"/><circle cx="61" cy="120" r=".9" fill="{PAPER}"/>')
G.curva([(58, 118), (62, 116.5), (66, 118)], .6, PELO_D, .9)

G.salvar(OUT)
