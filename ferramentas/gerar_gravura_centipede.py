#!/usr/bin/env python3
"""Gera img/jogos/arte/centipede-chain-gravura.svg: uma lacraia (Scolopendra), vista de cima, com os segmentos do
corpo, um par de pernas em cada um, as antenas e as pernas do fim compridas, no estilo das gravuras de história natural
do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra e pontilhado. Atrás, em
creme e azul, blocos ligados em corrente, cada um guardando a marca do anterior, sobre um azulejo: o assunto do jogo
(blockchain e registros distribuídos). Paleta do Centipede.chain. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_centipede.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca, tubo

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/centipede-chain-gravura.svg"
INK, PAPER, ACC = "#0a1430", "#f2f6fc", "#a9cdf2"
CORPO, CORPO_L, CORPO_D = "#b0542c", "#e0864e", "#5e2412"
PERNA = "#e2b04c"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=3901)
M = mascara(G, "cc", 170, 70, 180)

# ---------- fundo: azulejo e blocos em corrente ----------
f = [f'<g {M}><g fill="none" stroke="{ACC}" stroke-width=".8" opacity=".35">']
for x in range(0, 340, 40):
    for y in range(0, 230, 40):
        f.append(f'<rect x="{x}" y="{y}" width="40" height="40"/><path d="M{x + 20},{y + 6} l6,14 l-6,14 l-6,-14z M{x},{y} l8,0 l-8,8z"/>')
f.append('</g><g fill="none" stroke="' + PAPER + '" stroke-width="1" opacity=".6">')
hashes = ["0000", "a3f9", "7c1e", "d042"]
for k, h in enumerate(hashes):
    x = 26 + k * 78
    f.append(f'<rect x="{x}" y="18" width="50" height="34" rx="3"/><path d="M{x + 6},36 h20 M{x + 6},44 h34"/>')
    f.append(f'<text x="{x + 6}" y="29" font-family="monospace" font-size="7" fill="{PAPER}" stroke="none">#{h}</text>')
    if k: f.append(f'<path d="M{x - 28},35 h28" stroke-dasharray="4 3"/><circle cx="{x - 14}" cy="35" r="3"/>')
f.append('</g></g>')
G.add("".join(f))

# ---------- espinha do corpo (cabeça à esquerda, em S) ----------
esp = [(52, 132), (84, 118), (122, 120), (156, 140), (192, 156), (230, 152), (262, 134), (292, 122)]
pts = catmull(esp, 12)
def ponto(t):
    i = min(int(t * (len(pts) - 1)), len(pts) - 2); f = t * (len(pts) - 1) - i
    a, b = pts[i], pts[i + 1]
    p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    return p, ((b[0] - a[0]) / d, (b[1] - a[1]) / d)

N = 21
larg = lambda t: 9 + 3 * math.sin(math.pi * min(1, t * 1.4)) - 3 * max(0, t - .8) * 5
# pernas: um par por segmento, desenhadas antes do corpo
for k in range(1, N):
    t = (k + .5) / (N + 1); p, d = ponto(t); n = (-d[1], d[0]); w = larg(t)
    for s in (1, -1):
        base = (p[0] + n[0] * w * s, p[1] + n[1] * w * s)
        joel = (base[0] + n[0] * 8 * s - d[0] * 3, base[1] + n[1] * 8 * s - d[1] * 3)
        pe = (joel[0] + n[0] * 5 * s - d[0] * 7, joel[1] + n[1] * 5 * s - d[1] * 7)
        G.traco([base, joel, pe], 1.8, PERNA); G.traco([base, joel, pe], .5, INK, .7)
# pernas do fim, compridas, para trás
p, d = ponto(.985); n = (-d[1], d[0])
for s in (1, -1):
    a = (p[0] + n[0] * 3 * s, p[1] + n[1] * 3 * s)
    G.curva([a, (a[0] + d[0] * 14 + n[0] * 6 * s, a[1] + d[1] * 14 + n[1] * 6 * s), (a[0] + d[0] * 30 + n[0] * 14 * s, a[1] + d[1] * 30 + n[1] * 14 * s)], 2.2, PERNA)
    G.curva([a, (a[0] + d[0] * 14 + n[0] * 6 * s, a[1] + d[1] * 14 + n[1] * 6 * s), (a[0] + d[0] * 30 + n[0] * 14 * s, a[1] + d[1] * 30 + n[1] * 14 * s)], .5, INK, .7)

# segmentos (tergitos), cada um uma placa que sobrepõe a seguinte
for k in range(N - 1, -1, -1):
    t0 = (k + .5) / (N + 1); t1 = (k + 1.6) / (N + 1)
    p0, d0 = ponto(t0); p1, d1 = ponto(min(t1, .995))
    n0, n1 = (-d0[1], d0[0]), (-d1[1], d1[0]); w0, w1 = larg(t0), larg(min(t1, .995))
    placa = forma([(p0[0] + n0[0] * w0, p0[1] + n0[1] * w0), (p1[0] + n1[0] * w1 * .95, p1[1] + n1[1] * w1 * .95),
                   (p1[0] - n1[0] * w1 * .95, p1[1] - n1[1] * w1 * .95), (p0[0] - n0[0] * w0, p0[1] - n0[1] * w0)], 3)
    peca(G, placa, CORPO, pontos=22, passo=1.6, contorno=.9, cruzada=False)
    G.traco([(p0[0] + n0[0] * w0 * .3 + d0[0] * 2, p0[1] + n0[1] * w0 * .3 + d0[1] * 2), (p1[0] + n1[0] * w1 * .3, p1[1] + n1[1] * w1 * .3)], .5, CORPO_D, .8)
    G.traco([(p0[0] - n0[0] * w0 * .3 + d0[0] * 2, p0[1] - n0[1] * w0 * .3 + d0[1] * 2), (p1[0] - n1[0] * w1 * .3, p1[1] - n1[1] * w1 * .3)], .5, CORPO_D, .8)
    G.traco([(p0[0] + n0[0] * w0 * .8, p0[1] + n0[1] * w0 * .8), (p0[0] - n0[0] * w0 * .8, p0[1] - n0[1] * w0 * .8)], .5, CORPO_L, .8)

# cabeça, forcípulas e antenas
p, d = ponto(.012); n = (-d[1], d[0])
cab = forma([(p[0] + n[0] * 10, p[1] + n[1] * 10), (p[0] - d[0] * 14 + n[0] * 8, p[1] - d[1] * 14 + n[1] * 8),
             (p[0] - d[0] * 16 - n[0] * 8, p[1] - d[1] * 16 - n[1] * 8), (p[0] - n[0] * 10, p[1] - n[1] * 10)], 6)
peca(G, cab, "#3a1a10", pontos=30, contorno=1.0, cruzada=False)
for s in (1, -1):
    b = (p[0] - d[0] * 12 + n[0] * 5 * s, p[1] - d[1] * 12 + n[1] * 5 * s)
    G.curva([b, (b[0] - d[0] * 8 + n[0] * 3 * s, b[1] - d[1] * 8 + n[1] * 3 * s), (b[0] - d[0] * 10 - n[0] * 2 * s, b[1] - d[1] * 10 - n[1] * 2 * s)], 1.6, "#1a0c06")
    a = (p[0] - d[0] * 15 + n[0] * 4 * s, p[1] - d[1] * 15 + n[1] * 4 * s)
    ant = [a, (a[0] - d[0] * 14 + n[0] * 10 * s, a[1] - d[1] * 14 + n[1] * 10 * s), (a[0] - d[0] * 22 + n[0] * 26 * s, a[1] - d[1] * 22 + n[1] * 26 * s)]
    G.curva(ant, 1.2, PERNA); G.curva(ant, .4, INK, .7)
    for k in range(1, 8):
        q = catmull(ant, 8)[k * 2]; G.add(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r=".6" fill="{INK}"/>')

G.salvar(OUT)
