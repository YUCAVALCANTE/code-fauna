#!/usr/bin/env python3
"""Gera img/jogos/arte/owl-bi-gravura.svg: um bufo-real (Bubo bubo) pousado num galho, de frente, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, penas em meias-luas e
em flechas no peito, disco facial, tufos das orelhas, hachura no lado da sombra e pontilhado. Atrás, em creme e ouro,
um painel com barras, uma linha de tendência e um gráfico de pizza: o assunto do jogo (Business Intelligence).
Paleta do Owl.bi. Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_owl.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, galho, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/owl-bi-gravura.svg"
INK, PAPER, OURO = "#0a0d18", "#f4ead6", "#e6b347"
PENA, PENA_L, PENA_D, DISCO = "#a9774a", "#d4a676", "#5e3c22", "#d9b98e"
G = Gravura((0, 0, 320, 250), INK, PAPER, seed=1758)
M = mascara(G, "ow", 240, 70, 180)

# ---------- fundo: painel de BI ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".42" {M}><rect x="200" y="14" width="114" height="92" rx="4"/>'
      '<path d="M208,96 H306 M208,96 V26"/></g>')
for i, h in enumerate((24, 38, 30, 52, 60)):
    G.add(f'<rect x="{214 + i * 14}" y="{96 - h}" width="9" height="{h}" fill="{PAPER if i != 4 else OURO}" opacity="{.35 if i != 4 else .8}" {M}/>')
G.add(f'<path d="M214,70 L228,62 L242,66 L256,48 L270,40" fill="none" stroke="{OURO}" stroke-width="1.2" opacity=".85" {M}/>')
G.add(f'<g {M}><circle cx="292" cy="44" r="13" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".5"/>'
      f'<path d="M292,44 L292,31 A13,13 0 0 1 304.4,48 Z" fill="{OURO}" opacity=".75"/></g>')

# ---------- galho ----------
galho(G, 10, 216, 316, 196, 14, "#5c4634", "#3a2c20")

# ---------- corpo ----------
corpo = forma([(112, 112), (128, 86), (160, 78), (192, 86), (208, 112), (212, 150), (204, 186), (184, 206), (160, 212), (136, 206), (116, 186), (108, 150)], 10)
sh = luz(corpo, (-.4, -.9))
G.fill(corpo, PENA)
peito = forma([(130, 120), (160, 114), (190, 120), (194, 160), (184, 196), (160, 204), (136, 196), (126, 160)], 8)
G.fill(peito, PENA_L)
for y in range(124, 200, 7):
    for x in range(132, 192, 8):
        xx = x + (4 if (y // 7) % 2 else 0)
        if dentro((xx, y), peito):
            G.add(f'<path d="M{xx},{y - 3} q1.2,3 0,6 q-1.2,-3 0,-6z" fill="{PENA_D}" stroke="{PENA_D}" stroke-width=".5" opacity=".8"/>')
            G.add(f'<path d="M{xx - 2.2},{y + .5} q2.2,1 4.4,0" fill="none" stroke="{PENA_D}" stroke-width=".45" opacity=".6"/>')
G.escamas(corpo, 5, 2, escuro=lambda p: 0 if dentro(p, peito) else .9, w=.4, op=.5, cor=PENA_D)
G.hachura(corpo, -30, 1.8, sh, .55, op=.5)
G.pontilhado(corpo, 300, lambda p: sh(p) ** 1.5)
# asas dos lados
for pts in ([(112, 116), (126, 120), (130, 170), (122, 204), (110, 190), (106, 150)], [(208, 116), (194, 120), (190, 170), (198, 204), (210, 190), (214, 150)]):
    a = forma(pts, 6); G.fill(a, PENA_D)
    for k in range(4): G.curva([(pts[1][0], 130 + k * 16), ((pts[1][0] + pts[4][0]) / 2, 140 + k * 16), (pts[4][0], 150 + k * 14)], .5, PENA_L, .7)
    G.contorno(a, 1.0)
G.contorno(corpo, 1.3)

# ---------- cabeça, disco facial, tufos ----------
cab = forma([(110, 66), (124, 46), (160, 38), (196, 46), (210, 66), (206, 96), (186, 112), (160, 116), (134, 112), (114, 96)], 8)
G.fill(cab, PENA)
for pts in ([(122, 52), (114, 18), (138, 44)], [(198, 52), (206, 18), (182, 44)]):
    t = forma(pts, 4); G.fill(t, PENA_D)
    for k in range(4): G.traco([pts[1], (pts[0][0] + (pts[2][0] - pts[0][0]) * k / 3, pts[0][1] - 2)], .5, PENA_L, .7)
    G.contorno(t, 1.0)
for c in ((140, 76), (180, 76)):
    d = oval(c, 22, 20, 0)
    G.fill(d, DISCO)
    G.pelo(d, 60, lambda p, c=c: math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])), (3, 7), op=.45, w=.4, cor=PENA_D)
G.escamas(cab, 4.5, 1.8, escuro=lambda p: .0 if math.dist(p, (140, 76)) < 22 or math.dist(p, (180, 76)) < 22 else .9, w=.35, op=.5, cor=PENA_D)
G.hachura(cab, -30, 1.8, luz(cab, (-.4, -.9)), .6, op=.45)
G.contorno(cab, 1.3)
for c in ((140, 76), (180, 76)):
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="10" fill="#f08a1c" stroke="{INK}" stroke-width="1.2"/>')
    for k in range(12):
        a = 2 * math.pi * k / 12
        G.traco([(c[0] + 6 * math.cos(a), c[1] + 6 * math.sin(a)), (c[0] + 9 * math.cos(a), c[1] + 9 * math.sin(a))], .4, "#a8520a", .9)
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="5.6" fill="{INK}"/><circle cx="{c[0] - 2.4}" cy="{c[1] - 2.4}" r="1" fill="{PAPER}"/>')
G.add(f'<path d="M154,92 q6,-4 12,0 l-6,14z" fill="#3a2a1a" stroke="{INK}" stroke-width=".8"/>')
G.curva([(124, 62), (140, 56), (156, 64)], .9, PENA_D); G.curva([(164, 64), (180, 56), (196, 62)], .9, PENA_D)
# garras no galho
for x in (146, 174):
    for d in (-6, -1, 4):
        G.add(f'<path d="M{x + d},{202} q2,6 0,10" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    G.add(f'<ellipse cx="{x}" cy="{202}" rx="9" ry="5" fill="{PENA_L}" stroke="{INK}" stroke-width=".8"/>')

G.salvar(OUT)
