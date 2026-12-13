#!/usr/bin/env python3
"""Gera img/jogos/arte/koala-app-gravura.svg: um coala (Phascolarctos cinereus) abraçado a um tronco de eucalipto,
no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo em
traços curtos, hachura no lado da sombra, pontilhado, orelhas felpudas e o nariz grande. Atrás, em creme e coral,
telas de celular com blocos de interface: o assunto do jogo (desenvolvimento mobile). Paleta do Koala.app.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_koala.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, folha, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/koala-app-gravura.svg"
INK, PAPER, CORAL = "#08142a", "#eef3fb", "#ff8a6b"
PELO, PELO_L, PELO_D, BRANCO = "#8f979e", "#c7cdd2", "#585f66", "#eef0ef"
TRONCO, TRONCO_L, TRONCO_D = "#b9a68e", "#ddcfbb", "#7c6a56"
EUC, EUC_D = "#7fa58e", "#4e7a64"
G = Gravura((0, 0, 320, 250), INK, PAPER, seed=1798)
M = mascara(G, "ka", 250, 100, 180)

# ---------- fundo: duas telas de celular ----------
def tela(x, y, w, h, rot):
    c = (x + w / 2, y + h / 2)
    s = f'<g transform="rotate({rot} {c[0]} {c[1]})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/><path d="M{x + w / 2 - 7},{y + 6} h14"/>'
    yy = y + 16
    for hh in (16, 8, 8, 22, 8):
        s += f'<rect x="{x + 7}" y="{yy}" width="{w - 14}" height="{hh}" rx="2"/>'; yy += hh + 5
    return s + '</g>'
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".42" {M}>{tela(232, 18, 50, 96, 8)}{tela(280, 60, 34, 66, -6)}</g>')
G.add(f'<rect x="240" y="34" width="34" height="16" rx="2" fill="{CORAL}" opacity=".7" transform="rotate(8 257 66)"/>')
G.add(f'<circle cx="257" cy="104" r="4" fill="none" stroke="{CORAL}" stroke-width="1.2" opacity=".8" transform="rotate(8 257 66)"/>')

# ---------- tronco ----------
tronco = forma([(176, 0), (210, 0), (214, 120), (220, 250), (170, 250), (174, 120)], 6)
G.fill(tronco, TRONCO)
for _ in range(40):
    x = random.uniform(178, 214); y = random.uniform(0, 240)
    G.curva([(x, y), (x + random.uniform(-1, 1), y + 6), (x + random.uniform(-1.5, 1.5), y + random.uniform(10, 22))], .5, TRONCO_D, .7)
G.fill(forma([(180, 0), (190, 0), (190, 250), (178, 250)], 2), TRONCO_L, .5)
G.hachura(tronco, 90, 1.5, lambda p: 1 if p[0] > 204 else 0, .5, op=.55)
G.contorno(tronco, 1.1)
# galho com folhas de eucalipto
G.curva([(210, 60), (240, 50), (270, 30)], 3.2, TRONCO_D); G.curva([(210, 60), (240, 50), (270, 30)], .6, INK)
for c, L, a in [((232, 52), 30, 80), ((246, 46), 28, 100), ((258, 38), 26, 60), ((268, 32), 30, 110), ((222, 56), 24, 120)]:
    folha(G, c, L, a, EUC if L > 27 else EUC_D, INK, .16)

# ---------- corpo abraçado ----------
pe_t = oval((198, 214), 10, 7, 20)
G.fill(pe_t, PELO_D); G.contorno(pe_t, .9)
corpo = forma([(120, 140), (132, 112), (162, 104), (190, 118), (200, 152), (196, 196), (180, 222), (150, 226), (124, 210), (114, 176)], 8)
sh = peca(G, corpo, PELO, pelo=340, dir_pelo=lambda p: 100 + (p[0] - 160) * .5, comp=(3, 6), pontos=260)
barriga = forma([(132, 150), (148, 136), (166, 146), (168, 190), (154, 214), (136, 204), (128, 176)], 8)
G.fill(barriga, BRANCO); G.pelo(barriga, 80, lambda p: 95, (3, 5), op=.4, w=.35, cor=PELO_L); G.contorno(barriga, .8, INK, .6)
# braço por cima do tronco e mão com garras
braco = forma([(170, 116), (196, 110), (214, 118), (212, 134), (194, 136), (174, 138)], 6)
peca(G, braco, PELO, pelo=60, dir_pelo=10, comp=(3, 5), pontos=50, contorno=1.1)
for k in range(3): G.curva([(208 + k * 3, 120 + k * 4), (214 + k * 3, 120 + k * 4), (216 + k * 3, 124 + k * 4)], 1.0, INK)
perna = forma([(160, 196), (190, 190), (206, 204), (204, 220), (182, 222), (162, 214)], 6)
peca(G, perna, PELO, pelo=60, dir_pelo=20, comp=(3, 5), pontos=50, contorno=1.1)

# ---------- cabeça, orelhas felpudas, nariz ----------
def orelha(c, r):
    o = oval(c, r, r * .9, 0)
    G.fill(o, PELO)
    i = oval((c[0], c[1] + 1), r * .62, r * .55, 0)
    G.fill(i, BRANCO)
    G.pelo(i, 50, lambda p, c=c: math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])), (3, 6), op=.5, w=.4, cor=PELO_L)
    for k in range(48):
        a = 2 * math.pi * k / 48 + random.uniform(-.05, .05); L = random.uniform(1.5, 4)
        b = (c[0] + (r - 1) * math.cos(a), c[1] + (r - 1) * .9 * math.sin(a))
        G.traco([b, (b[0] + L * math.cos(a + .3), b[1] + L * math.sin(a + .3))], .55, PELO_L if k % 3 else BRANCO, .8)
    G.contorno(o, 1.0, INK, .7)
orelha((104, 56), 22); orelha((196, 50), 22)
cab = forma([(108, 70), (126, 46), (152, 40), (178, 44), (198, 62), (198, 92), (182, 112), (150, 118), (122, 110), (106, 92)], 8)
peca(G, cab, PELO, pelo=200, dir_pelo=lambda p: 90 + (p[0] - 152) * 1.2, comp=(2.5, 4.5), pontos=180, passo=1.8)
nariz = forma([(140, 70), (160, 68), (166, 82), (162, 100), (150, 104), (138, 100), (134, 84)], 8)
G.fill(nariz, "#2a2c31"); G.hachura(nariz, 80, 1.3, lambda p: 1 if p[0] > 152 else 0, .5, op=.6, cor=PAPER, w=.3)
G.add(f'<path d="M142,76 q6,-4 12,-2" fill="none" stroke="{PAPER}" stroke-width="1.4" opacity=".6" stroke-linecap="round"/>')
G.contorno(nariz, 1.0)
for c in ((126, 76), (176, 74)):
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="3.2" fill="{INK}"/><circle cx="{c[0] - 1}" cy="{c[1] - 1}" r="1" fill="{PAPER}"/>')
G.curva([(144, 108), (150, 110), (156, 108)], .8, INK, .7)

G.salvar(OUT)
