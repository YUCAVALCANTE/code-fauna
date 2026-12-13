#!/usr/bin/env python3
"""Gera img/jogos/arte/firefly-ino-gravura.svg: um vaga-lume (Photinus) pousado numa folha de capim, com a lanterna
acesa, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço,
hachura no lado da sombra, pontilhado, élitros com nervuras, escudo alaranjado e a luz do abdome. Atrás, em creme e
amarelo, uma protoboard com um LED, um resistor e fios: o assunto do jogo (Arduino, eletrônica e IoT).
Paleta do Firefly.ino. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_firefly.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/firefly-ino-gravura.svg"
INK, PAPER, LUZ = "#06140c", "#eef7e6", "#e8f060"
ELITRO, ELITRO_L, ESCUDO, ESCUDO_D, CAPIM, CAPIM_D = "#2b2a26", "#5a574e", "#e08a3c", "#a8561c", "#5f8f4a", "#3b6430"
G = Gravura((0, 0, 330, 240), INK, PAPER, seed=1880)
M = mascara(G, "ff", 240, 70, 180)

# ---------- fundo: protoboard, LED, resistor ----------
G.add(f'<g {M}><rect x="196" y="18" width="126" height="78" rx="4" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".45"/>'
      + "".join(f'<circle cx="{204 + i * 8}" cy="{y}" r=".9" fill="{PAPER}" opacity=".5"/>' for i in range(15) for y in (28, 36, 44, 70, 78, 86)) + '</g>')
G.add(f'<g fill="none" stroke-linecap="round" {M}><path d="M212,28 C212,8 260,8 260,36" stroke="#e8605a" stroke-width="1.6" opacity=".8"/>'
      f'<path d="M300,86 C300,110 244,110 244,78" stroke="#5fb0e8" stroke-width="1.6" opacity=".8"/>'
      f'<path d="M268,44 h-8 M284,44 h8" stroke="{PAPER}" stroke-width="1" opacity=".7"/></g>')
G.add(f'<g {M}><rect x="268" y="40" width="16" height="8" rx="3" fill="#c9a77a" stroke="{INK}" stroke-width=".6"/>'
      '<path d="M272,40 v8 M276,40 v8 M280,40 v8" stroke="#8a3a2a" stroke-width="1.2"/></g>')
G.add(f'<circle cx="236" cy="56" r="16" fill="{LUZ}" opacity=".14"/><path d="M230,70 v-12 a6,6 0 0 1 12,0 v12z" fill="{LUZ}" stroke="{INK}" stroke-width=".7" opacity=".95"/>'
      f'<path d="M233,70 v8 M239,70 v6" stroke="{PAPER}" stroke-width="1" opacity=".7"/>')
# vaga-lumes distantes
for _ in range(10):
    x, y = random.uniform(10, 320), random.uniform(10, 140)
    G.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(3, 6):.1f}" fill="{LUZ}" opacity=".1"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1" fill="{LUZ}" opacity=".8"/>')

# ---------- capim ----------
for x0, ang, L, cor in [(30, -70, 220, CAPIM_D), (80, -86, 200, CAPIM_D), (300, -100, 180, CAPIM_D)]:
    a = math.radians(ang); pts = [(x0, 240), (x0 + math.cos(a) * L * .5 + 10, 240 + math.sin(a) * L * .5), (x0 + math.cos(a) * L + 30, 240 + math.sin(a) * L)]
    G.traco(catmull(pts, 6), 4, cor, .8)
lam = forma([(40, 240), (90, 200), (160, 168), (240, 150), (310, 146), (314, 152), (240, 160), (162, 178), (96, 210), (54, 240)], 8)
G.fill(lam, CAPIM)
G.curva([(48, 240), (100, 204), (170, 172), (250, 154), (312, 149)], .6, INK, .6)
G.hachura(lam, -20, 1.4, lambda p: 1 if p[1] > 214 - p[0] * .25 else 0, .5, op=.45)
G.contorno(lam, 1.0)

# ---------- brilho da lanterna ----------
G.add(f'<defs><radialGradient id="ff-g" cx="234" cy="140" r="60" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{LUZ}" stop-opacity=".55"/><stop offset="1" stop-color="{LUZ}" stop-opacity="0"/></radialGradient></defs>')
G.add('<circle cx="234" cy="140" r="60" fill="url(#ff-g)"/>')

# ---------- pernas ----------
for pts in ([(150, 150), (142, 170), (140, 176)], [(172, 150), (174, 166), (168, 170)], [(196, 148), (208, 160), (214, 157)]):
    G.traco(pts, 2.2, INK); G.traco(pts, 1.2, ELITRO_L)

# ---------- abdome com lanterna ----------
abd = forma([(196, 126), (232, 122), (262, 130), (270, 142), (254, 152), (220, 154), (196, 148)], 8)
G.fill(abd, "#fbf6a8")
for k in range(4): G.curva([(214 + k * 12, 124), (216 + k * 12, 140), (214 + k * 12, 153)], .6, "#b4a43a", .9)
G.contorno(abd, 1.0)

# ---------- élitros (asas duras) ----------
eli = forma([(128, 118), (160, 104), (204, 104), (240, 114), (258, 128), (236, 136), (196, 140), (152, 140), (130, 132)], 8)
G.fill(eli, ELITRO)
G.fill(forma([(140, 112), (196, 106), (236, 116), (196, 116), (152, 120)], 6), ELITRO_L, .6)
for k in range(4): G.curva([(136, 120 + k * 4), (196, 110 + k * 6), (246, 122 + k * 3)], .45, PAPER, .35)
G.curva([(130, 132), (196, 140), (240, 136), (258, 128)], 1.4, LUZ, .8)
G.hachura(eli, -10, 1.6, luz(eli, (-.3, -1)), .55, op=.4, cor=PAPER, w=.3)
G.contorno(eli, 1.2)
G.curva([(130, 120), (190, 116), (244, 122)], .7, INK, .8)

# ---------- escudo (pronoto) e cabeça ----------
esc = forma([(104, 116), (116, 100), (138, 98), (146, 112), (142, 130), (122, 136), (106, 130)], 8)
G.fill(esc, ESCUDO); G.fill(oval((126, 114), 7, 9, 0), "#3a2216", .85)
G.hachura(esc, 40, 1.4, luz(esc, (-.4, -1)), .5, op=.5)
G.contorno(esc, 1.1)
cab = oval((100, 132), 9, 7, 0)
G.fill(cab, ELITRO); G.contorno(cab, .9)
G.add(f'<circle cx="96" cy="130" r="2.6" fill="#1a1a1a" stroke="{PAPER}" stroke-width=".4" stroke-opacity=".6"/>')
for base, ponta in [((98, 126), (66, 96)), ((102, 126), (80, 88))]:
    seg = catmull([base, ((base[0] + ponta[0]) / 2 + 4, (base[1] + ponta[1]) / 2), ponta], 8)
    G.traco(seg, 1.4, ELITRO); G.traco(seg, .4, INK)
    for p in seg[2::2]: G.traco([(p[0] - 1, p[1] + 1), (p[0] + 1, p[1] - 1)], .6, ELITRO_L)
for pts in ([(110, 134), (102, 164), (96, 196)], [(126, 136), (126, 166), (120, 184)]):
    G.traco(pts, 2.2, INK); G.traco(pts, 1.2, ELITRO_L)

G.salvar(OUT)
