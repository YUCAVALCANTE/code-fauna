#!/usr/bin/env python3
"""Gera img/jogos/arte/beaver-flow-gravura.svg: um castor (Castor canadensis) sentado num tronco à beira d'água,
roendo um galho, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a
traço, pelo em traços curtos, hachura no lado da sombra, pontilhado e a cauda chata com escamas em losango. Atrás, em
creme e azul, um fluxo de etapas ligadas por setas (origem, transformação, destino): o assunto do jogo (engenharia de
dados). Paleta do Beaver.flow. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_beaver.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/beaver-flow-gravura.svg"
INK, PAPER, AZUL = "#0b1a24", "#eef6fb", "#7cc0e6"
PELO, PELO_L, PELO_D = "#7d5536", "#a97c55", "#4f3320"
CAUDA, CAUDA_D = "#3b3430", "#26201d"
MADEIRA, MADEIRA_L, MADEIRA_D = "#9b7a55", "#c9a679", "#6b5038"
DENTE = "#e48a2a"
VB = (0, 0, 340, 240)
G = Gravura(VB, INK, PAPER, seed=1409)

# ---------- fundo: fluxo de dados ----------
G.add(f'<defs><radialGradient id="bf-fade" cx="190" cy="90" r="210" gradientUnits="userSpaceOnUse">'
      '<stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="bf-mask"><rect x="0" y="0" width="340" height="240" fill="url(#bf-fade)"/></mask>'
      f'<marker id="bf-seta" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{AZUL}"/></marker></defs>')
caixas = [(150, 18, 40, 22), (214, 18, 40, 22), (278, 18, 40, 22), (246, 66, 40, 22)]
f = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>' for x, y, w, h in caixas)
f += "".join(f'<path d="M{x + 6},{y + 8} h{w - 12} M{x + 6},{y + 14} h{w - 20}" stroke-dasharray="2 2"/>' for x, y, w, h in caixas)
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".38" mask="url(#bf-mask)">{f}</g>')
setas = [((190, 29), (212, 29)), ((254, 29), (276, 29)), ((298, 40), (276, 64))]
G.add(f'<g stroke="{AZUL}" stroke-width="1.1" opacity=".8" mask="url(#bf-mask)">' + "".join(
    f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" marker-end="url(#bf-seta)"/>' for a, b in setas) + '</g>')
G.add(f'<g fill="{AZUL}" opacity=".7" mask="url(#bf-mask)">' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x, y in [(158, 50), (166, 56), (176, 52), (186, 58), (196, 54)]) + '</g>')

# ---------- água ----------
for k in range(10):
    y = 212 + k * 3
    for _ in range(4):
        a = random.uniform(0, 320); L = random.uniform(20, 70)
        G.traco([(a, y), (a + L, y)], .6, PAPER if k % 3 else AZUL, .45 - k * .03)

# ---------- tronco ----------
tronco = forma([(20, 196), (60, 188), (280, 186), (320, 192), (322, 208), (284, 214), (60, 216), (20, 210)], 6)
G.fill(tronco, MADEIRA)
G.hachura(tronco, 0, 1.5, lambda p: 1 if p[1] > 204 else 0, .5, op=.5)
for _ in range(60):
    x = random.uniform(30, 300); y = random.uniform(190, 212)
    G.traco([(x, y), (x + random.uniform(8, 22), y + random.uniform(-.6, .6))], .45, MADEIRA_D, .8)
G.contorno(tronco, 1.1)
# ponta cortada com anéis
G.add(f'<ellipse cx="318" cy="200" rx="7" ry="11" fill="{MADEIRA_L}" stroke="{INK}" stroke-width="1"/>')
for r in (2, 4, 6): G.add(f'<ellipse cx="318" cy="200" rx="{r * .6:.1f}" ry="{r:.1f}" fill="none" stroke="{MADEIRA_D}" stroke-width=".5"/>')

# ---------- cauda chata com escamas ----------
cauda = forma([(226, 176), (262, 168), (300, 170), (322, 180), (318, 192), (290, 196), (250, 194), (226, 188)], 8)
G.fill(cauda, CAUDA)
G.hachura(cauda, 35, 3.2, lambda p: 1, .5, op=.6, cor=PAPER, w=.35)
G.hachura(cauda, -35, 3.2, lambda p: 1, .5, op=.6, cor=PAPER, w=.35)
G.hachura(cauda, 0, 1.4, lambda p: 1 if p[1] > 186 else 0, .5, op=.5)
G.contorno(cauda, 1.1)

# ---------- corpo ----------
corpo = forma([(108, 122), (118, 92), (144, 70), (180, 62), (218, 70), (246, 92), (262, 126), (260, 160), (244, 184), (208, 196),
               (160, 198), (124, 186), (106, 160)])
sh = luz(corpo, (-.5, -.85))
G.fill(corpo, PELO)
G.fill(forma([(140, 78), (180, 68), (214, 76), (200, 90), (160, 92)], 8), PELO_L, .7)
G.pelo(corpo, 420, lambda p: 70 + (p[0] - 180) * .35, (3, 7), op=.55, w=.42)
G.pelo(corpo, 120, lambda p: 70 + (p[0] - 180) * .35, (3, 6), escuro=lambda p: 1 - sh(p), op=.5, w=.38, cor=PELO_L)
G.hachura(corpo, -32, 2.0, sh, .55, op=.5)
G.pontilhado(corpo, 400, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.4)
# pata de trás, grande e espalmada
pe = forma([(176, 192), (214, 190), (236, 196), (232, 204), (180, 204)], 6)
G.fill(pe, PELO_D); G.contorno(pe, .9)
for x in (196, 208, 220, 230): G.traco([(x, 197), (x + 2, 204)], .5, PAPER, .5)
G.curva([(180, 140), (206, 150), (220, 176), (214, 192)], .8, INK, .55)

# ---------- cabeça ----------
cabeca = forma([(54, 112), (60, 94), (78, 80), (104, 76), (128, 84), (140, 104), (138, 128), (124, 142), (100, 148), (76, 146), (58, 134)], 8)
shh = luz(cabeca, (-.4, -.9))
G.fill(cabeca, PELO)
G.pelo(cabeca, 200, lambda p: 180 + (p[1] - 110) * .8, (2.5, 5), op=.55, w=.4)
G.hachura(cabeca, -30, 1.8, shh, .55, op=.5)
G.pontilhado(cabeca, 200, lambda p: shh(p) ** 1.4)
G.contorno(cabeca, 1.4)
# focinho, nariz, dentes laranja, bigode
G.fill(forma([(54, 110), (62, 102), (72, 108), (70, 124), (58, 128)], 6), PELO_D)
G.add(f'<path d="M54,104 q6,-6 12,-1 q-2,6 -8,7 q-4,-1 -4,-6z" fill="{INK}"/>')
G.add(f'<path d="M62,128 h9 v10 q-4.5,2 -9,0z" fill="{DENTE}" stroke="{INK}" stroke-width=".8"/><path d="M66.5,128 v10" stroke="{INK}" stroke-width=".5"/>')
for k in range(5):
    G.curva([(70, 116 + k * 1.5), (54 - k * 2, 112 + k * 3), (34 - k * 3, 112 + k * 5)], .4, PAPER, .6)
# olho e orelha
G.add(f'<circle cx="94" cy="98" r="3.4" fill="{INK}"/><circle cx="93" cy="96.8" r="1" fill="{PAPER}"/>')
orelha = oval((122, 84), 6, 5, -20)
G.fill(orelha, PELO_D); G.contorno(orelha, .9)
# ---------- galho roído, segurado pelas patas ----------
G.curva([(26, 178), (80, 162), (140, 146)], 5.5, MADEIRA)
G.curva([(26, 178), (80, 162), (140, 146)], .7, INK, .8)
G.curva([(26, 184), (80, 168), (140, 151)], .7, INK, .8)
G.add(f'<ellipse cx="26" cy="181" rx="2.6" ry="3.4" fill="{MADEIRA_L}" stroke="{INK}" stroke-width=".7"/>')
for x0, y0 in ((50, 172),):
    G.curva([(x0, y0), (x0 - 4, y0 - 14), (x0 - 12, y0 - 22)], .8, MADEIRA_D)
    pts = forma([(x0 - 12, y0 - 22), (x0 - 6, y0 - 34), (x0 - 18, y0 - 40), (x0 - 20, y0 - 28)], 6)
    G.fill(pts, "#6f9a6e"); G.traco([(x0 - 12, y0 - 22), (x0 - 18, y0 - 38)], .5, INK, .7); G.contorno(pts, .7)
# lascas roídas: madeira clara exposta
G.add(f'<path d="M70,166 q6,-4 12,-3 l-1,6 q-6,0 -11,3z" fill="{MADEIRA_L}" stroke="{INK}" stroke-width=".5"/>')

# patas da frente segurando o galho
for c in ((96, 158), (124, 150)):
    pata = oval(c, 8, 6, -20)
    G.fill(pata, PELO_D); G.contorno(pata, .9)
    for d in (-4, 0, 4): G.traco([(c[0] + d, c[1] - 4), (c[0] + d - 1, c[1] - 7)], .7, INK, .8)

G.salvar(OUT)
