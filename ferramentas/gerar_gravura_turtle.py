#!/usr/bin/env python3
"""Gera img/jogos/arte/turtle-geo-gravura.svg: uma tartaruga-verde (Chelonia mydas) nadando, vista de cima, com os
escudos do casco, as nadadeiras compridas e as escamas da cabeça, no estilo das gravuras de história natural do
século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra e pontilhado. Atrás, em creme
e vermelho, curvas de nível, a grade de latitude e longitude e um marcador de lugar: o assunto do jogo (mapas e
análise geoespacial). Paleta do Turtle.geo. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_turtle.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/turtle-geo-gravura.svg"
INK, PAPER, ACC = "#151109", "#f4ecde", "#e4704f"
CASCO, CASCO_L, CASCO_D = "#7d6a3c", "#b29a5c", "#4a3c1e"
PELE, PELE_L = "#8a8a5a", "#bdbb8a"
G = Gravura((0, 0, 350, 230), INK, PAPER, seed=3601)
M = mascara(G, "tg", 175, 110, 190, .4)

# ---------- fundo: grade de coordenadas, curvas de nível e um marcador ----------
f = [f'<g fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".35" {M}>']
for x in range(20, 350, 44): f.append(f'<path d="M{x},0 Q{x + 8},115 {x},230" stroke-dasharray="3 3"/>')
for y in range(18, 230, 40): f.append(f'<path d="M0,{y} Q175,{y - 8} 350,{y}" stroke-dasharray="3 3"/>')
f.append('</g>')
f.append(f'<g fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".5" {M}>')
for k in range(5):
    r = 14 + k * 11
    pts = [(300 + r * 1.3 * math.cos(t) + 4 * math.sin(3 * t + k), 48 + r * .8 * math.sin(t) + 3 * math.cos(2 * t)) for t in [i * math.pi / 24 for i in range(48)]]
    f.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + 'Z"/>')
f.append('</g>')
f.append(f'<g {M}><path d="M60,42 c0,-10 16,-10 16,0 c0,8 -8,16 -8,20 c0,-4 -8,-12 -8,-20z" fill="{ACC}" stroke="{INK}" stroke-width=".8"/><circle cx="68" cy="42" r="3" fill="{PAPER}"/></g>')
G.add("".join(f))

# ---------- água ----------
for k in range(30):
    a = random.uniform(10, 330); y = random.uniform(170, 225); L = random.uniform(10, 40)
    G.curva([(a, y), (a + L / 2, y - 2), (a + L, y)], .6, PAPER, .35)

# ---------- referência do corpo: eixo inclinado, cabeça à esquerda ----------
C, ANG = (196, 116), math.radians(-12)
def P(x, y):
    return (C[0] + x * math.cos(ANG) - y * math.sin(ANG), C[1] + x * math.sin(ANG) + y * math.cos(ANG))
def PL(pts): return [P(*p) for p in pts]

# nadadeiras de trás (pequenas) e da frente (longas, em remo)
for s in (1, -1):
    tr = forma(PL([(52, 22 * s), (70, 36 * s), (82, 50 * s), (70, 54 * s), (54, 42 * s), (44, 30 * s)]), 6)
    peca(G, tr, PELE, pontos=60, contorno=1.0, cruzada=False)
    G.escamas(tr, 4, 1.8, w=.5, op=.7, cor=INK)
for s in (1, -1):
    fr = forma(PL([(-40, 26 * s), (-28, 46 * s), (0, 76 * s), (28, 96 * s), (34, 90 * s), (16, 68 * s), (-8, 42 * s), (-20, 28 * s)]), 8)
    peca(G, fr, PELE, PELE_L, pontos=120, contorno=1.1)
    G.escamas(fr, 4.6, 2.2, w=.5, op=.7, cor=INK, ang=-40 * s)
    G.curva(PL([(-34, 32 * s), (-8, 56 * s), (20, 82 * s)]), .6, PELE_L, .9)
    for k in (0, 1): 
        u = PL([(-6 + k * 14, 52 * s + k * 12 * s)])[0]; G.add(f'<circle cx="{u[0]:.1f}" cy="{u[1]:.1f}" r="1.6" fill="{INK}"/>')

# cabeça e pescoço
pesc = forma(PL([(-58, 14), (-46, 18), (-40, 0), (-46, -18), (-58, -14)]), 6)
peca(G, pesc, PELE, pontos=40, contorno=.9, cruzada=False)
cab = forma(PL([(-58, 0), (-64, 14), (-82, 15), (-96, 8), (-100, 0), (-96, -8), (-82, -15), (-64, -14)]), 10)
peca(G, cab, PELE, PELE_L, pontos=70, contorno=1.1)
# escamas grandes da cabeça (placas)
for a, b in [((-96, 0), (-66, 0)), ((-90, -8), (-90, 8)), ((-78, -12), (-78, 12)), ((-70, -12), (-70, 12))]:
    G.traco([P(*a), P(*b)], .6, INK, .8)
for s in (1, -1):
    o = P(-86, 9 * s); G.add(f'<ellipse cx="{o[0]:.1f}" cy="{o[1]:.1f}" rx="2.6" ry="2" fill="{INK}"/><circle cx="{o[0] - .7:.1f}" cy="{o[1] - .6:.1f}" r=".7" fill="{PAPER}"/>')

# casco
def ry(x): return 46 * math.sqrt(max(0, 1 - ((x - 11) / 64) ** 2))
casco = forma(PL([(x, ry(x)) for x in range(-52, 76, 8)] + [(75, 0)] + [(x, -ry(x)) for x in range(74, -53, -8)] + [(-53, 0)]), 3)
sh = luz(casco, (-.5, -.85))
G.fill(casco, CASCO)
G.fill(forma(PL([(-40, -8), (-24, -40), (16, -44), (10, -10), (-20, 8)]), 8), CASCO_L, .55)
# escudos vertebrais (5), costais (4 de cada lado) e marginais
vx = [-42, -20, 2, 24, 46, 68]
for i in range(5):
    a, b = vx[i], vx[i + 1]; w = 13 if 0 < i < 4 else 11
    G.contorno(forma(PL([(a, 0), (a + 5, -w), (b - 5, -w), (b, 0), (b - 5, w), (a + 5, w)]), 3), .9)
for s in (1, -1):
    cx = [-36, -12, 12, 38, 62]
    for i in range(4):
        a, b = cx[i], cx[i + 1]
        q = [(a + 4, 13 * s)] + [(x, .82 * ry(x) * s) for x in (a + 2, (a + b) / 2, b - 2)] + [(b - 4, 13 * s)]
        G.contorno(forma(PL(q), 3), .9)
    for x in range(-44, 74, 9):
        G.traco(PL([(x, .84 * ry(x) * s), (x - 1, ry(x) * s)]), .6, INK, .8)
# raios de cor em cada escudo (o desenho típico da tartaruga-verde)
for _ in range(220):
    p = (random.uniform(110, 280), random.uniform(56, 176))
    from gravura_base import dentro
    if dentro(p, casco):
        a = random.uniform(0, 2 * math.pi); L = random.uniform(2, 5)
        G.traco([p, (p[0] + math.cos(a) * L, p[1] + math.sin(a) * L)], .5, CASCO_D, .6)
G.hachura(casco, -30, 2.0, sh, .55, op=.5)
G.hachura(casco, 32, 2.8, sh, .74, op=.35, w=.42)
G.pontilhado(casco, 300, lambda p: sh(p) ** 1.5)
G.contorno(casco, 1.4)

G.salvar(OUT)
