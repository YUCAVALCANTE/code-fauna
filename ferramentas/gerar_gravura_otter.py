#!/usr/bin/env python3
"""Gera img/jogos/arte/otter-ops-gravura.svg: uma lontra-marinha (Enhydra lutris) boiando de costas entre algas,
segurando uma concha, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, pelo em traços curtos, hachura no lado da sombra, pontilhado e a água em volta. Atrás, em creme e
amarelo, um cronograma com barras de tarefas, um marco e a linha de hoje: o assunto do jogo (gestão de projetos e
operações). Paleta do Otter.ops. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_otter.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/otter-ops-gravura.svg"
INK, PAPER, AMARELO = "#071628", "#eef4fa", "#f5c842"
PELO, PELO_L, PELO_D, ROSTO = "#7a5236", "#a87c56", "#4a3020", "#d9c3a4"
ALGA, ALGA_D = "#6f8a3c", "#46602a"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=1741)
M = mascara(G, "ot", 250, 60, 180)

# ---------- fundo: cronograma ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".35" {M}>' + "".join(f'<path d="M{x},14 V104"/>' for x in range(200, 336, 17)) + '</g>')
for i, (x, w, on) in enumerate([(200, 46, 0), (224, 52, 0), (262, 40, 1), (240, 70, 0), (292, 36, 1)]):
    y = 20 + i * 17
    G.add(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="3" fill="{AMARELO if on else PAPER}" opacity="{.75 if on else .35}" {M}/>')
G.add(f'<g {M}><path d="M282,12 V108" stroke="{AMARELO}" stroke-width="1.1" stroke-dasharray="3 2" opacity=".9"/>'
      f'<rect x="318" y="100" width="8" height="8" transform="rotate(45 322 104)" fill="none" stroke="{AMARELO}" stroke-width="1.3"/></g>')

# ---------- água ----------
for k in range(14):
    y = 120 + k * 8
    for _ in range(5):
        a = random.uniform(-10, 330); L = random.uniform(20, 70)
        pts = [(a + i * 5, y + math.sin(i * .7 + k) * 1.2) for i in range(int(L / 5))]
        if len(pts) > 1: G.traco(pts, .6, PAPER, .5 - k * .025)
# algas
for x0 in (18, 300, 322):
    pts = [(x0, 230)]
    for k in range(8): pts.append((pts[-1][0] + math.sin(k * .9 + x0) * 6, pts[-1][1] - 14))
    G.traco(catmull(pts, 4), 3, ALGA_D, .9)
    for p in catmull(pts, 2)[2::3]:
        G.add(f'<ellipse cx="{p[0] + 4:.1f}" cy="{p[1]:.1f}" rx="5" ry="2" fill="{ALGA}" stroke="{INK}" stroke-width=".4" transform="rotate(-30 {p[0] + 4:.1f} {p[1]:.1f})"/>')

# ---------- corpo boiando de costas ----------
esp = [(78, 140), (110, 146), (160, 150), (210, 150), (250, 146), (286, 140), (316, 132)]
pol, sp, l1, l2 = tubo(esp, [26, 30, 32, 30, 22, 12, 5])
peca(G, pol, PELO, pelo=520, dir_pelo=lambda p: 0 + (p[1] - 146) * .3, comp=(3, 7), pontos=360, fonte=(-.3, -1))
barriga = tubo(esp[1:5], [16, 18, 16, 10])[0]
G.fill(barriga, PELO_L, .55)
# linha d'água por cima da parte de baixo
G.add(f'<path d="M60,164 Q170,178 330,150 L330,170 Q170,196 60,180z" fill="#163a5c" opacity=".55"/>')
for k in range(4): G.curva([(70 + k * 8, 166 + k * 4), (170, 178 + k * 4), (320, 154 + k * 4)], .6, PAPER, .5)
# patas de trás saindo da água
for c in ((294, 118), (306, 126)):
    pe = oval(c, 10, 5, -30); G.fill(pe, PELO_D); G.contorno(pe, .8)
    for d in (-5, 0, 5): G.traco([(c[0] + d - 2, c[1] - 2), (c[0] + d + 2, c[1] - 6)], .5, INK, .7)

# ---------- cabeça clara e patas segurando a concha ----------
cab = forma([(44, 120), (52, 100), (74, 90), (98, 96), (108, 116), (104, 138), (86, 150), (62, 150), (46, 138)], 8)
peca(G, cab, ROSTO, pelo=140, dir_pelo=lambda p: 180 + (p[1] - 120) * .6, comp=(2, 4), pontos=120, passo=1.8, cor_pelo=PELO_D)
for c in ((60, 96), (96, 98)):
    o = oval(c, 5, 4, 0); G.fill(o, PELO_D); G.contorno(o, .8)
G.add(f'<ellipse cx="66" cy="124" rx="5" ry="3.6" fill="{INK}"/><circle cx="64.6" cy="122.8" r="1" fill="{PAPER}" opacity=".6"/>')
G.add(f'<circle cx="62" cy="110" r="2.6" fill="{INK}"/><circle cx="84" cy="112" r="2.6" fill="{INK}"/><circle cx="61.2" cy="109.2" r=".8" fill="{PAPER}"/><circle cx="83.2" cy="111.2" r=".8" fill="{PAPER}"/>')
G.curva([(60, 132), (66, 136), (72, 132)], .8, INK, .8)
for k in range(3):
    G.curva([(58, 126 + k * 2), (44 - k * 2, 124 + k * 3), (30 - k * 3, 122 + k * 5)], .4, PAPER, .6)
    G.curva([(74, 126 + k * 2), (88 + k * 2, 126 + k * 3), (100 + k * 3, 126 + k * 5)], .4, PAPER, .6)
concha = forma([(126, 124), (140, 112), (156, 116), (160, 130), (144, 136)], 6)
G.fill(concha, "#e9d7c3")
for k in range(5): G.traco([(130, 128), (140 + k * 4, 114 + k * 1.6)], .5, "#b08a6a", .9)
G.contorno(concha, .9)
for c in ((128, 134), (158, 138)):
    m = oval(c, 8, 6, 20); G.fill(m, PELO_D); G.contorno(m, .8)

G.salvar(OUT)
