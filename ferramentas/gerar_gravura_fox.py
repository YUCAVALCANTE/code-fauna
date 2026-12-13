#!/usr/bin/env python3
"""Gera img/jogos/arte/fox-fin-gravura.svg: uma raposa-vermelha (Vulpes vulpes) sentada, com a cauda enrolada na
frente das patas, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno
a traço, pelo em traços curtos, hachura no lado da sombra, pontilhado, peito e ponta da cauda brancos e patas pretas.
Atrás, em creme e laranja, a grade de uma planilha com uma coluna destacada e uma linha de projeção subindo: o assunto
do jogo (modelagem financeira). Paleta do Fox.fin. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_fox.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/fox-fin-gravura.svg"
INK, PAPER, LARANJA = "#0e1f19", "#f8f3e6", "#e08a4e"
PELO, PELO_L, PELO_D = "#c8662e", "#e59a5e", "#8a3f18"
BRANCO, BRANCO_S, PRETO = "#f6efe2", "#cfc4b0", "#2a201b"
VB = (0, 0, 340, 260)
G = Gravura(VB, INK, PAPER, seed=1677)

G.add(f'<defs><radialGradient id="ff-fade" cx="220" cy="90" r="200" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="ff-mask"><rect x="0" y="0" width="340" height="260" fill="url(#ff-fade)"/></mask></defs>')
# ---------- fundo: planilha e projeção ----------
cols = [196, 226, 256, 286, 316]; rows = [18, 34, 50, 66, 82, 98, 114]
f = [f'<path d="M{cols[0]},{y} H{cols[-1]}"/>' for y in rows] + [f'<path d="M{x},{rows[0]} V{rows[-1]}"/>' for x in cols]
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".32" mask="url(#ff-mask)">{"".join(f)}</g>')
G.add(f'<rect x="{cols[3]}" y="{rows[0]}" width="30" height="{rows[-1] - rows[0]}" fill="{LARANJA}" opacity=".12"/>')
G.add(f'<rect x="{cols[3]}" y="{rows[0]}" width="30" height="{rows[-1] - rows[0]}" fill="none" stroke="{LARANJA}" stroke-width="1" opacity=".7"/>')
G.add(f'<g stroke="{PAPER}" stroke-width="1.4" opacity=".35" stroke-linecap="round" mask="url(#ff-mask)">' +
      "".join(f'<path d="M{x + 6},{y + 8} h{random.randint(8, 18)}"/>' for x in cols[:-1] for y in rows[:-1]) + '</g>')
proj = [(200, 108), (228, 100), (256, 92), (286, 72), (314, 50)]
G.add(f'<path d="{line(proj)}" fill="none" stroke="{LARANJA}" stroke-width="1.3" stroke-dasharray="3 2" opacity=".85"/>')
G.add(f'<g fill="{LARANJA}" opacity=".9">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.2"/>' for x, y in proj) + '</g>')

# ---------- chão ----------
G.chao(20, 330, 246, 40, PAPER, .4)
for x in range(30, 330, 11):
    if random.random() < .5:
        h = random.uniform(4, 9)
        G.curva([(x, 248), (x + random.uniform(-2, 2), 248 - h / 2), (x + random.uniform(-3, 3), 248 - h)], .5, PAPER, .4)

# ---------- corpo sentado e anca ----------
corpo = forma([(148, 112), (170, 98), (198, 104), (218, 128), (232, 164), (240, 200), (236, 228), (216, 242), (178, 246), (148, 240),
               (134, 214), (136, 176), (140, 140)])
sh = luz(corpo, (-.5, -.85))
G.fill(corpo, PELO)
G.fill(forma([(170, 104), (196, 108), (214, 132), (200, 140), (180, 124)], 8), PELO_L, .7)
G.pelo(corpo, 380, lambda p: 95 + (p[0] - 180) * .5, (3, 7), op=.5, w=.42)
G.hachura(corpo, -30, 2.0, sh, .55, op=.5)
G.pontilhado(corpo, 380, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.4)
anca = oval((212, 208), 26, 30, -20)
G.curva([(196, 184), (214, 176), (232, 190), (238, 214)], .9, INK, .6)
# patas de trás, pretas, aparecendo embaixo
for x in (204, 226):
    p = forma([(x - 8, 236), (x + 8, 236), (x + 10, 246), (x - 10, 246)], 4)
    G.fill(p, PRETO); G.contorno(p, .8)

# ---------- patas da frente com "meias" pretas ----------
for x in (146, 162):
    perna = forma([(x - 6, 196), (x + 6, 196), (x + 6, 238), (x + 9, 246), (x - 8, 246), (x - 6, 236)], 4)
    G.fill(perna, PELO_D)
    meia = forma([(x - 6, 216), (x + 6, 216), (x + 6, 238), (x + 9, 246), (x - 8, 246), (x - 6, 236)], 4)
    G.fill(meia, PRETO)
    G.hachura(perna, 80, 1.4, lambda p, x=x: 1 if p[0] > x else 0, .5, op=.45)
    G.contorno(perna, .9)
    for d in (-4, 0, 4): G.traco([(x + d, 242), (x + d, 246)], .5, PAPER, .5)

# ---------- peito branco ----------
peito = forma([(144, 112), (160, 118), (168, 148), (164, 186), (154, 214), (140, 204), (136, 172), (138, 138)], 8)
G.fill(peito, BRANCO)
G.pelo(peito, 140, lambda p: 92, (3, 6), op=.45, w=.38, cor=BRANCO_S)
G.hachura(peito, 70, 1.8, luz(peito, (-1, -.3)), .6, op=.3)
G.contorno(peito, .9, INK, .7)

# ---------- cauda enrolada na frente, com ponta branca ----------
cauda = forma([(228, 214), (254, 224), (262, 242), (238, 256), (186, 258), (136, 256), (104, 250), (100, 238), (122, 234),
               (160, 238), (200, 236), (220, 228)], 8)
shc = luz(cauda, (-.2, -1))
G.fill(cauda, PELO)
ponta = [p for p in cauda if p[0] < 132]
ponta = forma([(132, 236), (104, 238), (98, 244), (104, 252), (132, 256)], 6)
G.fill(ponta, BRANCO)
G.pelo(cauda, 260, lambda p: 180 + (p[1] - 246) * 1.5, (4, 9), op=.5, w=.42)
G.pelo(ponta, 50, lambda p: 180, (4, 8), op=.45, w=.38, cor=BRANCO_S)
G.hachura(cauda, -10, 1.6, shc, .55, op=.5)
G.contorno(cauda, 1.3)

# ---------- cabeça ----------
cab = forma([(118, 62), (134, 52), (154, 54), (168, 68), (172, 88), (162, 106), (142, 114), (120, 110), (98, 102), (80, 98),
             (74, 92), (88, 84), (104, 74)], 8)
shh = luz(cab, (-.3, -.9))
G.fill(cab, PELO)
G.pelo(cab, 200, lambda p: 190 + (p[1] - 80) * .6, (2.5, 5), op=.5, w=.4)
G.hachura(cab, -30, 1.8, shh, .58, op=.5)
G.pontilhado(cab, 160, lambda p: shh(p) ** 1.5)
boca = forma([(78, 96), (100, 100), (124, 108), (146, 112), (156, 104), (134, 100), (108, 94), (88, 92)], 8)
G.fill(boca, BRANCO); G.pelo(boca, 40, lambda p: 170, (2, 4), op=.4, w=.35, cor=BRANCO_S)
G.contorno(cab, 1.4)
# orelhas
for pts, cor in ([[(150, 56), (162, 22), (172, 64)], PELO_D], [[(132, 54), (138, 18), (154, 52)], PELO]):
    o = forma(pts + [((pts[0][0] + pts[2][0]) / 2, pts[0][1] + 4)], 4)
    G.fill(o, cor)
    dentro_o = forma([(pts[0][0] + 4, pts[0][1] - 2), (pts[1][0] + .5, pts[1][1] + 8), (pts[2][0] - 5, pts[2][1] - 4)], 4)
    G.fill(dentro_o, PRETO, .8)
    G.pelo(dentro_o, 14, lambda p: 80, (3, 5), op=.6, w=.35, cor=BRANCO)
    G.contorno(o, 1.1)
# focinho, nariz, olho âmbar
G.add(f'<ellipse cx="77" cy="91" rx="4" ry="3.2" fill="{PRETO}"/><circle cx="76" cy="90" r=".9" fill="{PAPER}" opacity=".6"/>')
G.curva([(80, 97), (96, 100), (110, 101)], .7, INK, .8)
for k in range(4): G.curva([(92, 92 + k * 1.6), (76 - k * 2, 88 + k * 3), (60 - k * 3, 86 + k * 5)], .4, PAPER, .55)
G.add(f'<path d="M110,72 q8,-6 16,0 q-8,5 -16,0z" fill="#e0a43a" stroke="{INK}" stroke-width=".9"/>')
G.add(f'<ellipse cx="118" cy="72" rx="1.2" ry="2.6" fill="{INK}"/><circle cx="116.6" cy="70.8" r=".7" fill="{PAPER}"/>')
G.curva([(106, 70), (100, 76), (94, 84)], .8, PRETO, .7)

G.salvar(OUT)
