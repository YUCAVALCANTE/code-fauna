#!/usr/bin/env python3
"""Gera img/jogos/arte/penguin-money-gravura.svg: um pinguim-rei (Aptenodytes patagonicus) de pé sobre um bloco de
gelo, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço,
penas curtas, hachura no lado da sombra, pontilhado e a mancha laranja da orelha. Atrás, em creme e âmbar, um gráfico
de crescimento e pilhas de moedas: o assunto do jogo (educação financeira). Paleta do Penguin.money.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_penguin.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/penguin-money-gravura.svg"
INK, PAPER, OURO, OURO_D = "#0b1823", "#eef5f8", "#e8a33d", "#b4761f"
DORSO, DORSO_L, DORSO_D = "#3a4a5a", "#5c6f82", "#232f3b"
BRANCO, BRANCO_S = "#f4f1e8", "#c9cdd0"
GELO, GELO_D, AGUA = "#cfe3ec", "#8fb3c4", "#2a5a7a"
VB = (0, 6, 320, 280)
G = Gravura(VB, INK, PAPER, seed=33)

# ---------- fundo: gráfico subindo e moedas ----------
G.add(f'<defs><radialGradient id="pm-fade" cx="170" cy="130" r="200" gradientUnits="userSpaceOnUse">'
      '<stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="pm-mask"><rect x="0" y="6" width="320" height="280" fill="url(#pm-fade)"/></mask></defs>')
grade = "".join(f'<path d="M14,{y} H306" stroke-dasharray="1 4"/>' for y in range(40, 220, 26))
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".3" mask="url(#pm-mask)">{grade}</g>')
serie = [(16, 196), (46, 184), (70, 190), (98, 164), (126, 170), (154, 140), (190, 128), (216, 104), (240, 110), (268, 72), (300, 44)]
G.add(f'<path d="{line(serie)}" fill="none" stroke="{OURO}" stroke-width="1.3" opacity=".7" mask="url(#pm-mask)"/>')
G.add(f'<g fill="{OURO}" opacity=".8" mask="url(#pm-mask)">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.2"/>' for x, y in serie[::2]) + '</g>')
G.add(f'<path d="M292,40 l10,2 -4,9" fill="none" stroke="{OURO}" stroke-width="1.3" opacity=".8" stroke-linejoin="round"/>')

def pilha(x, base, n):
    for k in range(n):
        y = base - k * 6
        G.add(f'<path d="M{x - 13},{y} v-5 a13,4 0 0 1 26,0 v5 a13,4 0 0 1 -26,0z" fill="{OURO}" stroke="{INK}" stroke-width=".8"/>')
        G.add(f'<path d="M{x - 13},{y - 5} a13,4 0 0 0 26,0" fill="none" stroke="{INK}" stroke-width=".6"/>')
        for dx in range(-10, 12, 4): G.traco([(x + dx, y - 3 + abs(dx) * .02), (x + dx, y + 2.6 - abs(dx) * .08)], .4, OURO_D, .9)
    y = base - n * 6
    G.add(f'<ellipse cx="{x}" cy="{y + 1}" rx="13" ry="4" fill="#f4c26a" stroke="{INK}" stroke-width=".8"/>')
    G.add(f'<ellipse cx="{x}" cy="{y + 1}" rx="8" ry="2.2" fill="none" stroke="{OURO_D}" stroke-width=".6"/>')

# ---------- água e gelo ----------
for k in range(7):
    y = 262 + k * 3.2
    G.traco([(10 + k * 6, y), (310 - k * 8, y)], .6, PAPER, .35 - k * .03)
gelo = forma([(56, 246), (96, 234), (210, 232), (262, 242), (270, 254), (240, 264), (80, 266), (48, 258)], 6)
G.fill(gelo, GELO)
G.fill(forma([(56, 250), (80, 254), (240, 256), (268, 252), (240, 264), (80, 266), (48, 258)], 6), GELO_D)
G.hachura(gelo, 8, 1.6, lambda p: 1 if p[1] > 252 else 0, .5, op=.45)
G.traco([(100, 240), (130, 246)], .6, INK, .5); G.traco([(190, 238), (226, 246)], .6, INK, .5)
G.contorno(gelo, 1.1)
pilha(236, 240, 4); pilha(262, 246, 2); pilha(84, 246, 1)

# ---------- pinguim ----------
corpo = forma([(118, 44), (136, 32), (158, 34), (172, 50), (176, 76), (186, 112), (196, 152), (200, 192), (194, 226), (178, 246),
               (150, 254), (122, 250), (104, 236), (96, 206), (98, 166), (106, 122), (112, 88), (112, 64)])
G.fill(corpo, DORSO)
G.fill(forma([(150, 40), (166, 46), (172, 70), (164, 66), (154, 52)], 6), DORSO_L, .7)
shd = luz(corpo, (-.9, -.4))
cabeca = forma([(118, 44), (136, 32), (158, 34), (172, 50), (174, 72), (160, 90), (136, 96), (114, 90), (112, 64)], 8)
G.fill(cabeca, "#1b232c")
G.pelo(cabeca, 60, lambda p: 20, (2, 3.5), op=.35, w=.35, cor=PAPER)
G.escamas(corpo, 5, 1.9, escuro=lambda p: .0 if dentro(p, cabeca) else .55, w=.32, op=.22, cor=PAPER)
G.hachura(corpo, -60, 1.9, shd, .55, op=.55)
G.pontilhado(corpo, 300, lambda p: shd(p) ** 1.5)
# frente branca, com amarelo no alto do peito
frente = forma([(112, 86), (124, 92), (132, 124), (136, 170), (146, 214), (164, 244), (150, 254), (122, 250), (104, 236),
                (96, 206), (98, 166), (106, 122)], 8)
G.fill(frente, BRANCO)
G.fill(forma([(112, 86), (124, 92), (128, 112), (120, 124), (106, 118)], 6), "#f6d58a")
shb = luz(frente, (-1, -.3))
G.hachura(frente, 75, 2.0, shb, .55, op=.35)
G.pontilhado(frente, 260, lambda p: shb(p) ** 1.4, op=.4)
G.escamas(frente, 6, 2.2, escuro=lambda p: .5, w=.3, op=.25, cor=INK)
G.curva([(124, 92), (132, 124), (136, 170), (146, 214), (164, 244)], .8, INK, .55)
# mancha laranja da orelha, em vírgula
orelha = forma([(140, 50), (150, 54), (148, 70), (138, 86), (126, 94), (128, 80), (136, 66)], 8)
G.fill(orelha, OURO); G.hachura(orelha, 50, 1.4, lambda p: 1 if p[0] > 140 else 0, .5, op=.45); G.contorno(orelha, .8)
# asa (nadadeira) com borda clara
asa = forma([(160, 108), (176, 114), (188, 156), (188, 196), (180, 210), (170, 196), (164, 154)], 8)
G.fill(asa, DORSO_D)
G.curva([(166, 120), (172, 160), (180, 206)], 1.2, BRANCO_S, .8)
G.hachura(asa, 70, 1.6, lambda p: 1, .5, op=.4)
G.contorno(asa, 1.0)
G.contorno(corpo, 1.5)
# bico longo e fino, com faixa laranja embaixo
bico = forma([(116, 60), (96, 66), (76, 74), (78, 77), (100, 74), (118, 72)], 6)
G.fill(bico, "#2a2f36"); G.fill(forma([(114, 70), (96, 72), (82, 76), (98, 75.5), (116, 74)], 4), OURO)
G.contorno(bico, .8)
# olho
G.add(f'<circle cx="128" cy="58" r="2.4" fill="{INK}"/><circle cx="127.4" cy="57.2" r=".8" fill="{PAPER}"/>')
G.curva([(122, 56), (128, 53), (134, 56)], .5, PAPER, .5)
# pés
for x in (128, 156):
    G.add(f'<path d="M{x - 10},{252} q4,-6 12,-5 q8,1 10,6 q-11,3 -22,-1z" fill="#3a3030" stroke="{INK}" stroke-width=".8"/>')

G.salvar(OUT)
