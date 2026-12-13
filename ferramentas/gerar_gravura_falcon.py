#!/usr/bin/env python3
"""Gera img/jogos/arte/falcon-cloud-gravura.svg: um falcão-peregrino (Falco peregrinus) pousado no alto de uma
rocha, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço,
penas em meias-luas, peito barrado, o "bigode" preto, hachura no lado da sombra e pontilhado. Atrás, em creme e âmbar,
ilhas de nuvem ligadas entre si, uma delas em alerta e o tráfego desviado: o assunto do jogo (cloud e sistemas
distribuídos). Paleta do Falcon.cloud. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_falcon.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/falcon-cloud-gravura.svg"
INK, PAPER, AMBAR = "#0a1628", "#edf3fa", "#f2b44a"
DORSO, DORSO_L, DORSO_D, PEITO, BARRA, AMARELO = "#55657a", "#8696a9", "#2f3b4b", "#efe8da", "#3a3a3a", "#f0c23a"
ROCHA, ROCHA_L, ROCHA_D = "#6b6f78", "#9a9ea6", "#43464d"
G = Gravura((0, 0, 330, 250), INK, PAPER, seed=1771)
M = mascara(G, "fc", 230, 70, 190)

# ---------- fundo: ilhas de nuvem ligadas ----------
def nuvem(c, s):
    pts = []
    for k in range(9):
        a = math.pi + k * math.pi / 8
        r = s * (1 + .25 * math.sin(k * 2.3))
        pts.append((c[0] + math.cos(a) * r * 1.6, c[1] + math.sin(a) * r))
    pts += [(c[0] + s * 1.6, c[1] + s * .2), (c[0] - s * 1.6, c[1] + s * .2)]
    return pts
ilhas = [((196, 34), 10), ((262, 22), 12), ((304, 64), 10), ((238, 84), 11)]
f = ""
for c, s in ilhas:
    n = forma(nuvem(c, s), 6)
    f += f'<path d="{line(n)}Z"/><path d="M{c[0] - s},{c[1] + s * .4} l{s * .6},{s * 1.2} l{s * .8},0 l{s * .6},{-s * 1.2}" stroke-dasharray="1.5 2"/>'
G.add(f'<g fill="#1d3557" stroke="{PAPER}" stroke-width=".8" opacity=".55" {M}>{f}</g>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" stroke-dasharray="2 3" opacity=".45" {M}><path d="M214,34 L244,24 M280,26 L296,52 M290,70 L258,82 M220,84 L200,46"/></g>')
G.add(f'<g fill="none" stroke="{AMBAR}" stroke-width="1.2" opacity=".85" {M}><path d="M214,40 Q230,70 226,80"/><circle cx="304" cy="60" r="16" stroke-dasharray="3 2"/></g>')
G.add(f'<text x="304" y="64" font-family="monospace" font-size="10" fill="{AMBAR}" text-anchor="middle" opacity=".9">!</text>')

# ---------- rocha ----------
rocha = forma([(70, 250), (90, 200), (130, 184), (190, 180), (236, 194), (262, 226), (270, 250)], 6)
G.fill(rocha, ROCHA)
G.fill(forma([(96, 202), (130, 188), (188, 184), (170, 196), (120, 200)], 6), ROCHA_L, .7)
G.hachura(rocha, 30, 1.8, luz(rocha, (-.6, -.8)), .5, op=.55)
G.pontilhado(rocha, 260, lambda p: luz(rocha, (-.6, -.8))(p) ** 1.2)
for pts in ([(140, 190), (150, 214), (144, 240)], [(210, 192), (222, 216)], [(110, 210), (124, 230)]):
    G.curva(pts, .8, INK, .7)
G.contorno(rocha, 1.2)
for x in range(80, 260, 9):
    if random.random() < .4:
        G.curva([(x, 192 if 120 < x < 220 else 210), (x + 2, 184 if 120 < x < 220 else 202), (x - 1, 178 if 120 < x < 220 else 196)], .5, "#9ab07a", .6)

# ---------- cauda e asas dobradas ----------
cauda = forma([(186, 150), (204, 176), (214, 214), (204, 218), (190, 186), (176, 160)], 6)
G.fill(cauda, DORSO_D)
for k in range(5): G.traco([(186 + k * 1.2, 160 + k * 10), (206 - k * .6, 164 + k * 10)], .9, DORSO_L, .7)
G.contorno(cauda, 1.0)

# ---------- corpo ----------
corpo = forma([(130, 82), (150, 70), (176, 76), (196, 100), (206, 134), (200, 162), (182, 178), (156, 180), (136, 164), (126, 132), (124, 104)], 8)
G.fill(corpo, DORSO)
peito = forma([(126, 96), (140, 92), (152, 110), (160, 140), (164, 170), (156, 180), (136, 164), (126, 132)], 8)
G.fill(peito, PEITO)
for y in range(110, 178, 6):
    for x in range(128, 166, 6):
        if dentro((x, y), peito):
            G.add(f'<path d="M{x - 2},{y} q2,1.6 4,0" fill="none" stroke="{BARRA}" stroke-width=".9" opacity=".8"/>')
G.hachura(peito, 80, 1.6, luz(peito, (-1, -.2)), .6, op=.35)
asa = forma([(150, 84), (180, 88), (200, 112), (208, 146), (204, 178), (190, 190), (178, 168), (164, 130), (154, 104)], 8)
G.fill(asa, DORSO_D)
G.escamas(forma([(152, 86), (180, 90), (196, 110), (180, 128), (160, 112)], 6), 5, 2, w=.4, op=.55, cor=DORSO_L)
for k in range(6): G.curva([(168 + k * 4, 130 + k * 2), (180 + k * 3, 160 + k * 2), (186 + k * 2, 186)], .55, DORSO_L, .6)
G.hachura(asa, 50, 1.7, luz(asa, (-.3, -1)), .5, op=.45)
G.contorno(asa, 1.0)
G.contorno(corpo, 1.3)

# ---------- cabeça com bigode e bico ----------
cab = forma([(116, 66), (124, 50), (144, 44), (162, 52), (166, 70), (156, 86), (136, 92), (122, 88), (112, 78)], 8)
G.fill(cab, DORSO_D)
G.fill(forma([(120, 78), (132, 74), (142, 80), (146, 92), (128, 94), (118, 88)], 6), PEITO)
G.fill(forma([(130, 66), (142, 66), (146, 84), (140, 94), (134, 86)], 6), "#1a2028")
G.pelo(cab, 40, lambda p: 10, (2, 4), op=.45, w=.35, cor=DORSO_L)
G.contorno(cab, 1.2)
G.add(f'<circle cx="130" cy="62" r="5.4" fill="{AMARELO}" stroke="{INK}" stroke-width=".7"/><circle cx="130" cy="62" r="3.6" fill="#1a120a"/><circle cx="128.8" cy="60.8" r="1.1" fill="{PAPER}"/>')
G.add(f'<path d="M118,62 q-4,2 -6,6 l6,-1z" fill="{AMARELO}" stroke="{INK}" stroke-width=".6"/>')
G.add(f'<path d="M116,64 q-8,2 -12,8 q2,6 6,8 q-1,-5 4,-8 q4,-2 6,-4z" fill="#3b4a5c" stroke="{INK}" stroke-width=".8"/>')
# patas amarelas na rocha
for x in (148, 166):
    G.traco([(x, 176), (x - 2, 186)], 3.2, AMARELO); G.traco([(x, 176), (x - 2, 186)], .6, INK)
    for dx in (-7, -2, 4): G.curva([(x - 2, 186), (x - 2 + dx, 188), (x - 2 + dx * 1.2, 190)], 1.4, INK)

G.salvar(OUT)
