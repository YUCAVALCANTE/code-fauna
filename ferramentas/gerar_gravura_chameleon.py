#!/usr/bin/env python3
"""Gera img/jogos/arte/chameleon-product-gravura.svg: um camaleão-pantera (Furcifer pardalis), o mascote do jogo, num
galho, com a cauda enrolada, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, escamas miúdas, hachura no lado da sombra, pontilhado, a crista baixa do focinho, o olho em torre, as
barras verticais e a faixa clara do flanco. Atrás, discreto, em creme e verde-água, um quadro de hipóteses, um funil de
conversão e um teste A/B: o assunto do jogo (gestão de produto digital). Paleta do Chameleon.product. Desenho original,
feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_chameleon.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo, galho, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/chameleon-product-gravura.svg"
INK, PAPER, AGUA = "#0e0b24", "#f4f1ff", "#7ad0b8"
VERDE, VERDE_L, VERDE_D, AMARELO, LARANJA = "#4fb39a", "#a8e6d2", "#25685a", "#e8894a", "#d0533f"
CLARO = "#eef3e6"
G = Gravura((0, 0, 340, 240), INK, PAPER, seed=1768)
M = mascara(G, "ch", 250, 70, 180)

# ---------- fundo: quadro de hipóteses, funil e teste A/B ----------
# cartões de hipótese (H1, H2, H3) presos no quadro, com linhas de texto
notas = [(272, 14, PAPER, "H1"), (304, 20, AGUA, "H2"), (280, 50, PAPER, "H3")]
f = "".join(f'<g transform="rotate({random.uniform(-6, 6):.1f} {x + 13} {y + 13})"><rect x="{x}" y="{y}" width="26" height="26" rx="2" fill="{c}" fill-opacity=".14" stroke="{c}"/>'
            f'<text x="{x + 4}" y="{y + 9}" font-family="monospace" font-size="6" fill="{c}" stroke="none">{h}</text>'
            f'<path d="M{x + 4},{y + 15} h17 M{x + 4},{y + 20} h12" stroke-dasharray="2 1.5"/></g>' for x, y, c, h in notas)
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".6" {M}>{f}</g>')
# funil de conversão: quatro faixas que estreitam, com a taxa ao lado
fun = ""
for k, (w, t) in enumerate([(56, "100"), (42, "38"), (28, "12"), (16, "4")]):
    y = 16 + k * 15
    fun += (f'<path d="M{218 - w / 2},{y} h{w} l-5,12 h-{w - 10} z" fill="{AGUA if k == 3 else PAPER}" fill-opacity="{.3 if k == 3 else .1}"/>'
            f'<text x="{218 + w / 2 + 3}" y="{y + 9}" font-family="monospace" font-size="6" fill="{PAPER}" stroke="none">{t}</text>')
G.add(f'<g stroke="{PAPER}" stroke-width=".8" opacity=".6" {M}>{fun}</g>')
G.add(f'<g {M}><rect x="226" y="96" width="30" height="20" rx="3" fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".6"/><rect x="270" y="96" width="30" height="20" rx="3" fill="{AGUA}" fill-opacity=".25" stroke="{AGUA}" stroke-width="1.1" opacity=".9"/>'
      f'<text x="241" y="110" font-family="monospace" font-size="10" fill="{PAPER}" text-anchor="middle" opacity=".7">A</text><text x="285" y="110" font-family="monospace" font-size="10" fill="{AGUA}" text-anchor="middle">B</text></g>')

# ---------- galho com folhas ----------
galho(G, 4, 196, 336, 168, 12, "#5a4636", "#3a2c22")
for c, L, a in [((300, 170), 30, -60), ((310, 168), 26, -20), ((40, 194), 28, 200)]:
    folha(G, c, L, a, "#4f8a5c", INK)

# ---------- cauda enrolada ----------
esp = [(236, 150), (260, 158), (280, 172), (290, 192), (284, 210), (268, 214), (260, 202), (268, 194), (276, 200)]
pol, sp, l1, l2 = tubo(esp, [12, 9, 7, 5.5, 4.2, 3.2, 2.4, 1.6, .6])
G.fill(pol, VERDE)
for i in range(0, len(sp) - 4, 4): G.traco([l1[i], l2[i]], .5, VERDE_D, .7)
G.hachura(pol, 40, 1.6, luz(pol, (-.5, -.8)), .55, op=.5)
G.contorno(pol, 1.1)

# ---------- patas (pinça) ----------
def pata(o, j, m):
    G.traco([o, j, m], 6, INK); G.traco([o, j, m], 4.4, VERDE_D)
    G.add(f'<path d="M{m[0] - 5},{m[1] + 2} q5,-6 10,0" fill="none" stroke="{INK}" stroke-width="3"/><path d="M{m[0] - 5},{m[1] + 2} q5,-6 10,0" fill="none" stroke="{VERDE_D}" stroke-width="1.6"/>')
pata((214, 150), (226, 164), (222, 180)); pata((138, 146), (124, 164), (132, 186))

# ---------- corpo achatado com faixas de cor ----------
corpo = forma([(110, 116), (132, 88), (168, 76), (206, 82), (236, 104), (244, 134), (232, 156), (196, 166), (156, 164), (124, 152), (108, 136)], 10)
sh = luz(corpo, (-.4, -.9))
G.fill(corpo, VERDE)
from gravura_base import poly
G.add(f'<defs><clipPath id="ch-corpo"><path d="{poly(corpo)}"/></clipPath></defs><g clip-path="url(#ch-corpo)">')
for k, cor in enumerate((AMARELO, LARANJA, AMARELO, LARANJA)):
    x = 150 + k * 22
    G.fill(forma([(x - 6, 70), (x + 4, 70), (x + 8, 120), (x + 2, 172), (x - 6, 172), (x - 2, 120)], 6), cor, .5)
# faixa clara do flanco, típica do camaleão-pantera
G.fill(forma([(118, 138), (150, 134), (190, 136), (226, 132), (238, 138), (222, 146), (186, 146), (150, 146), (122, 148)], 8), CLARO, .75)
G.add('</g>')
G.fill(forma([(130, 92), (168, 80), (206, 86), (200, 96), (160, 98)], 8), VERDE_L, .6)
G.escamas(corpo, 3.2, 1.3, w=.3, op=.4, cor=VERDE_D)
G.hachura(corpo, -30, 1.8, sh, .55, op=.5)
G.pontilhado(corpo, 300, lambda p: sh(p) ** 1.5)
# crista dorsal serrilhada
crista = catmull([(132, 88), (168, 76), (206, 82), (236, 104)], 6)
for i in range(0, len(crista) - 1, 2):
    a = crista[i]; b = crista[i + 1]
    G.add(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{(a[0] + b[0]) / 2:.1f},{(a[1] + b[1]) / 2 - 4:.1f} L{b[0]:.1f},{b[1]:.1f}" fill="{VERDE}" stroke="{INK}" stroke-width=".7"/>')
G.contorno(corpo, 1.3)

# ---------- cabeça com capacete e olho em torre ----------
cab = forma([(64, 128), (70, 110), (86, 98), (108, 90), (124, 88), (134, 98), (136, 114), (130, 134), (110, 146), (80, 144)], 8)
peca(G, cab, VERDE, pontos=140, passo=1.7)
G.escamas(cab, 3, 1.2, w=.3, op=.4, cor=VERDE_D)
# crista rostral baixa, do focinho até a nuca
G.fill(forma([(66, 112), (78, 100), (100, 90), (124, 86), (126, 92), (104, 96), (82, 104), (70, 116)], 6), VERDE_L, .55)
# boca listrada de claro e ferrugem
for k in range(5):
    x = 74 + k * 9
    G.traco([(x, 134 + k * .6), (x + 4, 141 + k * .4)], 1.6, LARANJA if k % 2 else CLARO, .8)
G.curva([(68, 132), (90, 138), (116, 134)], 1.0, INK, .9)
torre = oval((96, 112), 11, 10, 0)
G.fill(torre, VERDE_L)
for k in range(10):
    a = 2 * math.pi * k / 10
    G.traco([(96 + 4 * math.cos(a), 112 + 4 * math.sin(a)), (96 + 10 * math.cos(a), 112 + 9 * math.sin(a))], .4, VERDE_D, .8)
G.contorno(torre, 1.0)
G.add(f'<circle cx="92" cy="112" r="3.2" fill="#e8c24a" stroke="{INK}" stroke-width=".6"/><circle cx="91" cy="112" r="1.6" fill="{INK}"/><circle cx="90.4" cy="111" r=".6" fill="{PAPER}"/>')
pata((116, 140), (100, 160), (92, 188)); pata((196, 156), (204, 170), (196, 180))

G.salvar(OUT)
