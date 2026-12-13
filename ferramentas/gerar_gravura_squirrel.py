#!/usr/bin/env python3
"""Gera img/jogos/arte/squirrel-sheet-gravura.svg: um esquilo-vermelho (Sciurus vulgaris) sentado num toco,
segurando uma bolota, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py:
contorno a traço, pelo em traços curtos, hachura no lado da sombra, pontilhado, tufos nas orelhas e a cauda grande em
S. Atrás, em creme e coral, o papel quadriculado de uma planilha com uma célula selecionada e uma soma: o assunto do
jogo (planilhas). Paleta do Squirrel.sheet. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_squirrel.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/squirrel-sheet-gravura.svg"
INK, PAPER, CORAL = "#0f1d15", "#f6f0e1", "#e8875a"
PELO, PELO_L, PELO_D = "#c25f2c", "#e08d55", "#86391a"
BARRIGA, BARRIGA_S = "#f4ead6", "#cdbf9f"
MADEIRA, MADEIRA_L, MADEIRA_D = "#8a6a4c", "#c4a07a", "#5c4430"
BOLOTA, BOLOTA_D, CHAPEU = "#b9853f", "#80592a", "#6e4a24"
VB = (0, 0, 300, 260)
G = Gravura(VB, INK, PAPER, seed=2929)

G.add(f'<defs><radialGradient id="sq-fade" cx="160" cy="110" r="190" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="sq-mask"><rect x="0" y="0" width="300" height="260" fill="url(#sq-fade)"/></mask></defs>')
# ---------- fundo: papel quadriculado da planilha ----------
f = [f'<path d="M{x},10 V214"/>' for x in range(20, 296, 24)] + [f'<path d="M14,{y} H292"/>' for y in range(14, 216, 16)]
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".55" opacity=".26" mask="url(#sq-mask)">{"".join(f)}</g>')
G.add(f'<g fill="{PAPER}" opacity=".5" mask="url(#sq-mask)">' + "".join(
    f'<rect x="{x + 5}" y="{y + 6}" width="{random.randint(6, 13)}" height="2" rx="1"/>' for x in (236, 260) for y in range(30, 110, 16)) + '</g>')
G.add(f'<rect x="260" y="110" width="24" height="16" fill="{CORAL}" opacity=".18"/><rect x="260" y="110" width="24" height="16" fill="none" stroke="{CORAL}" stroke-width="1.5"/>')
G.add(f'<rect x="282" y="124" width="4" height="4" fill="{CORAL}"/>')
G.add(f'<path d="M277,113 h-11 l6,5 -6,5 h11" fill="none" stroke="{CORAL}" stroke-width="1.1" stroke-linejoin="round"/>')
G.add(f'<rect x="258" y="28" width="28" height="82" fill="none" stroke="{CORAL}" stroke-width=".8" stroke-dasharray="2 2" opacity=".7"/>')

# ---------- toco ----------
toco = forma([(94, 214), (230, 214), (234, 234), (232, 250), (162, 255), (92, 250), (90, 234)], 8)
G.fill(toco, MADEIRA)
for x in range(96, 236, 6): G.curva([(x, 220), (x + random.uniform(-2, 2), 236), (x + random.uniform(-1, 1), 252)], .45, MADEIRA_D, .8)
G.hachura(toco, 80, 1.6, lambda p: 1 if p[0] > 200 else 0, .5, op=.5)
G.contorno(toco, 1.1)
G.add(f'<ellipse cx="162" cy="216" rx="70" ry="9" fill="{MADEIRA_L}" stroke="{INK}" stroke-width="1.1"/>')
for r in (14, 28, 44, 58): G.add(f'<ellipse cx="162" cy="216" rx="{r}" ry="{r * 9 / 70:.1f}" fill="none" stroke="{MADEIRA_D}" stroke-width=".5"/>')

# ---------- cauda em S atrás do corpo ----------
cauda = forma([(180, 210), (214, 196), (238, 160), (240, 116), (224, 74), (200, 48), (176, 44), (166, 56), (182, 74), (204, 104),
               (212, 140), (204, 172), (184, 194)], 10)
shc = luz(cauda, (-.6, -.6))
G.fill(cauda, PELO)
G.fill(forma([(176, 50), (198, 54), (220, 80), (206, 84), (186, 66)], 6), PELO_L, .7)
def dirc(p):
    y = p[1]
    return 250 if y < 80 else (290 if y < 150 else 250)
G.pelo(cauda, 360, lambda p: (-70 if p[1] < 90 else (-100 if p[1] < 160 else -130)) + 180, (6, 12), op=.55, w=.42, curv=.35)
G.hachura(cauda, -20, 1.9, shc, .55, op=.5)
G.contorno(cauda, 1.2)
# fios soltos na borda da cauda
borda = catmull([(240, 116), (238, 160), (214, 196)], 6) + catmull([(224, 74), (200, 48), (176, 44)], 6)
for p in borda[::2]:
    a = random.uniform(-.6, .6)
    G.traco([p, (p[0] + 5 * math.cos(a), p[1] + 5 * math.sin(a) - 2)], .5, PELO_D, .8)

# ---------- corpo sentado ----------
corpo = forma([(130, 214), (118, 182), (120, 148), (138, 126), (164, 120), (186, 136), (196, 170), (194, 204), (178, 216)], 8)
sh = luz(corpo, (-.5, -.85))
G.fill(corpo, PELO)
G.pelo(corpo, 260, lambda p: 100 + (p[0] - 160) * .6, (3, 6), op=.5, w=.4)
G.hachura(corpo, -30, 2.0, sh, .55, op=.5)
G.pontilhado(corpo, 260, lambda p: sh(p) ** 1.5)
G.contorno(corpo, 1.3)
barriga = forma([(130, 206), (122, 178), (128, 150), (142, 136), (152, 160), (150, 204)], 8)
G.fill(barriga, BARRIGA); G.pelo(barriga, 80, lambda p: 95, (3, 5), op=.45, w=.35, cor=BARRIGA_S); G.contorno(barriga, .8, INK, .7)
G.curva([(170, 160), (190, 172), (194, 196), (184, 212)], .8, INK, .55)
pe = forma([(118, 212), (160, 210), (164, 218), (114, 220)], 4)
G.fill(pe, PELO_D); G.contorno(pe, .9)
for x in (120, 126, 132): G.traco([(x, 214), (x - 3, 219)], .6, INK, .8)

# ---------- cabeça ----------
for pts, cor in ([[(150, 80), (160, 44), (168, 84)], PELO_D], [[(136, 78), (140, 40), (154, 76)], PELO]):
    o = forma(pts + [((pts[0][0] + pts[2][0]) / 2, pts[0][1] + 4)], 4)
    G.fill(o, cor); G.hachura(o, 70, 1.4, lambda p: 1 if p[0] > (pts[0][0] + pts[2][0]) / 2 else 0, .5, op=.45); G.contorno(o, 1.0)
    for k in range(9):
        a = math.radians(-100 + random.uniform(-25, 25))
        G.traco([pts[1], (pts[1][0] + 9 * math.cos(a), pts[1][1] + 9 * math.sin(a))], .6, PELO_D, .9)
cab = forma([(108, 96), (118, 80), (136, 72), (158, 76), (168, 92), (164, 112), (148, 124), (126, 124), (108, 116), (98, 108)], 8)
shh = luz(cab, (-.3, -.9))
G.fill(cab, PELO)
G.fill(forma([(100, 106), (112, 108), (130, 116), (128, 124), (108, 118)], 6), BARRIGA)
G.pelo(cab, 140, lambda p: 190 + (p[1] - 96) * .6, (2.5, 4.5), op=.5, w=.38)
G.hachura(cab, -30, 1.8, shh, .58, op=.5)
G.pontilhado(cab, 120, lambda p: shh(p) ** 1.5)
G.contorno(cab, 1.3)
G.add(f'<circle cx="126" cy="92" r="5" fill="{BARRIGA}" stroke="{INK}" stroke-width=".6"/><circle cx="125.5" cy="92" r="3.6" fill="{INK}"/><circle cx="124.3" cy="90.6" r="1.2" fill="{PAPER}"/>')
G.add(f'<ellipse cx="100" cy="105" rx="2.6" ry="2" fill="{INK}"/>')
for k in range(4): G.curva([(106, 104 + k * 1.5), (92 - k * 2, 100 + k * 3), (78 - k * 3, 98 + k * 5)], .4, PAPER, .55)

# ---------- bolota nas patas ----------
G.add(f'<ellipse cx="110" cy="136" rx="8" ry="9.5" fill="{BOLOTA}" stroke="{INK}" stroke-width="1"/>')
G.hachura(oval((110, 136), 8, 9.5), 60, 1.3, lambda p: 1 if p[0] > 111 else 0, .5, op=.5)
G.add(f'<path d="M101,130 q9,-9 18,0 q-9,4 -18,0z" fill="{CHAPEU}" stroke="{INK}" stroke-width=".9"/>')
G.traco([(104, 129), (116, 129)], .5, PAPER, .6)
G.traco([(110, 123), (112, 118)], 1.2, INK)
G.add(f'<circle cx="108" cy="133" r="1.2" fill="{PAPER}" opacity=".7"/>')
for c in ((118, 140), (104, 146)):
    pata = oval(c, 6, 5, -20)
    G.fill(pata, PELO_D); G.contorno(pata, .8)
    for d in (-3, 0, 3): G.traco([(c[0] - 4, c[1] + d), (c[0] - 7, c[1] + d - 1)], .6, INK, .8)

G.salvar(OUT)
