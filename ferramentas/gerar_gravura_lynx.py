#!/usr/bin/env python3
"""Gera img/jogos/arte/lynx-ai-gravura.svg: um lince-euroasiático (Lynx lynx) sentado, atento, no estilo das
gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo em traços curtos,
pintas, a barba das bochechas, os tufos das orelhas, hachura no lado da sombra e pontilhado. Atrás, em creme e lilás,
um balão de conversa com uma resposta e uma lupa que confere a fonte: o assunto do jogo (uso crítico de IA no
trabalho). Paleta do Lynx.ai. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_lynx.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, dentro, caixa

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/lynx-ai-gravura.svg"
INK, PAPER, LILAS = "#0b0c22", "#f1edfb", "#c3a6f2"
PELO, PELO_L, PELO_D, BRANCO, PRETO = "#c09466", "#e4c49a", "#7d5a38", "#f2eadc", "#2a221c"
G = Gravura((0, 0, 320, 250), INK, PAPER, seed=1758)
M = mascara(G, "lx", 240, 60, 170)

# ---------- fundo: conversa e conferência ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".5" {M}><path d="M196,14 h104 a6,6 0 0 1 6,6 v32 a6,6 0 0 1 -6,6 h-82 l-10,10 v-10 h-12 a6,6 0 0 1 -6,-6 v-32 a6,6 0 0 1 6,-6z"/>'
      '<path d="M204,28 h70 M204,36 h88 M204,44 h52" stroke-dasharray="3 2"/></g>')
G.add(f'<g fill="none" stroke="{LILAS}" opacity=".9" {M}><circle cx="282" cy="92" r="13" stroke-width="1.5"/><path d="M291,102 l12,12" stroke-width="3" stroke-linecap="round"/>'
      f'<path d="M276,92 l4,4 l8,-9" stroke-width="1.6" stroke-linecap="round"/></g>')
G.add(f'<g {M}><path d="M234,82 h28 M234,90 h20 M234,98 h24" stroke="{LILAS}" stroke-width="1.2" opacity=".55" stroke-dasharray="2 2"/></g>')

# ---------- chão de neve e rochas ----------
G.chao(10, 310, 232, 40, PAPER, .5)
for x in range(20, 300, 12):
    if random.random() < .4: G.curva([(x, 234), (x + 3, 226), (x + 1, 220)], .5, "#9ab09a", .5)

# ---------- cauda curta ----------
cauda = forma([(196, 212), (220, 206), (236, 214), (232, 224), (210, 226)], 6)
G.fill(cauda, PELO); G.fill(forma([(226, 208), (236, 214), (232, 224), (224, 224)], 4), PRETO); G.contorno(cauda, 1.0)

# ---------- corpo sentado ----------
corpo = forma([(112, 226), (104, 186), (110, 146), (132, 118), (166, 114), (196, 132), (212, 170), (214, 206), (198, 228), (156, 232)], 10)
sh = peca(G, corpo, PELO, pelo=340, dir_pelo=lambda p: 96 + (p[0] - 160) * .5, comp=(3, 7), pontos=280)
for _ in range(40):
    x0, x1, y0, y1 = caixa(corpo); p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, corpo) and p[0] > 130: G.add(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{random.uniform(1.4, 2.6):.1f}" ry="{random.uniform(1, 1.8):.1f}" fill="{PELO_D}" opacity=".85"/>')
peito = forma([(112, 216), (108, 184), (116, 152), (132, 140), (140, 176), (136, 214)], 8)
G.fill(peito, BRANCO); G.pelo(peito, 70, lambda p: 95, (3, 6), op=.4, w=.35, cor=PELO_L); G.contorno(peito, .8, INK, .6)
G.curva([(176, 160), (204, 176), (210, 204), (200, 222)], .8, INK, .55)
for x in (118, 146):
    pe = forma([(x - 10, 224), (x + 12, 224), (x + 14, 234), (x - 12, 234)], 4)
    G.fill(pe, PELO_L); G.contorno(pe, .9)
    for d in (-5, 1, 7): G.traco([(x + d, 228), (x + d, 234)], .5, INK, .6)
G.fill(forma([(130, 160), (146, 156), (150, 220), (138, 226)], 6), PELO, .0)

# ---------- cabeça com barba e tufos ----------
for pts, cor in ([[(140, 58), (148, 26), (162, 58)], PELO_D], [[(106, 62), (110, 28), (126, 56)], PELO]):
    o = forma(pts + [((pts[0][0] + pts[2][0]) / 2, pts[0][1] + 3)], 4)
    G.fill(o, cor); G.fill(forma([(pts[0][0] + 4, pts[0][1] - 1), (pts[1][0], pts[1][1] + 9), (pts[2][0] - 4, pts[2][1] - 1)], 4), BRANCO, .8)
    G.contorno(o, 1.0)
    G.traco([pts[1], (pts[1][0] + 1, pts[1][1] - 14)], 1.6, PRETO); G.traco([pts[1], (pts[1][0] + 3, pts[1][1] - 12)], .8, PRETO)
barba = forma([(90, 96), (98, 120), (110, 138), (130, 142), (152, 136), (168, 118), (172, 98), (162, 120), (130, 128), (100, 118)], 8)
G.fill(barba, BRANCO)
for p in catmull([(92, 100), (100, 124), (116, 140), (138, 142), (158, 132), (170, 104)], 4):
    G.traco([(p[0], p[1] - 4), (p[0] + random.uniform(-2, 2), p[1] + random.uniform(4, 8))], .6, PELO_D, .8)
cab = forma([(94, 76), (104, 56), (128, 48), (154, 52), (170, 72), (172, 100), (158, 120), (132, 126), (106, 120), (92, 100)], 8)
peca(G, cab, PELO, pelo=180, dir_pelo=lambda p: 180 + (p[1] - 90) * .4, comp=(2.5, 4.5), pontos=150, passo=1.8)
G.fill(forma([(108, 100), (124, 96), (132, 108), (128, 118), (112, 116)], 6), BRANCO, .9)
G.fill(forma([(134, 100), (152, 98), (160, 108), (150, 118), (136, 116)], 6), BRANCO, .9)
for c in ((116, 84), (148, 84)):
    G.add(f'<path d="M{c[0] - 7},{c[1]} q7,-7 14,0 q-7,6 -14,0z" fill="#d8b04a" stroke="{INK}" stroke-width=".9"/>')
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="1.6" ry="3.2" fill="{INK}"/><circle cx="{c[0] - 1.6}" cy="{c[1] - 1.4}" r=".8" fill="{PAPER}"/>')
    G.curva([(c[0] - 4, c[1] + 4), (c[0] - 2, c[1] + 12), (c[0] - 6, c[1] + 18)], .7, PRETO, .7)
G.add(f'<path d="M126,98 q6,-3 12,0 l-6,6z" fill="#b5786a" stroke="{INK}" stroke-width=".7"/>')
G.curva([(124, 110), (132, 112), (140, 110)], .8, INK, .8)
for k in range(4):
    G.curva([(118, 104 + k * 2), (100 - k * 2, 104 + k * 3), (82 - k * 3, 104 + k * 5)], .4, PAPER, .6)
    G.curva([(146, 104 + k * 2), (164 + k * 2, 104 + k * 3), (182 + k * 3, 104 + k * 5)], .4, PAPER, .6)

G.salvar(OUT)
