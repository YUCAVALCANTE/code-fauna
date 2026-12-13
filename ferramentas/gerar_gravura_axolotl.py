#!/usr/bin/env python3
"""Gera img/jogos/arte/axolotl-dl-gravura.svg: um axolote (Ambystoma mexicanum) nadando, no estilo das gravuras de
história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra,
pontilhado, as brânquias em plumas, a crista da cauda e as patinhas. Atrás, em creme e ciano, camadas de mapas de
ativação empilhadas, cada vez menores, ligadas por um filtro: o assunto do jogo (deep learning). Paleta do Axolotl.dl.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_axolotl.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/axolotl-dl-gravura.svg"
INK, PAPER, CIANO = "#100a24", "#efeafd", "#5fe0e6"
PELE, PELE_L, PELE_D, BRANQ = "#f0a9bd", "#fbd3de", "#c76f8b", "#d9485f"
G = Gravura((0, 0, 340, 220), INK, PAPER, seed=1864)
M = mascara(G, "ax", 250, 70, 180)

# ---------- fundo: mapas de ativação em camadas ----------
f = []
for k, (x, s, n) in enumerate([(196, 50, 3), (252, 36, 4), (298, 24, 6)]):
    for j in range(n):
        f.append(f'<rect x="{x + j * 3}" y="{40 - s / 2 + j * 3}" width="{s}" height="{s}" rx="1.5"/>')
G.add(f'<g fill="#231a45" stroke="{PAPER}" stroke-width=".7" opacity=".55" {M}>{"".join(f)}</g>')
G.add(f'<g fill="none" stroke="{CIANO}" stroke-width=".9" opacity=".85" {M}><rect x="208" y="26" width="14" height="14"/>'
      '<path d="M222,26 L262,30 M222,40 L262,42"/><rect x="262" y="30" width="6" height="12" fill="#5fe0e6" fill-opacity=".35"/></g>')
G.add(f'<g fill="{CIANO}" opacity=".6" {M}>' + "".join(f'<rect x="{196 + i * 6 + 2}" y="{17 + j * 6 + 2}" width="3" height="3" opacity="{random.uniform(.2, 1):.2f}"/>' for i in range(8) for j in range(8)) + '</g>')
for c, r in [((60, 40), 3), ((72, 26), 2), ((64, 14), 1.4), ((300, 160), 2.4), ((310, 146), 1.6)]:
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".55"/>')
# plantas aquáticas
for x0 in (20, 34, 310, 324):
    pts = [(x0, 220)]
    for k in range(7): pts.append((pts[-1][0] + math.sin(k + x0) * 5, pts[-1][1] - 12))
    G.traco(catmull(pts, 4), 2.2, "#3c6b5a", .8)

# ---------- patas de trás (atrás do corpo) ----------
def pata(base, joelho, pe, cor):
    G.traco([base, joelho, pe], 4.4, INK); G.traco([base, joelho, pe], 3.2, cor)
    for k in range(4):
        a = math.radians(60 + k * 22)
        G.traco([pe, (pe[0] + math.cos(a) * 5 - 3, pe[1] + math.sin(a) * 5)], 1.4, cor)
pata((150, 120), (142, 134), (132, 140), PELE_D)
pata((228, 122), (222, 136), (212, 142), PELE_D)

# ---------- corpo e cauda com crista ----------
esp = [(84, 104), (110, 104), (150, 108), (196, 112), (240, 116), (280, 118), (318, 112), (336, 100)]
lar = [20, 22, 18, 17, 14, 10, 6, 1]
pol, sp, l1, l2 = tubo(esp, lar)
_t = [p for p in l2 if p[0] > 170]; _b = [p for p in l1 if p[0] > 230]
crista = [(p[0], p[1] - 16 * math.sin(i / (len(_t) - 1) * math.pi) ** .7) for i, p in enumerate(_t)]
crista_b = [(p[0], p[1] + 11 * math.sin(i / (len(_b) - 1) * math.pi) ** .7) for i, p in enumerate(_b)]
cr = [p for p in l2 if p[0] > 170][::-1] + crista
G.fill(cr, PELE_L, .8)
for i in range(0, len(crista), 3):
    q = [p for p in l2 if p[0] > 170][i]
    G.traco([q, crista[i]], .35, PELE_D, .8)
G.contorno(cr, .7, INK, .7)
cb = [p for p in l1 if p[0] > 230] + crista_b[::-1]
G.fill(cb, PELE_L, .8); G.contorno(cb, .7, INK, .7)
sh = luz(pol, (-.3, -1))
G.fill(pol, PELE)
G.fill(tubo(esp[:6], [8, 9, 7, 6, 5, 3])[0], PELE_L, .5)
for i in range(16, len(sp) - 12, 7): G.curva([l1[i], ((l1[i][0] + l2[i][0]) / 2 + 2, (l1[i][1] + l2[i][1]) / 2), l2[i]], .5, PELE_D, .6)
G.hachura(pol, -12, 1.8, sh, .55, op=.45)
G.pontilhado(pol, 360, lambda p: sh(p) ** 1.4)
G.pontilhado(pol, 60, lambda p: .6, r=(.6, 1.2), op=.4, cor=PELE_D)
G.contorno(pol, 1.3)

# ---------- cabeça larga e sorriso ----------
cab = forma([(42, 100), (52, 84), (76, 78), (104, 82), (118, 96), (116, 116), (98, 126), (68, 126), (46, 118)], 8)
peca(G, cab, PELE, pontos=150, passo=1.7, fonte=(-.3, -1))
G.curva([(46, 112), (64, 118), (86, 116)], 1.0, INK, .9)
G.add(f'<circle cx="66" cy="96" r="3.4" fill="{INK}"/><circle cx="65" cy="95" r="1.1" fill="{PAPER}"/>')
G.add(f'<circle cx="46" cy="98" r=".8" fill="{INK}"/>')

# ---------- brânquias em plumas ----------
for base, ang, L in [((100, 84), -70, 28), ((106, 90), -40, 30), ((108, 100), -10, 26)]:
    a = math.radians(ang)
    ponta = (base[0] + math.cos(a) * L, base[1] + math.sin(a) * L)
    haste = catmull([base, ((base[0] + ponta[0]) / 2 + 3, (base[1] + ponta[1]) / 2 - 2), ponta], 6)
    for i, p in enumerate(haste[1:], 1):
        for s in (1, -1):
            b = a + s * 1.2
            q = (p[0] + math.cos(b) * (6 - i * .25), p[1] + math.sin(b) * (6 - i * .25))
            G.traco([p, q], .9, BRANQ, .95)
    G.traco(haste, 2.2, INK); G.traco(haste, 1.4, PELE_D)

# patas da frente
pata((116, 124), (108, 138), (96, 144), PELE)
pata((194, 128), (186, 140), (176, 146), PELE)

G.salvar(OUT)
