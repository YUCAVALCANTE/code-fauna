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
PENA, PENA_L, AZUL = "#1f2547", "#4a5cb0", "#3d86e0"
GRAVETO, GRAVETO_D = "#a88a5c", "#5e4a2c"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=3801)
M = mascara(G, "bw", 250, 50, 150)

# ---------- fundo: barras, dispersão e tendência ----------
f = [f'<g {M}><g fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".5"><path d="M160,96 V10 M160,96 H330"/>']
for k, h in enumerate((24, 42, 34, 58)):
    f.append(f'<rect x="{170 + k * 16}" y="{96 - h}" width="10" height="{h}"/>')
f.append('</g><g fill="' + PAPER + '" opacity=".55">')
for x, y in ((246, 80), (256, 72), (266, 74), (276, 60), (286, 56), (296, 48), (306, 40), (316, 34)):
    f.append(f'<circle cx="{x}" cy="{y}" r="2.2"/>')
f.append(f'</g><path d="M240,86 L322,26" stroke="{ACC}" stroke-width="1.4" opacity=".85"/></g>')
G.add("".join(f))

# ---------- chão de folhas secas ----------
G.chao(10, 330, 204, 50, PAPER, .4)
chao = forma([(0, 206), (120, 198), (340, 202), (340, 230), (0, 230)], 4)
G.fill(chao, "#6b5636", .6)

# ---------- caramanchão: duas paredes de gravetos fincados, formando uma avenida ----------
def parede(x0, x1, base, alto, inclina, op):
    for k in range(int((x1 - x0) / 1.0)):
        x = x0 + k * 1.0 + random.uniform(-.8, .8)
        h = alto * (1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 1.6)) ** 2) + random.uniform(-6, 6)
        top = (x + inclina * h / alto + random.uniform(-3, 3), base - h)
        cor = GRAVETO if random.random() < .6 else GRAVETO_D
        G.curva([(x, base + random.uniform(-1, 2)), ((x + top[0]) / 2 + random.uniform(-2, 2), (base + top[1]) / 2), top], random.uniform(.8, 1.4), cor, op)
        G.curva([(x, base), ((x + top[0]) / 2, (base + top[1]) / 2), top], .35, INK, op * .7)
# chão da avenida, forrado de palha
G.add(f'<ellipse cx="270" cy="206" rx="40" ry="5" fill="{GRAVETO_D}" opacity=".8"/>')
parede(226, 262, 206, 84, 16, .95)   # parede da esquerda, inclinada para dentro
parede(280, 316, 206, 84, -16, .95)  # parede da direita
for _ in range(14):  # gravetos atravessados
    x = random.uniform(226, 312); y = random.uniform(140, 200)
    G.traco([(x, y), (x + random.uniform(-14, 14), y + random.uniform(-4, 4))], .9, GRAVETO_D, .8)

# ---------- objetos azuis espalhados ----------
def tampa(c, r):
    pts = [(c[0] + (r + (1.2 if i % 2 else 0)) * math.cos(i * math.pi / 10), c[1] + (r + (1.2 if i % 2 else 0)) * .45 * math.sin(i * math.pi / 10)) for i in range(20)]
    G.fill(pts, AZUL); G.contorno(pts, .8); G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r * .6:.1f}" ry="{r * .27:.1f}" fill="#7ab4ff"/>')
tampa((200, 214), 7); tampa((320, 214), 6)
G.add(f'<path d="M262,214 q14,-6 30,-2 q-14,6 -30,2z" fill="{AZUL}" stroke="{INK}" stroke-width=".7"/><path d="M262,214 L292,212" stroke="{INK}" stroke-width=".5"/>')
G.add(f'<rect x="166" y="210" width="18" height="5" rx="1.5" fill="{AZUL}" stroke="{INK}" stroke-width=".7" transform="rotate(-8 175 212)"/>')
for k in range(5):
    a = k * 72; c = (240 + 6 * math.cos(math.radians(a)), 220 + 3 * math.sin(math.radians(a)))
    G.add(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="4" ry="2.2" fill="#5a8ff0" stroke="{INK}" stroke-width=".5" transform="rotate({a} {c[0]:.1f} {c[1]:.1f})"/>')
G.add(f'<circle cx="240" cy="220" r="1.8" fill="{ACC}"/>')

# ---------- a ave ----------
cauda = forma([(150, 150), (164, 146), (204, 176), (198, 184), (176, 176)], 6)
peca(G, cauda, PENA, pontos=40, contorno=1.0, cruzada=False)
for k in range(4): G.curva([(160 + k * 2, 150 + k), (182 + k * 3, 166 + k * 3), (198, 178 + k)], .5, PENA_L, .7)
for x in (122, 138):  # pernas
    G.traco([(x, 168), (x - 2, 202)], 2.2, "#b9b47a"); G.traco([(x, 168), (x - 2, 202)], .5, INK, .6)
    for d in (-160, -20, 20): r = math.radians(d); G.traco([(x - 2, 202), (x - 2 + 7 * math.cos(r), 202 + 3 * math.sin(r) + 2)], 1.1, "#8e8a58")
corpo = forma([(96, 118), (112, 100), (140, 100), (164, 116), (170, 140), (158, 162), (132, 172), (108, 166), (94, 146)], 10)
peca(G, corpo, PENA, PENA_L, pontos=160, brilho=forma([(108, 108), (132, 104), (140, 120), (112, 130)], 6))
G.escamas(corpo, 5.6, 2.8, w=.6, op=.75, cor=PENA_L)
asa = forma([(120, 118), (150, 112), (170, 132), (166, 154), (146, 164), (124, 150)], 8)
G.fill(asa, "#181d3a")
for k in range(5): G.curva([(128 + k * 6, 124 + k * 2), (150 + k * 3, 140 + k * 3), (160 + k, 158)], .6, PENA_L, .8)
G.hachura(asa, -40, 1.8, luz(asa, (-.6, -.8)), .5, op=.5)
G.contorno(asa, 1.0)
cab = forma([(78, 96), (86, 80), (102, 74), (116, 82), (120, 98), (112, 112), (94, 116), (82, 110)], 10)
peca(G, cab, PENA, PENA_L, pontos=60, cruzada=False, brilho=forma([(88, 84), (102, 78), (106, 90), (92, 94)], 6))
G.escamas(cab, 4.2, 2.0, w=.5, op=.7, cor=PENA_L)
G.add(f'<circle cx="94" cy="90" r="4.2" fill="#8fb4ff" stroke="{INK}" stroke-width=".8"/><circle cx="94" cy="90" r="2" fill="#0b1224"/><circle cx="93" cy="89" r=".8" fill="{PAPER}"/>')
G.add(f'<path d="M80,92 Q70,94 64,99 Q72,102 82,100 Z" fill="#e7df9e" stroke="{INK}" stroke-width=".9"/><path d="M80,96 L66,99" stroke="{INK}" stroke-width=".5"/>')

G.salvar(OUT)
