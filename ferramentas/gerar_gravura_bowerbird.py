#!/usr/bin/env python3
"""Gera img/jogos/arte/bowerbird-viz-gravura.svg: um macho de cetim (Ptilonorhynchus violaceus), o bowerbird azul,
diante do caramanchão de gravetos que ele monta e enfeita com objetos azuis, no estilo das gravuras de história
natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas em fileiras, hachura no lado da sombra
e pontilhado. Atrás, em creme e âmbar, barras, pontos e uma linha de tendência: o assunto do jogo (montar uma
visualização de dados que diga a verdade). Paleta do Bowerbird.viz. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_bowerbird.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/bowerbird-viz-gravura.svg"
INK, PAPER, ACC = "#0b1224", "#f3f0e6", "#f2b84b"
PENA, PENA_L, AZUL = "#34459a", "#7f92e6", "#3d86e0"
GRAVETO, GRAVETO_D = "#a88a5c", "#5e4a2c"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=3801)
M = mascara(G, "bw", 250, 50, 150)

# ---------- fundo: barras, dispersão e tendência ----------
f = [f'<g {M}><g fill="none" stroke="{PAPER}" stroke-width="1.2" opacity=".72"><path d="M160,96 V10 M160,96 H330"/>']
for k, h in enumerate((24, 42, 34, 58)):
    f.append(f'<rect x="{170 + k * 16}" y="{96 - h}" width="10" height="{h}"/>')
f.append('</g><g fill="' + PAPER + '" opacity=".75">')
for x, y in ((246, 80), (256, 72), (266, 74), (276, 60), (286, 56), (296, 48), (306, 40), (316, 34)):
    f.append(f'<circle cx="{x}" cy="{y}" r="2.2"/>')
f.append(f'</g><path d="M240,85.5 L322,30.5" stroke="{ACC}" stroke-width="1.7" opacity=".95"/></g>')
G.add("".join(f))

# ---------- chão de folhas secas ----------
G.chao(10, 326, 204, 50, PAPER, .4)
chao = forma([(30, 212), (90, 200), (200, 198), (326, 204), (298, 220), (60, 222)], 8)
G.fill(chao, "#6b5636", .7); G.pontilhado(chao, 160, lambda p: .6, op=.5); G.contorno(chao, .8, op=.6)

# ---------- caramanchão: avenida entre duas paredes de gravetos fincados, que se curvam uma para a outra ----------
plat = forma([(196, 206), (230, 198), (300, 198), (328, 206), (298, 214), (220, 214)], 6)
G.fill(plat, "#c8a95a", .85)  # tapete de palha clara na frente
G.pelo(plat, 120, lambda p: random.choice((10, 170, 30)), (4, 9), w=.6, op=.7, cor="#8a6e34", curv=.1)
G.add(f'<path d="M256,200 Q262,140 268,200Z" fill="#0f1628" opacity=".85"/>')  # o vão da avenida
def parede(xs, base, alto, lado):
    for k, x in enumerate(xs):
        h = alto * (1 - ((k - len(xs) / 2) / (len(xs) / 1.3)) ** 2) + random.uniform(-6, 6)
        topo = (x + lado * h * random.uniform(.22, .32), base - h)
        cor = GRAVETO if k % 3 else GRAVETO_D
        G.traco([(x, base + random.uniform(-1, 2)), topo], random.uniform(1.1, 1.7), cor, .95)
        G.traco([(x + .6, base), (topo[0] + .6, topo[1])], .35, INK, .55)
        if random.random() < .3:  # raminho
            m = ((x + topo[0]) / 2, (base + topo[1]) / 2)
            G.traco([m, (m[0] - lado * 6, m[1] - 7)], .7, cor, .9)
parede([226 + k * 1.3 for k in range(24)], 202, 84, 1)    # parede esquerda, curvada para a direita
parede([270 + k * 1.3 for k in range(24)], 202, 84, -1)   # parede direita, curvada para a esquerda

# ---------- objetos azuis espalhados ----------
def tampa(c, r):
    pts = [(c[0] + (r + (1.2 if i % 2 else 0)) * math.cos(i * math.pi / 10), c[1] + (r + (1.2 if i % 2 else 0)) * .45 * math.sin(i * math.pi / 10)) for i in range(20)]
    G.fill(pts, AZUL); G.contorno(pts, .8); G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r * .6:.1f}" ry="{r * .27:.1f}" fill="#7ab4ff"/>')
tampa((200, 214), 7); tampa((312, 212), 6)
G.add(f'<path d="M262,214 q14,-6 30,-2 q-14,6 -30,2z" fill="{AZUL}" stroke="{INK}" stroke-width=".7"/><path d="M262,214 L292,212" stroke="{INK}" stroke-width=".5"/>')
G.add(f'<rect x="166" y="210" width="18" height="5" rx="1.5" fill="{AZUL}" stroke="{INK}" stroke-width=".7" transform="rotate(-8 175 212)"/>')
for k in range(5):
    a = k * 72; c = (240 + 6 * math.cos(math.radians(a)), 212 + 3 * math.sin(math.radians(a)))
    G.add(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="4" ry="2.2" fill="#5a8ff0" stroke="{INK}" stroke-width=".5" transform="rotate({a} {c[0]:.1f} {c[1]:.1f})"/>')
G.add(f'<circle cx="240" cy="212" r="1.8" fill="{ACC}"/>')

# ---------- a ave, de perfil, virada para a esquerda ----------
G.add('<g transform="translate(0 16)">')
cauda = forma([(160, 146), (170, 140), (214, 172), (210, 180), (196, 178)], 6)
peca(G, cauda, PENA, pontos=40, contorno=1.0, cruzada=False)
for k in range(5): G.curva([(166 + k, 146 + k), (190 + k * 2, 162 + k * 2), (208 - k, 176 + k * .6)], .5, PENA_L, .75)
G.add('</g>')
for x in (124, 138):  # pernas claras, curtas
    G.traco([(x, 176), (x - 3, 203)], 2.6, "#c8c48a"); G.traco([(x, 176), (x - 3, 203)], .5, INK, .6)
    for d in (-165, -15, 10): r = math.radians(d); G.traco([(x - 3, 203), (x - 3 + 8 * math.cos(r), 203 + 2 * math.sin(r) + 1)], 1.2, "#9a9660")
G.add('<g transform="translate(0 16)">')
corpo = forma([(100, 112), (114, 100), (138, 98), (160, 108), (172, 126), (170, 146), (154, 160), (130, 166), (110, 160), (98, 142), (96, 126)], 10)
sh = peca(G, corpo, PENA, pontos=140, contorno=None, fonte=(-.5, -.85))
G.pelo(corpo, 160, lambda p: 200 + (p[1] - 130) * .4, (2, 4), w=.5, op=.6, cor=PENA_L)   # brilho acetinado das penas
G.fill(forma([(108, 108), (130, 102), (146, 108), (128, 116), (108, 120)], 6), PENA_L, .45)
G.contorno(corpo, 1.2)
asa = forma([(120, 112), (150, 108), (172, 124), (196, 150), (186, 156), (158, 150), (128, 138)], 8)
G.fill(asa, "#1f2a66")
for k in range(6):  # bordas das rêmiges
    G.curva([(132 + k * 6, 118 + k * 2), (158 + k * 4, 134 + k * 3), (184 + k * 1.5, 152)], .7, PENA_L, .8)
G.escamas(forma([(122, 114), (148, 110), (156, 122), (130, 130)], 6), 4.4, 2.2, w=.6, op=.8, cor=PENA_L)
G.contorno(asa, 1.0)
cab = forma([(80, 100), (86, 86), (100, 80), (114, 84), (120, 98), (114, 112), (98, 116), (84, 110)], 10)
peca(G, cab, PENA, PENA_L, pontos=50, cruzada=False, contorno=1.1, brilho=forma([(88, 88), (100, 83), (106, 92), (92, 96)], 6))
G.pelo(cab, 50, lambda p: 0, (1.5, 3), w=.45, op=.6, cor=PENA_L)
G.add(f'<circle cx="94" cy="94" r="5.6" fill="#a274f0" stroke="{INK}" stroke-width=".8"/><circle cx="94" cy="94" r="2.5" fill="#0b1224"/><circle cx="92.6" cy="92.6" r="1" fill="{PAPER}"/>')
G.add(f'<path d="M82,94 Q72,95 66,100 Q72,104 82,103 Z" fill="#e7df9e" stroke="{INK}" stroke-width=".9"/><path d="M81,99 L68,100" stroke="{INK}" stroke-width=".5"/>')

# fio de luz acetinado no alto da cabeça, no dorso e na cauda, para a ave se destacar do azul do cartão
G.curva([(84, 88), (91, 82.5), (101, 80), (113, 84), (119, 95)], 1.5, "#9fb0f5", .95)
G.curva([(120, 100), (138, 98), (158, 107), (176, 126), (195, 149)], 1.4, "#9fb0f5", .9)
G.curva([(190, 156), (204, 165), (213, 173)], 1.3, "#9fb0f5", .9)
G.add('</g>')

G.salvar(OUT)
