#!/usr/bin/env python3
"""Gera img/jogos/arte/sepia-lab-gravura.svg: uma sépia (Sepia officinalis) nadando, no estilo das gravuras de
história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra,
pontilhado, as listras de zebra do manto, a barbatana ondulada em volta do corpo, o olho com a pupila em W e os braços
curtos com os dois tentáculos. Atrás, em creme e areia, uma rede neural em camadas: o assunto do jogo (lógica, dados e
IA). Paleta do Sepia.lab. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_sepia.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/sepia-lab-gravura.svg"
INK, PAPER, AREIA = "#0a1322", "#f3ead6", "#e9c98f"
PELE, PELE_L, PELE_D = "#c3926a", "#e6c49c", "#875a3a"
FIN, FIN_D = "#e9d6b4", "#b59a74"
VB = (0, 0, 400, 240)
G = Gravura(VB, INK, PAPER, seed=1758)

G.add(f'<defs><radialGradient id="sl-fade" cx="220" cy="110" r="220" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="sl-mask"><rect x="0" y="0" width="400" height="240" fill="url(#sl-fade)"/></mask></defs>')
# ---------- fundo: rede neural ----------
camadas = [[(250, y) for y in (20, 44, 68)], [(300, y) for y in (12, 32, 52, 72)], [(350, y) for y in (24, 48)]]
f = []
for A, B in zip(camadas, camadas[1:]):
    for a in A:
        for b in B: f.append(f'<path d="{line([a, b])}"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".55" opacity=".3" mask="url(#sl-mask)">{"".join(f)}</g>')
for a, b in [(camadas[0][1], camadas[1][2]), (camadas[1][2], camadas[2][1])]:
    G.add(f'<path d="{line([a, b])}" stroke="{AREIA}" stroke-width="1.2" opacity=".8"/>')
for c in sum(camadas, []):
    on = c in (camadas[0][1], camadas[1][2], camadas[2][1])
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="4" fill="{AREIA if on else "#13233a"}" stroke="{AREIA if on else PAPER}" stroke-width=".9" opacity="{.9 if on else .5}"/>')
# bolhas
for c, r in [((60, 50), 3.4), ((70, 34), 2.2), ((62, 20), 1.4)]:
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".6"/>')
for k in range(6):
    y = 214 + k * 4
    G.traco([(30 + k * 10, y), (380 - k * 14, y)], .5, PAPER, .25 - k * .03)


# ---------- braços e tentáculos ----------
def braco(base, ang, comp, curv, w0, cor):
    pts = [base]; a = math.radians(ang)
    for i in range(1, 15):
        a += math.radians(curv) / 14 * (1 + i / 14)
        pts.append((pts[-1][0] + math.cos(a) * comp / 14, pts[-1][1] + math.sin(a) * comp / 14))
    pts = catmull(pts, 3); N = len(pts) - 1
    l1, l2 = [], []
    for i, (x, y) in enumerate(pts):
        j = min(i, N - 1); dx, dy = pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]; L = math.hypot(dx, dy) or 1
        w = w0 * (1 - i / N) ** .8 + .4
        l1.append((x - dy / L * w, y + dx / L * w)); l2.append((x + dy / L * w, y - dx / L * w))
    pol = l1 + l2[::-1]
    G.fill(pol, cor)
    for i in range(3, N - 2, 3): G.traco([l1[i], l2[i]], .35, INK, .45)
    G.hachura(pol, ang + 90, 1.4, lambda p: 1 if p[1] > base[1] else 0, .5, op=.4)
    G.contorno(pol, .8)

for base, ang, comp, curv, w0 in [((100, 114), 168, 58, -18, 6.5), ((100, 126), 190, 62, 16, 6.5), ((100, 120), 204, 50, 26, 6)]:
    braco(base, ang, comp, curv, w0, PELE_D)
# tentáculos longos, com a clava na ponta
for base, ang, comp, curv in [((100, 130), 192, 100, -36), ((100, 112), 166, 92, 30)]:
    braco(base, ang, comp, curv, 2.6, PELE_L)
for base, ang, comp, curv, w0 in [((100, 110), 158, 56, 14, 7), ((100, 120), 180, 66, -10, 7.5), ((100, 130), 198, 56, -20, 7)]:
    braco(base, ang, comp, curv, w0, PELE)

# ---------- barbatana ondulada em volta do manto ----------
def borda(c, rx, ry, k=1.0, n=160):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + .022 * math.sin(t * 9) * k
        x = c[0] + rx * math.cos(t) * r * (1 + .12 * math.cos(t)); y = c[1] + ry * math.sin(t) * r
        out.append((x, y))
    return out
C = (236, 122)
fin = borda(C, 136, 58, 2.2)
G.fill(fin, FIN, .72)
for i in range(0, 160, 2):
    t = 2 * math.pi * i / 160
    a = (C[0] + 120 * math.cos(t) * (1 + .12 * math.cos(t)), C[1] + 48 * math.sin(t))
    b = (C[0] + 131 * math.cos(t) * (1 + .12 * math.cos(t)), C[1] + 55 * math.sin(t))
    G.traco([a, b], .4, FIN_D, .8)
G.contorno(fin, .8)

# ---------- manto com listras de zebra ----------
manto = borda(C, 120, 46, 0)
sh = luz(manto, (-.3, -1))
G.fill(manto, PELE)
G.fill(oval((232, 96), 80, 16, -2), PELE_L, .55)
for k in range(13):
    x = 140 + k * 15
    pts = [(x + math.sin(j / 2 + k) * 4, 84 + j * 5) for j in range(9)]
    pts = [p for p in pts if dentro(p, manto) and p[1] < 118]
    if len(pts) > 2: G.curva(pts, 1.6 + (k % 2) * .8, PELE_D, .85)
G.hachura(manto, -14, 2.0, sh, .5, op=.5)
G.hachura(manto, 40, 2.8, sh, .7, op=.35, w=.4)
G.pontilhado(manto, 700, lambda p: sh(p) ** 1.4)
for _ in range(40):
    x0, x1, y0, y1 = caixa(manto); p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, manto): G.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(.8, 1.8):.1f}" fill="{PAPER}" opacity=".55"/>')
G.contorno(manto, 1.4)

# ---------- cabeça e olho com pupila em W ----------
cab = forma([(94, 110), (104, 92), (126, 86), (146, 94), (152, 120), (146, 146), (124, 154), (102, 148), (94, 132)], 8)
G.fill(cab, PELE)
G.hachura(cab, -20, 1.8, luz(cab, (-.3, -1)), .5, op=.5)
G.pontilhado(cab, 160, lambda p: luz(cab, (-.3, -1))(p) ** 1.3)
G.contorno(cab, 1.2)
E = (122, 112)
G.add(f'<ellipse cx="{E[0]}" cy="{E[1]}" rx="12" ry="10" fill="{PELE_L}" stroke="{INK}" stroke-width="1"/>')
G.add(f'<ellipse cx="{E[0]}" cy="{E[1]}" rx="8.6" ry="7" fill="{AREIA}" stroke="{INK}" stroke-width=".7"/>')
G.traco([(E[0] - 7, E[1] - 2.5), (E[0] - 3.5, E[1] + 3), (E[0], E[1] - .5), (E[0] + 3.5, E[1] + 3), (E[0] + 7, E[1] - 2.5)], 2.6, INK)
G.add(f'<circle cx="{E[0] - 3}" cy="{E[1] - 4}" r="1.5" fill="{PAPER}"/>')
G.curva([(E[0] - 14, E[1] - 6), (E[0], E[1] - 15), (E[0] + 14, E[1] - 8)], 1.0, INK, .8)

G.salvar(OUT)
