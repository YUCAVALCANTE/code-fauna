#!/usr/bin/env python3
"""Gera img/jogos/arte/silk-web-gravura.svg: uma aranha-de-jardim (tecelã de teia orbicular) no centro da
teia, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a
traço, pontilhado e hachura no corpo, pernas aneladas com cerdas, teia e galho gravados em creme.
A cor da aranha é a lavanda do Silk.web; as gotas de orvalho têm um toque furta-cor.
Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_silk.py [saida.svg]"""
import math, os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/silk-web-gravura.svg"
random.seed(1851)
W, H = 400, 420
INK = "#140e22"        # traço da gravura
PAPER = "#f3eefb"      # creme lavanda (mesma cor do texto do card)
ABD, ABD_L = "#cbbdf0", "#efe8fb"   # abdome
FOL = "#4a3a78"                     # folium (desenho escuro do abdome)
CEF = "#7c66b8"                     # cefalotórax
PERNA, ANEL = "#a996dc", "#2c2248"  # pernas e anéis
IRIS = ["#c9b8f2", "#8fd3d6", "#bfe0a6", "#f5c48f", "#f2a7c3"]
CX, CY = 206, 222                   # centro da teia

def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def poly(pts): return line(pts) + "Z"
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" aria-hidden="true">',
       '<style>.gota{animation:brilho 5s ease-in-out infinite}@keyframes brilho{0%,100%{opacity:.55}50%{opacity:1}}'
       '@media (prefers-reduced-motion:reduce){.gota{animation:none}}</style>']

# ---- galho gravado no alto, de onde a teia pende
galho = [(-10, 72), (60, 62), (140, 56), (220, 50), (300, 46), (410, 38)]
g = []
for k in range(len(galho) - 1):
    a, b = galho[k], galho[k + 1]
    g.append(f'<path d="{line([a, b])}" stroke-width="{5 - k * .6:.1f}"/>')
for k in range(60):  # casca: tracinhos ao longo do galho
    t = random.random(); i = min(int(t * (len(galho) - 1)), len(galho) - 2); u = t * (len(galho) - 1) - i
    x, y = lerp(galho[i], galho[i + 1], u)
    g.append(f'<path d="M{x:.1f},{y - 1.5:.1f} l{random.uniform(3, 7):.1f},{random.uniform(-.6, .6):.1f}" stroke-width=".6"/>')

def folha(cx, cy, ang, ln, wd):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (cx + ca * u - sa * v, cy + sa * u + ca * v)
    esq = [P(ln * k / 20, wd * math.sin(math.pi * k / 20) ** .8) for k in range(21)]
    dir_ = [P(ln * k / 20, -wd * math.sin(math.pi * k / 20) ** .8) for k in range(21)]
    g.append(f'<path d="{poly(esq + dir_[::-1])}" fill="none" stroke-width="1.2"/>')
    g.append(f'<path d="{line([P(0, 0), P(ln, 0)])}" stroke-width=".9"/>')
    for k in range(2, 18, 2):
        u = ln * k / 20; v = wd * math.sin(math.pi * k / 20) ** .8
        g.append(f'<path d="{line([P(u, 0), P(u + ln * .08, v * .9)])}" stroke-width=".6"/>')
        g.append(f'<path d="{line([P(u, 0), P(u + ln * .08, -v * .9)])}" stroke-width=".45" opacity=".7"/>')
for f in [(70, 62, .5, 70, 15), (150, 56, 1.2, 60, 13), (250, 48, .3, 80, 16), (330, 44, 1.0, 62, 13), (30, 70, 2.4, 55, 12), (200, 52, -.9, 54, 12)]:
    folha(*f)
svg.append(f'<g fill="none" stroke="{PAPER}" stroke-linecap="round" opacity=".55">{"".join(g)}</g>')

# ---- teia: moldura, raios e espiral que cede entre os raios
N = 26
angs = [-math.pi / 2 + i * 2 * math.pi / N + random.uniform(-.05, .05) for i in range(N)]
def raio_max(a):  # até onde vai o raio: limitado pelo galho em cima e pelo quadro nas outras direções
    dx, dy = math.cos(a), math.sin(a)
    lim = 200
    if dy < 0: lim = min(lim, (CY - 56) / -dy)
    if dy > 0: lim = min(lim, (H - 30 - CY) / dy)
    if dx > 0: lim = min(lim, (W - 8 - CX) / dx)
    if dx < 0: lim = min(lim, (CX - 8) / -dx)
    return lim * random.uniform(.9, 1)
R = [raio_max(a) for a in angs]
pt = lambda a, r: (CX + r * math.cos(a), CY + r * math.sin(a))
teia = []
for a, r in zip(angs, R):
    teia.append(f'<path d="{line([(CX, CY), pt(a, r)])}" stroke-width=".7"/>')
ends = [pt(a, r) for a, r in zip(angs, R)]
teia.append(f'<path d="{poly(ends)}" stroke-width=".9"/>')  # fio da moldura
for p in [(60, 64), (300, 46), (395, 150), (396, 400), (10, 330)]:  # fios de amarração
    q = min(ends, key=lambda e: math.dist(e, p))
    teia.append(f'<path d="{line([q, p])}" stroke-width=".7"/>')
espiral = []
PASSO = 8.4
for k in range(2, 26):
    rr = 10 + k * PASSO
    for i in range(N):
        j = (i + 1) % N
        a1, a2 = angs[i], angs[j] + (2 * math.pi if j == 0 else 0)
        if rr > R[i] - 5 or rr > R[j] - 5: continue
        x1, y1 = pt(a1, rr); x2, y2 = pt(a2, rr); xm, ym = pt((a1 + a2) / 2, rr * .965)
        espiral.append((k, i, f'M{x1:.1f},{y1:.1f} Q{xm:.1f},{ym:.1f} {x2:.1f},{y2:.1f}'))
teia.append(f'<path d="{" ".join(d for _, _, d in espiral)}" stroke-width=".6"/>')
svg.append(f'<g fill="none" stroke="{PAPER}" stroke-linecap="round" opacity=".38">{"".join(teia)}</g>')
# brilho furta-cor em alguns trechos da espiral, como luz batendo na seda
iris = []
for k, i, d in espiral:
    if (i + k // 3) % 7 in (0, 1) and random.random() < .7:
        iris.append(f'<path d="{d}" stroke="{IRIS[(i // 2 + k // 6) % len(IRIS)]}"/>')
svg.append(f'<g fill="none" stroke-width=".9" opacity=".55">{"".join(iris)}</g>')
# gotas de orvalho
gotas = []
for _ in range(26):
    k, i, d = random.choice(espiral)
    x, y = pt(angs[i] + random.uniform(.05, .2), 10 + k * PASSO)
    r = random.uniform(1.3, 2.6)
    gotas.append(f'<g class="gota" style="animation-delay:{-random.uniform(0, 5):.1f}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{random.choice(IRIS)}" fill-opacity=".35" stroke="{PAPER}" stroke-width=".7"/>'
                 f'<circle cx="{x - r * .35:.1f}" cy="{y - r * .35:.1f}" r="{r * .3:.1f}" fill="{PAPER}"/></g>')
svg.append("".join(gotas))
# sedimento de seda no centro (o "cubo" da teia)
hub = "".join(f'<path d="{line([pt(a, random.uniform(3, 9)), pt(a + 2.2, random.uniform(3, 9))])}"/>' for a in [i * .7 for i in range(18)])
svg.append(f'<g stroke="{PAPER}" stroke-width=".5" opacity=".6" fill="none">{hub}</g>')

# ---- aranha (vista de cima, cabeça para cima)
ar = []
def perna(base, pts, w0, w1):
    """Perna anelada: segmentos afinando, anel escuro em cada junta, hachura de um lado e cerdas."""
    cadeia = [base] + pts
    tot = sum(math.dist(a, b) for a, b in zip(cadeia, cadeia[1:]))
    d = 0
    for n, (a, b) in enumerate(zip(cadeia, cadeia[1:])):
        L = math.dist(a, b); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -ty, tx
        wa = w0 + (w1 - w0) * d / tot; wb = w0 + (w1 - w0) * (d + L) / tot
        quad = [(a[0] + nx * wa / 2, a[1] + ny * wa / 2), (b[0] + nx * wb / 2, b[1] + ny * wb / 2),
                (b[0] - nx * wb / 2, b[1] - ny * wb / 2), (a[0] - nx * wa / 2, a[1] - ny * wa / 2)]
        ar.append(f'<path d="{poly(quad)}" fill="{PERNA}" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>')
        # anel escuro perto do fim de cada segmento
        f0, f1 = lerp(a, b, .62), lerp(b, a, .06)
        anel = [(f0[0] + nx * wb * .52, f0[1] + ny * wb * .52), (f1[0] + nx * wb * .5, f1[1] + ny * wb * .5),
                (f1[0] - nx * wb * .5, f1[1] - ny * wb * .5), (f0[0] - nx * wb * .52, f0[1] - ny * wb * .52)]
        ar.append(f'<path d="{poly(anel)}" fill="{ANEL}"/>')
        for k in range(int(L / 2.4)):  # hachura do lado da sombra
            p = lerp(a, b, (k + .5) / int(L / 2.4) * .6)
            w = wa + (wb - wa) * (k + .5) / int(L / 2.4)
            ar.append(f'<path d="{line([(p[0] - nx * w * .05, p[1] - ny * w * .05), (p[0] - nx * w * .45, p[1] - ny * w * .45)])}" stroke="{INK}" stroke-width=".5" opacity=".6"/>')
        p = lerp(a, b, .3)
        ar.append(f'<path d="{line([(p[0] + nx * wa * .2, p[1] + ny * wa * .2), (lerp(a, b, .55)[0] + nx * wa * .25, lerp(a, b, .55)[1] + ny * wa * .25)])}" stroke="{PAPER}" stroke-width=".7" opacity=".55"/>')
        for k in range(int(L / 5)):  # cerdas
            p = lerp(a, b, (k + .7) / (L / 5 + .5)); s = 1 if k % 2 else -1; w = wb * .5
            ar.append(f'<path d="{line([(p[0] + nx * w * s, p[1] + ny * w * s), (p[0] + nx * (w + 3) * s + tx * 2.5, p[1] + ny * (w + 3) * s + ty * 2.5)])}" stroke="{INK}" stroke-width=".5"/>')
        d += L
    # garra
    a, b = cadeia[-2], cadeia[-1]; L = math.dist(a, b); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    ar.append(f'<path d="M{b[0]:.1f},{b[1]:.1f} q{tx * 3 - ty * 1.5:.1f},{ty * 3 + tx * 1.5:.1f} {tx * 2 - ty * 3:.1f},{ty * 2 + tx * 3:.1f}" stroke="{INK}" stroke-width=".8" fill="none"/>')

ce = (CX, CY - 12)   # cefalotórax
# pernas: (ângulo da base, juntas relativas ao centro do cefalotórax) — lado direito; o esquerdo é espelhado
PERNAS = [
    [(14, -14), (34, -38), (44, -60), (46, -86), (50, -104)],    # I, para a frente
    [(16, -6), (42, -20), (62, -30), (82, -46), (96, -56)],      # II
    [(16, 4), (36, 6), (48, 18), (62, 26), (70, 34)],            # III, curta
    [(12, 12), (34, 34), (40, 58), (54, 82), (60, 100)],         # IV, para trás
]
for lado in (-1, 1):
    for n, juntas in enumerate(PERNAS):
        pts = [(ce[0] + x * lado + random.uniform(-1, 1), ce[1] + y + random.uniform(-1, 1)) for x, y in juntas]
        perna(pts[0], pts[1:], 6.2 if n != 2 else 5.4, 2.4)
# pedipalpos
for lado in (-1, 1):
    perna((ce[0] + 6 * lado, ce[1] - 16), [(ce[0] + 11 * lado, ce[1] - 24), (ce[0] + 10 * lado, ce[1] - 31)], 3.4, 2)

# abdome: forma de gota larga, com folium escuro, cruz de pontos claros, pontilhado e hachura
ab = (CX, CY + 30)
def ovo(c, rx, ry, k=0.0, n=80):
    return [(c[0] + rx * math.sin(t) * (1 - k * math.cos(t)), c[1] - ry * math.cos(t)) for t in [2 * math.pi * i / n for i in range(n)]]
contorno = ovo(ab, 34, 40, .18)
ar.append(f'<path d="{poly(contorno)}" fill="{ABD}"/>')
# folium: faixa central recortada em ondas
fol_e, fol_d = [], []
for i in range(25):
    t = i / 24; y = ab[1] - 34 + t * 70
    w = (16 * math.sin(math.pi * (t * .9 + .08)) + 4) * (1 + .22 * math.sin(t * 6 * math.pi))
    fol_e.append((ab[0] - w, y)); fol_d.append((ab[0] + w, y))
ar.append(f'<path d="{poly(fol_e + fol_d[::-1])}" fill="{FOL}" opacity=".85"/>')
ar.append(f'<path d="{line(fol_e)} M{line(fol_d)[1:]}" stroke="{ABD_L}" stroke-width=".9" fill="none" opacity=".8"/>')
# cruz de pontos claros (como na aranha-de-jardim)
for x, y, r in [(0, -20, 2.6), (0, -12, 2.3), (0, -4, 2.6), (0, 4, 2.2), (0, 12, 1.8), (-8, -10, 2), (8, -10, 2), (-15, -11, 1.6), (15, -11, 1.6)]:
    ar.append(f'<circle cx="{ab[0] + x:.1f}" cy="{ab[1] + y:.1f}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width=".6"/>')
# pontilhado e hachura de sombra (luz vindo da esquerda)
pts_ = []
for _ in range(380):
    t = random.uniform(0, 2 * math.pi); u = random.random() ** .6
    x = ab[0] + 34 * u * math.sin(t) * (1 - .18 * math.cos(t)); y = ab[1] - 40 * u * math.cos(t)
    if random.random() < .35 + .5 * (x > ab[0]):
        pts_.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.4, .8):.1f}"/>')
ar.append(f'<g fill="{INK}" opacity=".55">{"".join(pts_)}</g>')
for i in range(26):
    t = math.pi * .15 + i * math.pi * .7 / 25
    a = (ab[0] + 33 * math.sin(t) * (1 - .18 * math.cos(t)), ab[1] - 39 * math.cos(t))
    b = (ab[0] + 24 * math.sin(t) * (1 - .18 * math.cos(t)), ab[1] - 29 * math.cos(t))
    ar.append(f'<path d="{line([a, b])}" stroke="{INK}" stroke-width=".7" opacity=".6"/>')
for i in range(4):  # brilho do lado da luz: arcos seguindo o contorno, no alto à esquerda
    rr = .86 - i * .07
    arco = [(ab[0] + 34 * rr * math.sin(t) * (1 - .18 * math.cos(t)), ab[1] - 40 * rr * math.cos(t)) for t in [-.35 - k * .06 for k in range(14 - i * 2)]]
    ar.append(f'<path d="{line(arco)}" stroke="{PAPER}" stroke-width="{.9 - i * .15:.2f}" fill="none" opacity=".6"/>')
ar.append(f'<path d="{poly(contorno)}" fill="none" stroke="{INK}" stroke-width="2"/>')
# fiandeiras
ar.append(f'<path d="M{ab[0] - 3},{ab[1] + 39} q3,6 6,0" fill="{CEF}" stroke="{INK}" stroke-width="1"/>')

# cefalotórax: escudo com sulcos radiais, olhos e quelíceras
cef = ovo(ce, 17, 19, -.12)
ar.append(f'<path d="{poly(cef)}" fill="{CEF}" stroke="{INK}" stroke-width="1.8"/>')
for i in range(8):
    a = -math.pi / 2 + (i - 3.5) * .55 + math.pi
    p0 = (ce[0] + 3 * math.cos(a), ce[1] + 2 + 3 * math.sin(a)); p1 = (ce[0] + 13 * math.cos(a), ce[1] + 2 + 14 * math.sin(a))
    ar.append(f'<path d="{line([p0, p1])}" stroke="{INK}" stroke-width=".7" opacity=".7"/>')
for i in range(12):
    x = ce[0] + 4 + i * .9; ar.append(f'<path d="{line([(x, ce[1] - 6 + i), (x + 5, ce[1] - 4 + i)])}" stroke="{INK}" stroke-width=".5" opacity=".5"/>')
ar.append(f'<path d="M{ce[0] - 9},{ce[1] - 8} q4,-5 8,-6" stroke="{PAPER}" stroke-width=".9" fill="none" opacity=".6"/>')
ar.append(f'<path d="M{ce[0]},{ce[1] - 2}v6" stroke="{INK}" stroke-width="1"/>')  # fóvea
for x, y, r in [(-4, -14, 1.7), (4, -14, 1.7), (-3, -10, 1.3), (3, -10, 1.3), (-8, -13, 1.1), (8, -13, 1.1), (-7.5, -10.5, 1), (7.5, -10.5, 1)]:
    ar.append(f'<circle cx="{ce[0] + x}" cy="{ce[1] + y}" r="{r}" fill="{INK}"/><circle cx="{ce[0] + x - .4}" cy="{ce[1] + y - .4}" r="{r * .35:.2f}" fill="{PAPER}"/>')
for lado in (-1, 1):
    ar.append(f'<path d="M{ce[0] + 1.5 * lado},{ce[1] - 18} q{4 * lado},-2 {4 * lado},-7 q{-2 * lado},2 {-4 * lado},2z" fill="{ANEL}" stroke="{INK}" stroke-width=".9"/>')
ESC = 1.5  # a aranha é o assunto da gravura: maior que o natural, como nas pranchas
svg.append('<defs><filter id="contorno" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="1.4" result="d"/>'
           f'<feFlood flood-color="{PAPER}" flood-opacity=".5"/><feComposite in2="d" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
svg.append(f'<g stroke-linecap="round" filter="url(#contorno)" transform="translate({CX} {CY}) scale({ESC}) translate({-CX} {-CY})">{"".join(ar)}</g>')
svg.append("</svg>")

os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w").write("\n".join(svg) + "\n")
print(OUT, os.path.getsize(OUT), "bytes")
