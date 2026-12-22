#!/usr/bin/env python3
"""Gera img/jogos/arte/armadillo-ts-gravura.svg: um tatu-bola (Tolypeutes tricinctus) andando, de perfil, com a
carapaça de escudos e as três cintas móveis no meio, no estilo das gravuras de história natural do século XIX, como
a cobra-coral do Coral.py: contorno a traço, escudos em fileiras, hachura no lado da sombra e pontilhado. Atrás, em
creme e âmbar, uma janela de vitral com os chumbos e um <T>: o assunto do jogo (TypeScript, tipos que encaixam).
Paleta do Armadillo.ts. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_armadillo.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/armadillo-ts-gravura.svg"
INK, PAPER, ACC = "#0e1428", "#f3f0fa", "#e8b04a"
CASCO, CASCO_L, CASCO_D = "#b99766", "#dcc196", "#7a5c38"
PELE, PELE_D = "#c9a493", "#8e6c5e"
PATA = "#9c7f63"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=3501)
M = mascara(G, "ar", 250, 70, 170)

# ---------- fundo: janela de vitral em arco, com chumbos e vidros coloridos, e um <T> ----------
vit = [f'<g {M}>']
vx, vy, vw, vh = 196, 6, 120, 128
vit.append(f'<path d="M{vx},{vy + vh} V{vy + 50} A{vw / 2},{vw / 2} 0 0 1 {vx + vw},{vy + 50} V{vy + vh}Z" fill="none" stroke="{PAPER}" stroke-width="1.6" opacity=".5"/>')
cores = ["#4fa3c7", "#c4473f", "#6cbf7a", "#9b6fd0", ACC]
random.seed(77)
for k, (pts) in enumerate([[(206, 56), (236, 36), (240, 70)], [(236, 36), (276, 34), (256, 66)], [(276, 34), (306, 56), (268, 74)],
                            [(206, 56), (240, 70), (212, 100)], [(240, 70), (256, 66), (268, 74), (256, 100)], [(268, 74), (306, 56), (306, 96)],
                            [(212, 100), (256, 100), (232, 130)], [(256, 100), (306, 96), (290, 130)]]):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts) + "Z"
    vit.append(f'<path d="{d}" fill="{cores[k % 5]}" fill-opacity=".22" stroke="{PAPER}" stroke-width="1.1" stroke-opacity=".5"/>')
vit.append('</g>')
vit.append(f'<text x="44" y="60" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="{ACC}" opacity=".8">&lt;T&gt;</text>')
G.add("".join(vit))

# ---------- chão ----------
G.chao(20, 330, 192, 50, PAPER, .45)

# ---------- cauda curta e armada ----------
cauda = forma([(282, 140), (298, 146), (316, 162), (312, 168), (294, 160), (280, 154)], 6)
peca(G, cauda, CASCO, pontos=50, contorno=1.0, cruzada=False)
for t in (.25, .5, .75):
    a = (282 + 34 * t, 140 + 22 * t); G.traco([a, (a[0] - 4, a[1] + 10)], .6, INK, .7)

# ---------- perna de trás (atrás do corpo) ----------
pt = forma([(244, 146), (272, 146), (276, 172), (270, 188), (246, 190), (246, 170)], 6)
peca(G, pt, PATA, pontos=90, contorno=1.0)
G.escamas(pt, 4.4, 2.0, w=.55, op=.8, cor=INK)
for k in range(4):
    x = 250 + k * 6; G.add(f'<path d="M{x},188 q2,5 6,5" fill="none" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>')

# ---------- carapaça: escudo da frente, três cintas móveis, escudo de trás ----------
casco = forma([(118, 150), (122, 110), (146, 76), (190, 58), (236, 60), (270, 82), (288, 118), (290, 152), (270, 160), (200, 164), (140, 162)], 10)
sh = luz(casco, (-.55, -.85))
G.fill(casco, CASCO)
G.fill(forma([(142, 86), (186, 64), (234, 66), (214, 82), (160, 100)], 8), CASCO_L, .6)
# escudetes em rosetas (fileiras de meias-luas), mais escuros na sombra
G.escamas(casco, 6.2, 3.0, w=.7, op=.75, cor=CASCO_D, ang=0)
G.pontilhado(casco, 420, lambda p: .35 + .65 * sh(p), r=(.4, .9), op=.6, cor=CASCO_D)
# cintas: faixas verticais curvas no meio do casco
def borda(x):  # topo do casco aproximado
    return 58 + (x - 212) ** 2 / 320
from gravura_base import poly
G.add(f'<defs><clipPath id="ar-casco"><path d="{poly(casco)}"/></clipPath></defs><g clip-path="url(#ar-casco)" fill="{CASCO_D}" opacity=".45">')
for b0, b1 in ((180, 194), (208, 222)):
    G.add(f'<path d="{poly([(b0 + 6, 40), (b1 + 6, 40), (b1 - 4, 170), (b0 - 4, 170)])}"/>')
G.add('</g>')
for bx in (180, 194, 208, 222):
    G.curva([(bx + 4, borda(bx + 4) + 1), (bx, 110), (bx - 4, 162)], 1.3, INK, .9, 10)
for bx in (187, 201, 215):
    G.curva([(bx + 4, borda(bx + 4) + 4), (bx, 110), (bx - 4, 160)], .5, CASCO_L, .9, 10)
    for y in range(int(borda(bx) + 10), 158, 7):
        G.add(f'<rect x="{bx - 4 - (y - 110) * .07:.1f}" y="{y}" width="5" height="4" rx="1" fill="none" stroke="{CASCO_D}" stroke-width=".6" opacity=".8"/>')
G.hachura(casco, -30, 2.0, sh, .55, op=.5)
G.hachura(casco, 32, 2.8, sh, .74, op=.35, w=.42)
# franja de placas na borda de baixo
for k in range(22):
    x = 126 + k * 7.4; y = 160 + math.sin(k * .5) * .8
    G.add(f'<path d="M{x:.1f},{y:.1f} l3.6,6 l3.6,-6" fill="{CASCO_D}" stroke="{INK}" stroke-width=".6"/>')
G.contorno(casco, 1.4)

# ---------- perna da frente: anda na ponta das garras compridas ----------
pf = forma([(128, 148), (150, 150), (150, 172), (144, 186), (128, 186), (124, 168)], 6)
peca(G, pf, PATA, pontos=90, contorno=1.0)
G.escamas(pf, 4.4, 2.0, w=.55, op=.8, cor=INK)
for k in range(3):
    x = 128 + k * 6; G.add(f'<path d="M{x},184 q-4,8 2,12" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')

# ---------- cabeça: escudo triangular em cima, focinho fino, orelha pequena ----------
cab = forma([(130, 124), (104, 114), (78, 124), (54, 138), (44, 146), (52, 152), (84, 156), (114, 158), (130, 150)], 10)
peca(G, cab, PELE, pontos=150, passo=1.8, contorno=1.1)
G.pelo(cab, 40, lambda p: 175, (1.5, 3), w=.4, op=.45)
escudo = forma([(126, 118), (104, 110), (80, 120), (64, 132), (96, 134), (124, 132)], 8)
peca(G, escudo, CASCO, pontos=40, cruzada=False, contorno=1.0)
G.escamas(escudo, 5, 2.4, w=.6, op=.8, cor=CASCO_D)
orelha = oval((128, 108), 5, 9, -15)
G.fill(orelha, PELE_D); G.contorno(orelha, .9)
G.curva([(127, 102), (129, 108), (128, 114)], .5, INK, .7)
G.add(f'<ellipse cx="90" cy="140" rx="2.6" ry="2.2" fill="{INK}"/><circle cx="89.2" cy="139.2" r=".7" fill="{PAPER}"/>')
G.curva([(84, 137), (90, 135), (96, 137)], .6, INK, .6)
G.add(f'<ellipse cx="46.5" cy="147" rx="2" ry="1.5" fill="{INK}"/>')
G.curva([(48, 151), (62, 153), (78, 152)], .6, INK, .7)

G.salvar(OUT)
