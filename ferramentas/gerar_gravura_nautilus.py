#!/usr/bin/env python3
"""Gera img/jogos/arte/nautilus-math-gravura.svg: um náutilo (Nautilus pompilius) de perfil, no estilo das gravuras
de história natural do século XIX, como a cobra-coral do Coral.py e o caranguejo do Hermit.rs: contorno a traço,
hachura no lado da sombra, pontilhado, listras de tigre castanhas que nascem no umbigo e somem perto da abertura,
capuz manchado, olho e um feixe de tentáculos finos. Atrás, em creme, a espiral logarítmica r = a·e^(bθ) e seus
raios, gravados como linhas-guia: o assunto do jogo. Paleta do Nautilus.math (azul profundo, dourado e marfim).
Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_nautilus.py [saida.svg]"""
import math, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/nautilus-math-gravura.svg"
random.seed(1758)
W, H = 420, 340
INK = "#140f0c"
PAPER = "#f3ead2"
OURO = "#e8c46a"
CONCHA, CONCHA_D, CONCHA_L = "#f1e5c8", "#d8c29a", "#fbf4e2"
LISTRA, LISTRA_D = "#b05a30", "#7e3a1c"
CAPUZ, CAPUZ_D = "#9a5a36", "#6c3920"
CARNE, CARNE_D = "#e3b08a", "#b9805b"


def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def poly(pts): return line(pts) + "Z"


def catmull(pts, n=12, closed=False):
    P = (pts[-1:] + pts + pts[:2]) if closed else ([pts[0]] + pts + [pts[-1]])
    out = []
    for i in range(len(pts) if closed else len(pts) - 1):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            f = lambda a, b, c, d: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (3 * b - a - 3 * c + d) * t3)
            out.append((f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])))
    if not closed: out.append(pts[-1])
    return out


def dentro(p, pol):
    x, y = p; ok = False
    for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ok = not ok
    return ok


def caixa(pol):
    xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
    return min(xs), max(xs), min(ys), max(ys)


g = []  # camadas em ordem


def hachura(pol, ang, passo, escuro, limiar, op=.5, w=.55):
    """Linhas paralelas só onde escuro(p) > limiar: a sombra da gravura."""
    x0, x1, y0, y1 = caixa(pol)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    L = math.hypot(x1 - x0, y1 - y0)
    segs = []
    k = -L
    while k < L:
        run = []
        s = -L
        while s < L:
            p = (cx + nx * k + dx * s, cy + ny * k + dy * s)
            if dentro(p, pol) and escuro(p) > limiar: run.append(p)
            else:
                if len(run) > 1: segs.append((run[0], run[-1]))
                run = []
            s += 1.2
        if len(run) > 1: segs.append((run[0], run[-1]))
        k += passo
    g.append(f'<g stroke="{INK}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round">' +
             "".join(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}"/>' for a, b in segs) + '</g>')


def pontilhado(pol, n, escuro, r=(.35, .8), op=.55, cor=INK):
    x0, x1, y0, y1 = caixa(pol)
    out = []
    for _ in range(n * 8):
        p = (random.uniform(x0, x1), random.uniform(y0, y1))
        if dentro(p, pol) and random.random() < escuro(p):
            out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(*r):.2f}"/>')
        if len(out) >= n: break
    g.append(f'<g fill="{cor}" opacity="{op}">{"".join(out)}</g>')


def contorno(pol, w=1.4, cor=INK, op=1):
    g.append(f'<path d="{poly(pol)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linejoin="round" opacity="{op}"/>')


def traco(pts, w=1.0, cor=INK, op=1):
    g.append(f'<path d="{line(pts)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


# ---------- geometria da concha: espiral logarítmica, abertura virada para a direita ----------
C = (194.0, 150.0)
B = 0.178                      # cada volta cresce e^(2πb) ≈ 3,06 vezes
TE = 2 * math.pi * 3 - 0.95    # abertura embaixo, à direita: o bicho sai para a frente
A = 112 / math.exp(B * TE)


def R(t): return A * math.exp(B * t)


def P(t, r=None):
    r = R(t) if r is None else r
    return (C[0] + r * math.cos(t), C[1] - r * math.sin(t))


# ---------- fundo: a espiral e seus raios gravados em creme ----------
fundo = []
for k in range(14):  # raios a cada 2π/14, como as câmaras
    t = TE - k * 2 * math.pi / 14
    fundo.append(f'<path d="{line([P(t, 8), P(t, R(t) * 1.55)])}"/>')
esp = [P(TE - 4 * math.pi + i * .04, R(TE - 4 * math.pi + i * .04) * 1.5) for i in range(int(4 * math.pi / .04) + 1)]
fundo.append(f'<path d="{line(esp)}" stroke-width="1.1"/>')
for rr in (150, 196):
    fundo.append(f'<circle cx="{C[0]}" cy="{C[1]}" r="{rr}" stroke-dasharray="2 5"/>')
# o recorte é justo no bicho: as linhas-guia somem em degradê antes da borda, sem corte seco
VB = (88, 46, 272, 242)
MC = (VB[0] + VB[2] / 2, VB[1] + VB[3] / 2)
g.append(f'<defs><radialGradient id="nm-fade" cx="{MC[0]}" cy="{MC[1]}" r="{min(VB[2], VB[3]) / 2}" gradientUnits="userSpaceOnUse">'
         '<stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
         f'<mask id="nm-mask"><rect x="{VB[0]}" y="{VB[1]}" width="{VB[2]}" height="{VB[3]}" fill="url(#nm-fade)"/></mask></defs>')
g.append(f'<g fill="none" stroke="{OURO}" stroke-width=".7" opacity=".32" stroke-linecap="round" mask="url(#nm-mask)">{"".join(fundo)}</g>')

# bolhas
for c, r in [((318, 128), 4.2), ((328, 110), 2.6), ((313, 99), 1.8), ((334, 142), 2.1), ((301, 114), 1.4)]:
    g.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".7"/>')
    g.append(f'<path d="M{c[0] - r * .45:.1f},{c[1] - r * .2:.1f} a{r * .5:.1f},{r * .5:.1f} 0 0 1 {r * .45:.1f},{-r * .4:.1f}" fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".8"/>')

# ---------- cabeça: referencial da abertura ----------
fora, dentro_ = P(TE), P(TE - 2 * math.pi)       # lábio externo (embaixo) e encontro com a volta anterior (em cima)
AL = math.dist(fora, dentro_)
vx, vy = (fora[0] - dentro_[0]) / AL, (fora[1] - dentro_[1]) / AL   # ao longo da abertura, de cima para baixo
fx, fy = .97, -.24                                                    # para a frente


def Hd(s, f):
    """Ponto da cabeça: s = fração ao longo da abertura (0 em cima, 1 embaixo), f = distância para a frente."""
    return (dentro_[0] + vx * AL * s + fx * f, dentro_[1] + vy * AL * s + fy * f)


boca = Hd(.5, 0)


def tentaculo(base, comp, ang, curva, w0, cor, op=1, n=14):
    pts = [base]
    for i in range(1, n + 1):
        f = i / n
        a = ang + curva * f ** 1.6
        x, y = pts[-1]
        pts.append((x + math.cos(a) * comp / n, y + math.sin(a) * comp / n))
    pts = catmull(pts, 3)
    N = len(pts) - 1
    lado1, lado2 = [], []
    for i, (x, y) in enumerate(pts):
        j = min(i, N - 1)
        dx, dy = pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = w0 * (1 - i / N) ** .7 + .3
        lado1.append((x + nx * w, y + ny * w)); lado2.append((x - nx * w, y - ny * w))
    pol = lado1 + lado2[::-1]
    g.append(f'<path d="{poly(pol)}" fill="{cor}" opacity="{op}"/>')
    # sombra de um lado (meia-tinta) e contorno
    g.append(f'<path d="{line(lado2)}" fill="none" stroke="{CARNE_D if cor == CARNE else CAPUZ_D}" stroke-width="{w0 * .55:.2f}" opacity=".8" stroke-linecap="round"/>')
    contorno(pol, .55, INK, .85 * op)
    for i in range(3, N - 2, 3):   # sulcos anelados
        traco([lado1[i], lado2[i]], .35, INK, .45 * op)


# tentáculos de trás: mais escuros, saem por trás do funil
random.seed(7)
for k in range(10):
    s = .52 + k * .035
    tentaculo(Hd(s, 10), 42 + random.uniform(0, 18), math.radians(-6 + k * 7.5), math.radians(18 + random.uniform(-14, 26)), 2.0, CARNE_D, .95)

# ---------- concha ----------
borda = [P(TE - 2 * math.pi + i * .025) for i in range(int(2 * math.pi / .025) + 1)]
concha = borda[:]  # fecha pela abertura (de fora para o ponto da volta anterior)
g.append(f'<path d="{poly(concha)}" fill="{CONCHA}"/>')
# brilho suave no alto
g.append(f'<path d="{poly([P(t, R(t) * .93) for t in [TE - 2 * math.pi + 1.2 + i * .05 for i in range(40)]] + [P(t, R(t) * .72) for t in [TE - 2 * math.pi + 1.2 + (39 - i) * .05 for i in range(40)]])}" fill="{CONCHA_L}" opacity=".9"/>')

# listras de tigre: nascem perto do umbigo, engrossam, curvam para trás e param antes da abertura
random.seed(1758)
for k in range(13):
    t0 = TE - 2 * math.pi + .55 + k * .34
    if t0 > TE - 1.35: break
    larg = .085 + .03 * math.sin(k * 1.7)
    lado1, lado2 = [], []
    for j in range(15):
        f = j / 14                         # 0 = umbigo, 1 = borda
        r_in = R(t0 - 2 * math.pi) * 1.05
        r = r_in + (R(t0) * .995 - r_in) * f
        lag = -.5 * (1 - f) ** 1.6 + .05 * math.sin(f * 7 + k)   # curva para trás perto do umbigo
        w = larg * (.25 + .95 * f) + .02 * math.sin(f * 11 + k * 2)
        lado1.append(P(t0 + lag - w, r)); lado2.append(P(t0 + lag + w, r))
    pol = lado1 + lado2[::-1]
    g.append(f'<path d="{poly(pol)}" fill="{LISTRA}" opacity=".95"/>')
    contorno(pol, .45, LISTRA_D, .8)
    # listra fina de companhia, mais clara, em algumas
    if k % 2 == 0:
        fina = [P(t0 + .21 - .45 * (1 - j / 10) ** 1.6, R(t0 - 2 * math.pi) * 1.1 + (R(t0) * .96 - R(t0 - 2 * math.pi) * 1.1) * j / 10) for j in range(4, 11)]
        traco(fina, 1.6, LISTRA, .75)

# sombra: hachura na metade de baixo e à direita, pontilhado denso na borda inferior
def escuro_concha(p):
    dy = (p[1] - (C[1] - 40)) / 150
    dx = (p[0] - (C[0] - 60)) / 260
    return max(0, min(1, .55 * dy + .45 * dx))
hachura(concha, -28, 2.6, escuro_concha, .48, op=.5)
hachura(concha, 30, 3.4, escuro_concha, .7, op=.35, w=.45)
pontilhado(concha, 520, lambda p: escuro_concha(p) ** 1.4)
# linhas de crescimento finas acompanhando a borda (estrias)
for k in range(26):
    t = TE - .12 - k * .21
    if t < TE - 2 * math.pi + .2: break
    a, b = P(t, R(t - 2 * math.pi) * 1.08), P(t, R(t) * .985)
    m = P(t - .06, (R(t - 2 * math.pi) * 1.08 + R(t) * .985) / 2)
    traco(catmull([a, m, b], 6), .35, INK, .35)
# umbigo: calo escuro com anel
umb = [P(t, 8.5 + .5 * math.sin(5 * t)) for t in [i * 2 * math.pi / 40 for i in range(40)]]
g.append(f'<path d="{poly(umb)}" fill="{CONCHA_D}"/>')
pontilhado(umb, 60, lambda p: .9, op=.7)
contorno(umb, .9)
g.append(f'<circle cx="{C[0] + 1.5}" cy="{C[1] - 1}" r="3.4" fill="{INK}" opacity=".75"/>')
# contorno da concha e lábio da abertura
contorno(concha, 1.7)
traco([P(TE - 2 * math.pi, R(TE - 2 * math.pi)), fora], 1.3)

# ---------- capuz: couraça manchada que fecha a parte de cima da abertura ----------
cap = catmull([Hd(-.08, -6), Hd(-.14, 10), Hd(-.08, 26), Hd(.08, 38), Hd(.26, 40), Hd(.42, 33), Hd(.5, 20), Hd(.47, 6), Hd(.38, -4), Hd(.15, -8)], 10, closed=True)
g.append(f'<path d="{poly(cap)}" fill="{CAPUZ}"/>')
random.seed(31)
x0, x1, y0, y1 = caixa(cap)
manchas = []
for _ in range(900):
    p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, cap) and all(math.dist(p, q) > 5.2 for q in manchas):
        manchas.append(p)
    if len(manchas) > 44: break
g.append(f'<g fill="{CONCHA}" opacity=".85" stroke="{CAPUZ_D}" stroke-width=".5">' + "".join(
    f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{random.uniform(1.4, 2.6):.1f}" ry="{random.uniform(1, 1.8):.1f}" transform="rotate({random.uniform(-40, 40):.0f} {p[0]:.1f} {p[1]:.1f})"/>' for p in manchas) + '</g>')
cy_ = (y0 + y1) / 2
hachura(cap, 62, 2.0, lambda p: (p[1] - y0) / max(y1 - y0, 1) * .7 + (p[0] - x0) / max(x1 - x0, 1) * .4, .6, op=.6)
contorno(cap, 1.3)
# dobra do capuz (borda de baixo, mais grossa)
traco(catmull([Hd(.12, -6), Hd(.36, -2), Hd(.47, 8), Hd(.48, 22)], 8), 1.0, INK, .7)

# corpo e funil (sifão) embaixo
corpo = catmull([Hd(.42, -4), Hd(.5, 14), Hd(.62, 24), Hd(.84, 22), Hd(1.0, 12), Hd(1.02, -2), Hd(.8, -6)], 10, closed=True)
g.append(f'<path d="{poly(corpo)}" fill="{CARNE}"/>')
hachura(corpo, -24, 2.1, lambda p: (p[1] - boca[1]) / (AL * .55), .4, op=.5)
pontilhado(corpo, 70, lambda p: .5, op=.45)
contorno(corpo, 1.0)
funil = catmull([Hd(.86, 8), Hd(.92, 22), Hd(.99, 32), Hd(1.06, 30), Hd(1.03, 16), Hd(.98, 6)], 8, closed=True)
g.append(f'<path d="{poly(funil)}" fill="{CARNE_D}"/>')
hachura(funil, 40, 1.8, lambda p: 1, .5, op=.5)
contorno(funil, .9)

# olho: grande, de câmara (o náutilo não tem cristalino)
olho = Hd(.56, 13)
g.append(f'<ellipse cx="{olho[0]:.1f}" cy="{olho[1]:.1f}" rx="8.2" ry="7.4" fill="{CARNE_D}" stroke="{INK}" stroke-width="1.1"/>')
g.append(f'<ellipse cx="{olho[0] + .4:.1f}" cy="{olho[1] + .2:.1f}" rx="5.6" ry="5.1" fill="#3a2418"/>')
g.append(f'<circle cx="{olho[0] + .6:.1f}" cy="{olho[1] + .4:.1f}" r="3.1" fill="{INK}"/>')
g.append(f'<circle cx="{olho[0] - 1.6:.1f}" cy="{olho[1] - 1.9:.1f}" r="1.4" fill="{PAPER}"/>')
traco([(olho[0] - 9, olho[1] - 6), (olho[0] - 2, olho[1] - 9.5), (olho[0] + 7, olho[1] - 7.5)], .7, INK, .6)

# tentáculos da frente: feixe que se abre para a frente e para baixo, pontas curvas
random.seed(11)
for k in range(15):
    s = .6 + k * .022
    a = -14 + k * 5.2 + random.uniform(-3, 3)
    comp = 44 + 30 * math.sin(math.pi * (k + 1) / 16) + random.uniform(-6, 6)
    tentaculo(Hd(s, 20 + random.uniform(-2, 2)), comp, math.radians(a), math.radians(random.choice((1, 1, -1)) * random.uniform(14, 38)), 2.3, CARNE, 1)
# tentáculos oculares, curtinhos, à frente do olho
for a in (-30, -16):
    tentaculo(Hd(.5, 20), 18, math.radians(a), math.radians(14), 1.6, CARNE, 1, n=8)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB[0]} {VB[1]} {VB[2]} {VB[3]}" width="{VB[2]}" height="{VB[3]}" aria-hidden="true">'
       + "".join(g) + '</svg>\n')
with open(OUT, "w") as fh:
    fh.write(svg)
print(OUT, len(svg) // 1024, "KB")
