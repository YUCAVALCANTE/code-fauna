#!/usr/bin/env python3
"""Gera img/jogos/arte/meerkat-bot-gravura.svg: um suricato (Suricata suricatta) de sentinela, em pé sobre as patas de
trás, apoiado na cauda, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, pelo em traços curtos, hachura no lado da sombra e pontilhado. Atrás, em creme e laranja, um balão
de conversa, uma pilha de documentos e uma ferramenta ligados por fios: o assunto do jogo (aplicações de IA com busca
em documentos e ferramentas). Paleta do Meerkat.bot. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_meerkat.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/meerkat-bot-gravura.svg"
INK, PAPER, ACC = "#140e1c", "#fbf0e4", "#ff9a52"
PELO, PELO_L, PELO_D, ESCURO = "#c49a64", "#ecd3a8", "#7d5a34", "#2a1d14"
G = Gravura((0, 0, 320, 250), INK, PAPER, seed=3701)
M = mascara(G, "mk", 230, 80, 170)

# ---------- fundo: conversa, documentos e ferramenta ligados ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width="1" opacity=".55" {M}>'
      '<path d="M206,22 h70 a8,8 0 0 1 8,8 v24 a8,8 0 0 1 -8,8 h-48 l-12,10 v-10 h-10 a8,8 0 0 1 -8,-8 v-24 a8,8 0 0 1 8,-8z"/>'
      '<path d="M214,34 h52 M214,44 h38"/>'
      '<rect x="250" y="96" width="34" height="42" rx="2"/><rect x="244" y="102" width="34" height="42" rx="2"/>'
      '<path d="M250,112 h22 M250,120 h22 M250,128 h14"/>'
      '<path d="M246,64 C246,80 262,84 262,96" stroke-dasharray="3 3"/><path d="M214,72 C200,100 210,150 196,170" stroke-dasharray="3 3"/></g>')
dentes = "".join(f'<rect x="193.5" y="164" width="5" height="6" rx="1" transform="rotate({k * 45} 196 176)"/>' for k in range(8))
G.add(f'<g {M}><g fill="{ACC}">{dentes}</g><circle cx="196" cy="176" r="9" fill="{ACC}"/><circle cx="196" cy="176" r="3.6" fill="#2a1f3a"/></g>')

# ---------- monte de areia ----------
monte = forma([(20, 236), (60, 214), (150, 206), (232, 214), (280, 236)], 8)
G.fill(monte, "#8c6a3e"); G.hachura(monte, 10, 1.8, lambda p: 1 if p[1] > 222 else 0, .5, op=.5)
G.pontilhado(monte, 160, lambda p: .7, op=.5); G.contorno(monte, 1.0)
G.chao(10, 300, 236, 30, PAPER, .4)

# ---------- cauda: apoio de tripé, fina, com a ponta escura ----------
cauda = forma([(150, 184), (160, 186), (178, 204), (196, 214), (210, 214), (210, 218), (192, 220), (172, 210), (152, 194)], 8)
peca(G, cauda, PELO, pontos=50, contorno=1.0, cruzada=False)
G.fill(forma([(196, 213), (212, 213), (212, 219), (196, 220)], 4), ESCURO); G.contorno(forma([(196, 213), (212, 213), (212, 219), (196, 220)], 4), .8)

# ---------- patas de trás ----------
for x0, d in ((104, -1), (148, 1)):
    pe = forma([(x0, 186), (x0 + 16, 186), (x0 + 18, 206), (x0 + 12 + d * 8, 214), (x0 - 4 + d * 8, 214), (x0 - 2, 200)], 6)
    peca(G, pe, PELO, pontos=60, contorno=1.0, cruzada=False)
    for k in range(4): G.traco([(x0 + d * 8 - 2 + k * 4, 212), (x0 + d * 8 - 3 + k * 4, 216)], 1, ESCURO)

# ---------- corpo em pé ----------
corpo = forma([(108, 92), (128, 80), (150, 84), (166, 108), (172, 150), (166, 186), (146, 200), (116, 200), (98, 184), (94, 146), (98, 112)], 10)
peca(G, corpo, PELO, pelo=520, dir_pelo=lambda p: 92 + (p[0] - 132) * .6, comp=(3, 6), pontos=320)
barriga = forma([(118, 104), (140, 102), (152, 130), (150, 176), (134, 192), (116, 180), (110, 140)], 8)
G.fill(barriga, PELO_L, .75); G.pelo(barriga, 140, lambda p: 95, (2, 4), w=.4, op=.45, cor=PELO_D)
# listras escuras nos flancos
for k in range(5):
    y = 112 + k * 14
    G.curva([(98, y + 6), (104, y), (110, y - 2)], .9, PELO_D, .7)
    G.curva([(168, y + 6), (162, y), (156, y - 2)], .9, PELO_D, .7)

# ---------- braços dobrados na frente do peito ----------
for s in (1, -1):
    bx = 132 + s * 14
    braco = forma([(bx - 7 * s, 104), (bx + 6 * s, 106), (bx + 6 * s, 126), (bx + 2 * s, 134), (bx - 8 * s, 132), (bx - 8 * s, 118)], 6)
    peca(G, braco, PELO, pontos=40, contorno=1.0, cruzada=False)
    for k in range(4): G.traco([(bx - 6 * s + k * 3 * s, 132), (bx - 6 * s + k * 3 * s, 138)], .9, ESCURO)

# ---------- cabeça: focinho pontudo, olheiras escuras, orelhas em meia-lua ----------
for s in (1, -1):
    o = oval((132 + s * 20, 46), 5, 6, 20 * s)
    G.fill(o, ESCURO); G.contorno(o, .8)
cab = forma([(110, 50), (118, 34), (132, 30), (146, 34), (154, 50), (150, 66), (140, 80), (132, 86), (124, 80), (114, 66)], 10)
peca(G, cab, PELO, PELO_L, pelo=160, dir_pelo=lambda p: 90 + (p[0] - 132) * 2, comp=(2, 4), pontos=80, passo=1.8,
     brilho=forma([(118, 40), (132, 34), (134, 50), (120, 54)], 6))
G.fill(forma([(124, 60), (140, 60), (138, 76), (132, 84), (126, 76)], 6), PELO_L, .8)
for s in (1, -1):
    olheira = oval((132 + s * 9, 52), 6.5, 5, -18 * s)
    G.fill(olheira, ESCURO)
    G.add(f'<circle cx="{132 + s * 9:.1f}" cy="52" r="2.6" fill="#0a0604"/><circle cx="{131 + s * 9:.1f}" cy="51" r=".9" fill="{PAPER}"/>')
G.add(f'<ellipse cx="132" cy="80" rx="3.6" ry="2.6" fill="{ESCURO}"/>')
G.curva([(132, 83), (132, 86)], .7, INK, .8)
G.curva([(128, 87), (132, 86), (136, 87)], .6, INK, .7)
G.curva([(122, 34), (132, 31), (142, 34)], .7, PELO_D, .6)

G.salvar(OUT)
