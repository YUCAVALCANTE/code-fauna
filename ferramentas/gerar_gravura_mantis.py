#!/usr/bin/env python3
"""Gera img/jogos/arte/mantis-sec-gravura.svg: um louva-a-deus (Mantis religiosa) pousado num galho, de guarda, no
estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no
lado da sombra, pontilhado, asas com nervuras e as patas da frente dobradas com espinhos. Atrás, em verde neon, uma
malha de hexágonos com um escudo e uma fechadura: o assunto do jogo (segurança defensiva). Paleta do Mantis.sec.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_mantis.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/mantis-sec-gravura.svg"
INK, PAPER, NEON = "#0a0910", "#ece8f5", "#6fe0a0"
VERDE, VERDE_L, VERDE_D = "#79c98a", "#b6ebc1", "#3f8a5a"
ASA, ASA_V = "#cfe9c9", "#7fae86"
CASCA, CASCA_D = "#6a5a4c", "#43382f"
VB = (0, 0, 330, 230)
G = Gravura(VB, INK, PAPER, seed=7)

G.add(f'<defs><radialGradient id="mt-fade" cx="210" cy="80" r="190" gradientUnits="userSpaceOnUse">'
      '<stop offset=".4" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="mt-mask"><rect x="0" y="0" width="330" height="230" fill="url(#mt-fade)"/></mask></defs>')
# ---------- fundo: malha de hexágonos, escudo com fechadura ----------
hexs = []
R = 13
for j in range(8):
    for i in range(14):
        cx = 150 + i * R * 1.5; cy = 6 + j * R * 1.732 + (R * .866 if i % 2 else 0)
        pts = [(cx + R * math.cos(math.radians(60 * k)), cy + R * math.sin(math.radians(60 * k))) for k in range(6)]
        hexs.append(f'<path d="{line(pts)}Z"/>')
G.add(f'<g fill="none" stroke="{NEON}" stroke-width=".55" opacity=".22" mask="url(#mt-mask)">{"".join(hexs)}</g>')
esc = "M262,22 C276,28 290,28 300,26 C300,54 292,74 262,90 C232,74 224,54 224,26 C234,28 248,28 262,22Z"
G.add(f'<path d="{esc}" fill="none" stroke="{NEON}" stroke-width="1.3" opacity=".75"/>')
G.add(f'<path d="{esc}" fill="{NEON}" opacity=".06"/>')
G.add(f'<circle cx="262" cy="50" r="5" fill="none" stroke="{NEON}" stroke-width="1.2" opacity=".8"/><path d="M262,55 v12" stroke="{NEON}" stroke-width="2.4" stroke-linecap="round" opacity=".8"/>')

# ---------- galho ----------
galho = forma([(4, 204), (120, 192), (240, 182), (326, 172), (328, 180), (242, 192), (122, 202), (6, 214)], 6)
G.fill(galho, CASCA)
G.hachura(galho, -5, 1.4, lambda p: 1 if p[1] > 210 - p[0] * .1 - 4 else 0, .5, op=.55)
for _ in range(50):
    x = random.uniform(10, 320); y = 208 - x * .1 + random.uniform(-3, 3)
    G.traco([(x, y), (x + random.uniform(6, 16), y - .8)], .45, CASCA_D, .8)
G.contorno(galho, 1.0)
G.traco([(4, 204), (120, 192), (240, 182), (326, 172)], .6, "#a08c78", .7)
for c, ang, L in [((292, 176), -60, 34), ((300, 175), -20, 28)]:
    a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0])
    f = forma([c, (c[0] + d[0] * L * .5 + n[0] * L * .2, c[1] + d[1] * L * .5 + n[1] * L * .2), (c[0] + d[0] * L, c[1] + d[1] * L),
               (c[0] + d[0] * L * .5 - n[0] * L * .18, c[1] + d[1] * L * .5 - n[1] * L * .18)], 8)
    G.fill(f, "#4f7a55"); G.traco([c, (c[0] + d[0] * L, c[1] + d[1] * L)], .5, INK, .7); G.contorno(f, .7)


def perna(pts, w=2.2, cor=VERDE_D):
    G.traco(pts, w + 1.4, INK); G.traco(pts, w, cor)
    for p in pts[1:-1]: G.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{w * .7:.1f}" fill="{cor}" stroke="{INK}" stroke-width=".6"/>')

# pernas do meio e de trás (atrás)
perna([(192, 150), (172, 166), (160, 189)], 2.2, VERDE)
perna([(226, 154), (258, 164), (276, 178)], 2.2, VERDE)
perna([(204, 154), (214, 170), (206, 186)], 1.8)

# ---------- abdome e asas dobradas ----------
abd = forma([(176, 142), (212, 130), (262, 126), (302, 134), (316, 144), (298, 154), (252, 160), (206, 160), (178, 154)], 8)
sh = luz(abd, (-.2, -1))
G.fill(abd, VERDE)
for x in range(196, 306, 9): G.curva([(x, 132 - (x - 196) * .02), (x + 2, 146), (x, 158 - (x - 196) * .03)], .45, VERDE_D, .9)
G.hachura(abd, 20, 1.6, sh, .55, op=.5)
G.contorno(abd, 1.1)
asa = forma([(182, 136), (232, 124), (288, 126), (316, 138), (292, 144), (234, 144), (190, 146)], 8)
G.fill(asa, ASA, .82)
for k in range(5):
    G.curva([(186, 140 - k * .6), (240, 132 - k * 1.6 + 4), (300, 134 - k * .8 + 2)], .45, ASA_V, .9)
for x in range(200, 300, 7): G.traco([(x, 127 + (x - 200) * .02), (x + 4, 143)], .35, ASA_V, .8)
G.contorno(asa, .9)
G.add(f'<circle cx="236" cy="132" r="2.2" fill="{VERDE_L}" stroke="{INK}" stroke-width=".5"/>')

# perna da frente de trás (mais escura)
fem2 = forma([(150, 110), (154, 104), (128, 120), (110, 132), (106, 128), (124, 114)], 6)
G.fill(fem2, VERDE_D); G.contorno(fem2, .8)
G.traco([(108, 130), (122, 108), (128, 100)], 2.2, VERDE_D); G.traco([(108, 130), (122, 108), (128, 100)], .6, INK)

# ---------- protórax (pescoço longo) ----------
tor = forma([(176, 150), (186, 142), (160, 110), (132, 76), (124, 72), (118, 80), (146, 116), (168, 150)], 8)
G.fill(tor, VERDE)
G.hachura(tor, 40, 1.5, lambda p: 1 if (p[0] - 130) * .8 + (p[1] - 76) * -.6 > 2 else 0, .5, op=.5)
G.pontilhado(tor, 60, lambda p: .5)
G.contorno(tor, 1.1)

# ---------- perna da frente: fêmur com espinhos e tíbia dobrada ----------
fem = forma([(150, 104), (146, 96), (122, 110), (96, 128), (98, 136), (124, 124)], 6)
G.fill(fem, VERDE); G.hachura(fem, 30, 1.3, lambda p: 1 if p[1] > 118 - (p[0] - 96) * .4 + 6 else 0, .5, op=.5)
G.contorno(fem, 1.0)
for k in range(6):
    b = (102 + k * 7.5, 133 - k * 4.4)
    G.traco([b, (b[0] + 1.5, b[1] + 4.5)], .8, INK)
tib = forma([(98, 136), (96, 128), (112, 106), (122, 92), (126, 96), (114, 116)], 6)
G.fill(tib, VERDE_L); G.contorno(tib, .9)
for k in range(5):
    b = (100 + k * 4.4, 128 - k * 6.4)
    G.traco([b, (b[0] + 4, b[1] + 1)], .7, INK)
G.add(f'<circle cx="122" cy="117" r="2.4" fill="{NEON}" stroke="{INK}" stroke-width=".6"/>')

# ---------- cabeça triangular, olhos grandes e antenas ----------
cab = forma([(108, 52), (130, 46), (140, 60), (126, 80), (118, 82), (106, 66)], 6)
G.fill(cab, VERDE); G.hachura(cab, 60, 1.3, lambda p: 1 if p[1] > 68 else 0, .5, op=.5); G.contorno(cab, 1.1)
for c in ((110, 54), (132, 50)):
    e = oval(c, 7, 6, -20)
    G.fill(e, VERDE_L); G.hachura(e, 40, 1.1, lambda p, c=c: 1 if p[0] > c[0] else 0, .5, op=.5); G.contorno(e, .9)
    G.add(f'<circle cx="{c[0] - 1.5}" cy="{c[1] + .5}" r="1" fill="{INK}" opacity=".8"/>')
G.curva([(116, 48), (100, 22), (74, 6)], .8, VERDE_L); G.curva([(126, 46), (126, 18), (114, 0)], .8, VERDE_L)
G.traco([(118, 80), (116, 86)], 1.2, VERDE_D)

G.salvar(OUT)
