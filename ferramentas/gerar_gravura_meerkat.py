#!/usr/bin/env python3
"""Gera img/jogos/arte/meerkat-bot-gravura.svg: um suricato (Suricata suricatta) de sentinela, de perfil, em pé sobre as
patas de trás, apoiado na cauda, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, pelo em traços curtos, hachura no lado da sombra e pontilhado. Atrás, em creme e laranja, um balão
de conversa, uma pilha de documentos e uma ferramenta ligados por fios: o assunto do jogo (aplicações de IA com busca
em documentos e ferramentas). Paleta do Meerkat.bot. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_meerkat.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca, tubo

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

# ---------- cauda: sai do quadril, desce até o chão e serve de apoio (ponta escura) ----------
cauda, _, _, _ = tubo([(166, 184), (184, 200), (204, 210), (232, 214), (252, 214)], [6, 5, 4, 3, 2])
peca(G, cauda, PELO, pontos=40, contorno=1.0, cruzada=False)
ponta, _, _, _ = tubo([(240, 214), (252, 214), (258, 214)], [2.6, 2.2, 1.4])
G.fill(ponta, ESCURO); G.contorno(ponta, .8)

# ---------- corpo de perfil, em pé, virado para a esquerda ----------
corpo = forma([(124, 70), (116, 96), (110, 136), (112, 172), (126, 196), (154, 200), (172, 184), (174, 148), (168, 104), (154, 74), (140, 62)], 10)
peca(G, corpo, PELO, pelo=480, dir_pelo=lambda p: 95, comp=(3, 6), pontos=300, fonte=(-.8, -.5))
barriga = forma([(122, 80), (134, 84), (136, 130), (134, 176), (124, 190), (114, 170), (113, 130), (117, 96)], 8)
G.fill(barriga, PELO_L, .8); G.pelo(barriga, 90, lambda p: 92, (2, 4), w=.4, op=.45, cor=PELO_D)
for k in range(7):  # faixas escuras atravessando o dorso
    y = 98 + k * 12
    G.curva([(170 - k * .3, y), (162, y + 3), (154, y + 4)], 1.1, PELO_D, .75)

# ---------- perna de trás dobrada (coxa) e pé apoiado no chão ----------
coxa = oval((150, 178), 22, 19, -20)
peca(G, coxa, PELO, pelo=120, dir_pelo=lambda p: 110, comp=(2.5, 5), pontos=120, contorno=1.0, cruzada=False)
pe = forma([(134, 194), (150, 196), (146, 206), (118, 210), (114, 206), (126, 200)], 6)
peca(G, pe, PELO, pontos=40, contorno=1.0, cruzada=False)
for k in range(4): G.traco([(116 + k * 3, 207), (112 + k * 3, 211)], .9, ESCURO)

# ---------- braços dobrados, com as mãos caídas na frente da barriga ----------
for esp, larg, cor, dx in (([(126, 110), (118, 116), (106, 118), (99, 126)], [4.6, 4.2, 3.6, 2.8], PELO_D, -7),
                           ([(139, 94), (134, 106), (128, 116), (114, 118), (106, 126)], [4.6, 5.6, 5, 3.8, 3], PELO, 0)):
    braco, _, _, _ = tubo(esp, larg, 10)
    braco = forma(braco[::3], 8)
    peca(G, braco, cor, pontos=40, contorno=1.0, cruzada=False)
    for k in range(4): G.traco([(101 + dx + k * 2.4, 128), (100 + dx + k * 2.4, 134)], .9, ESCURO)
# ombro arredondado, sem emenda com o corpo
ombro = oval((139, 94), 7.5, 6.5)
G.fill(ombro, PELO); G.pelo(ombro, 25, lambda p: 95, (2, 4), w=.4, op=.5)
G.curva([(132, 96), (134, 102), (133, 106)], .9, INK, .8)

# ---------- cabeça de perfil: focinho fino e pontudo, olheira escura, orelha pequena ----------
cab = forma([(92, 57), (100, 48), (114, 40), (128, 37), (141, 43), (146, 55), (140, 66), (126, 72), (110, 70), (97, 63)], 10)
peca(G, cab, PELO, PELO_L, pelo=150, dir_pelo=lambda p: 180, comp=(2, 4), pontos=80, passo=1.8, fonte=(-.6, -.8),
     brilho=forma([(108, 44), (126, 40), (128, 50), (110, 54)], 6))
G.fill(forma([(96, 62), (112, 66), (126, 70), (110, 70)], 4), PELO_L, .8)
olheira = oval((116, 51), 8, 5, -14)
G.fill(olheira, ESCURO)
G.add(f'<circle cx="117" cy="50.5" r="2.8" fill="#0a0604"/><circle cx="116" cy="49.5" r=".9" fill="{PAPER}"/>')
G.add(f'<ellipse cx="92.5" cy="57.5" rx="3.4" ry="2.6" fill="{ESCURO}"/>')
G.curva([(95, 61), (104, 64), (112, 64)], .6, INK, .7)
orelha = forma([(134, 46), (140, 44), (142, 52), (137, 54)], 4)
G.fill(orelha, ESCURO); G.contorno(orelha, .8)

G.salvar(OUT)
