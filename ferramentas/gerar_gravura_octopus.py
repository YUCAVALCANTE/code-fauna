#!/usr/bin/env python3
"""Gera img/jogos/arte/octopus-alg-gravura.svg: um polvo-comum (Octopus vulgaris) em repouso, no estilo das gravuras
de história natural do século XIX, como a aranha do Silk.web, o caranguejo do Hermit.rs e o náutilo do Nautilus.math:
contorno a traço, hachura no lado da sombra, pontilhado, manto com papilas e manchas, olho com a pupila em fenda
horizontal, membrana entre os braços e oito braços que afinam até a ponta, com as ventosas à mostra onde enrolam.
Atrás, em creme, um grafo de nós e arestas com um caminho destacado: o assunto do jogo (muitos caminhos, uma solução
melhor). Paleta do Octopus.alg (ameixa, rosa, turquesa e âmbar). Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_octopus.py [saida.svg]"""
import math, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/octopus-alg-gravura.svg"
INK = "#1a0f14"
PAPER = "#fbeef3"
TURQ, AMBAR = "#3fb8af", "#f4b860"
PELE, PELE_L, PELE_D, PELE_DD = "#e88aa6", "#f6bccb", "#c2607f", "#8e3b5a"
VENTOSA, VENTOSA_D = "#fde9ee", "#e3a9b9"
VB = (14, 8, 336, 292)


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


g = []


def hachura(pol, ang, passo, escuro, limiar, op=.5, w=.5):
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
            s += 1.1
        if len(run) > 1: segs.append((run[0], run[-1]))
        k += passo
    if segs:
        g.append(f'<g stroke="{INK}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round">' +
                 "".join(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}"/>' for a, b in segs) + '</g>')


def pontilhado(pol, n, escuro, r=(.3, .75), op=.55, cor=INK):
    x0, x1, y0, y1 = caixa(pol)
    out = []
    for _ in range(n * 10):
        p = (random.uniform(x0, x1), random.uniform(y0, y1))
        if dentro(p, pol) and random.random() < escuro(p):
            out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(*r):.2f}"/>')
        if len(out) >= n: break
    if out: g.append(f'<g fill="{cor}" opacity="{op}">{"".join(out)}</g>')


def contorno(pol, w=1.3, cor=INK, op=1):
    g.append(f'<path d="{poly(pol)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linejoin="round" opacity="{op}"/>')


def traco(pts, w=1.0, cor=INK, op=1):
    g.append(f'<path d="{line(pts)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def luz(pol, fonte=(-.6, -.8)):
    """Sombra de 0 a 1 dentro da caixa da forma, com a luz vindo de cima à esquerda."""
    x0, x1, y0, y1 = caixa(pol)
    def f(p):
        u = (p[0] - x0) / max(x1 - x0, 1) - .5; v = (p[1] - y0) / max(y1 - y0, 1) - .5
        return max(0, min(1, .5 - (u * fonte[0] + v * fonte[1]) * 1.1))
    return f


# ---------- fundo: grafo gravado em creme, um caminho em turquesa ----------
random.seed(4021)
nos = [(40, 46), (86, 26), (132, 50), (60, 96), (290, 34), (326, 74), (262, 92), (312, 132), (30, 168),
       (322, 196), (286, 246), (54, 236), (104, 278), (244, 286), (176, 22), (226, 40)]
arestas = [(0, 1), (1, 2), (0, 3), (2, 3), (1, 14), (14, 15), (15, 4), (4, 5), (4, 6), (5, 6), (6, 7), (5, 7),
           (3, 8), (8, 11), (11, 12), (12, 13), (13, 10), (10, 9), (9, 7), (2, 14)]
caminho = [(0, 1), (1, 14), (14, 15), (15, 4), (4, 5), (5, 7)]
MC = (VB[0] + VB[2] / 2, VB[1] + VB[3] / 2)
g.append(f'<defs><radialGradient id="oa-fade" cx="{MC[0]}" cy="{MC[1]}" r="{max(VB[2], VB[3]) * .62:.0f}" gradientUnits="userSpaceOnUse">'
         '<stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
         f'<mask id="oa-mask"><rect x="{VB[0]}" y="{VB[1]}" width="{VB[2]}" height="{VB[3]}" fill="url(#oa-fade)"/></mask></defs>')
fundo = []
for a, b in arestas:
    if (a, b) in caminho: continue
    fundo.append(f'<path d="{line([nos[a], nos[b]])}" stroke-dasharray="1.5 3.5"/>')
for c in nos:
    fundo.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="3.2"/>')
g.append(f'<g fill="none" stroke="{PAPER}" stroke-width=".7" opacity=".38" stroke-linecap="round" mask="url(#oa-mask)">{"".join(fundo)}</g>')
cam = "".join(f'<path d="{line([nos[a], nos[b]])}"/>' for a, b in caminho)
g.append(f'<g fill="none" stroke="{TURQ}" stroke-width="1.1" opacity=".75" stroke-linecap="round" mask="url(#oa-mask)">{cam}</g>')
g.append(f'<g fill="{TURQ}" opacity=".8" mask="url(#oa-mask)">' + "".join(
    f'<circle cx="{nos[i][0]}" cy="{nos[i][1]}" r="2.4"/>' for i in (0, 1, 14, 15, 4, 5, 7)) + '</g>')

# bolhas subindo da ponta do manto
for c, r in [(296, 58), 3.6], [(306, 40), 2.4], [(298, 26), 1.6], [(312, 16), 1.1]:
    g.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".7"/>')
    g.append(f'<path d="M{c[0] - r * .45:.1f},{c[1] - r * .2:.1f} a{r * .5:.1f},{r * .5:.1f} 0 0 1 {r * .45:.1f},{-r * .4:.1f}" fill="none" stroke="{PAPER}" stroke-width=".6" opacity=".8"/>')


# ---------- braços ----------
def braco(base, ang, comp, onda, fase, enrola, w0, cor, escuro, frente=True, n=26):
    """Braço que afina até a ponta; 'enrola' curva a ponta em espiral; ventosas no lado de dentro da curva."""
    pts = [base]
    a = math.radians(ang)
    for i in range(1, n + 1):
        f = i / n
        da = math.radians(onda) * math.cos(f * math.pi * 1.2 + fase) / n * 2.2 + math.radians(enrola) * max(0, f - .55) ** 2 / n * 26
        a += da
        x, y = pts[-1]
        passo = comp / n * (1 - .45 * f)
        pts.append((x + math.cos(a) * passo, y + math.sin(a) * passo))
    pts = catmull(pts, 3)
    N = len(pts) - 1
    l1, l2, larg = [], [], []
    for i, (x, y) in enumerate(pts):
        j = min(i, N - 1)
        dx, dy = pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = w0 * (1 - i / N) ** .85 + .35
        larg.append(w)
        l1.append((x + nx * w, y + ny * w)); l2.append((x - nx * w, y - ny * w))
    lado_v = l2 if enrola > 0 else l1          # ventosas do lado de dentro da curva
    lado_s = l1 if enrola > 0 else l2
    pol = l1 + l2[::-1]
    g.append(f'<path d="{poly(pol)}" fill="{cor}"/>')
    # faixa clara da face oral e as ventosas, em duas fileiras alternadas
    meio_v = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(pts, lado_v)]
    faixa = lado_v + meio_v[::-1]
    g.append(f'<path d="{poly(faixa)}" fill="{PELE_L}" opacity=".7"/>')
    # sombra: meia-tinta e hachura no lado de fora
    meio_s = [((p[0] * .45 + q[0] * .55), (p[1] * .45 + q[1] * .55)) for p, q in zip(pts, lado_s)]
    sombra = lado_s + meio_s[::-1]
    g.append(f'<path d="{poly(sombra)}" fill="{escuro}" opacity=".55"/>')
    for i in range(2, N - 1, 2):
        if larg[i] > 1.1:
            traco([lado_s[i], meio_s[i]], .4, INK, .55)
    contorno(pol, .8 if frente else .65, INK, .95)
    # ventosas: círculo claro com anel e um ponto no centro, maiores perto da base
    for i in range(4, N - 3, 3):
        w = larg[i]
        if w < 1.0: break
        for lado, k in ((.62, 0), (.28, 1)):
            if (i // 3 + k) % 2: continue
            px = pts[i][0] + (lado_v[i][0] - pts[i][0]) * (lado + .25)
            py = pts[i][1] + (lado_v[i][1] - pts[i][1]) * (lado + .25)
            r = max(.55, w * .34)
            g.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.2f}" fill="{VENTOSA}" stroke="{INK}" stroke-width=".35"/>')
            if r > 1: g.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r * .38:.2f}" fill="{VENTOSA_D}"/>')
    # anéis finos na pele, de espaço em espaço
    for i in range(5, N - 4, 7):
        traco([l1[i], l2[i]], .3, INK, .35)
    return pol


# braços de trás, mais escuros e por trás do manto
random.seed(808)
TRAS = [((172, 162), 186, 150, 26, .3, -150, 9.0), ((186, 164), 222, 120, 24, 1.6, -170, 8.0),
        ((220, 164), 336, 130, 22, .9, 160, 8.6), ((230, 160), 304, 110, 30, 2.1, 180, 7.6)]
for base, ang, comp, onda, fase, enr, w0 in TRAS:
    braco(base, ang, comp, onda, fase, enr, w0, PELE_D, PELE_DD, frente=False)

# membrana entre os braços (a "saia") na base
membrana = catmull([(150, 166), (162, 186), (186, 198), (214, 196), (238, 184), (246, 166), (222, 160), (176, 158)], 10, closed=True)
g.append(f'<path d="{poly(membrana)}" fill="{PELE_D}"/>')
hachura(membrana, -30, 2.0, lambda p: (p[1] - 158) / 40, .3, op=.5)
pontilhado(membrana, 70, lambda p: .6, op=.4)
contorno(membrana, 1.0)

# ---------- braços da frente ----------
random.seed(77)
FRENTE = [((166, 160), 150, 150, 22, 2.4, 260, 10.5),
          ((178, 166), 116, 160, 28, .2, -440, 11.0),
          ((202, 170), 84, 140, 26, 1.2, 300, 11.0),
          ((224, 166), 44, 160, 24, 2.8, -420, 10.5)]
for base, ang, comp, onda, fase, enr, w0 in FRENTE:
    braco(base, ang, comp, onda, fase, enr, w0, PELE, PELE_D)

# ---------- manto: bolsa grande inclinada para trás, com papilas e manchas ----------
def oval(c, rx, ry, rot, n=72, deform=None):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + (deform(t) if deform else 0)
        x, y = rx * math.cos(t) * k, ry * math.sin(t) * k
        out.append((c[0] + x * ca - y * sa, c[1] + x * sa + y * ca))
    return out


corpo = catmull([(150, 160), (145, 134), (153, 108), (170, 92), (192, 80), (206, 62), (232, 42), (266, 32), (298, 40),
                 (314, 62), (310, 92), (290, 116), (262, 134), (244, 146), (236, 162), (214, 174), (182, 176)], 10, closed=True)
manto = corpo
g.append(f'<path d="{poly(corpo)}" fill="{PELE}"/>')
# brilho no alto do manto
brilho = oval((258, 58), 34, 13, -26)
g.append(f'<path d="{poly(brilho)}" fill="{PELE_L}" opacity=".75"/>')
random.seed(12)
# manchas irregulares (cromatóforos), mais densas no dorso
x0, x1, y0, y1 = caixa(corpo)
feitas = []
for _ in range(3000):
    p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, corpo) and all(math.dist(p, q) > 7 for q in feitas):
        feitas.append(p)
    if len(feitas) >= 46: break
g.append(f'<g fill="{PELE_D}" opacity=".55">' + "".join(
    f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{random.uniform(1.6, 3.4):.1f}" ry="{random.uniform(1, 2.2):.1f}" transform="rotate({random.uniform(-60, 20):.0f} {p[0]:.1f} {p[1]:.1f})"/>' for p in feitas) + '</g>')
sh = luz(corpo)
hachura(corpo, -32, 2.3, sh, .55, op=.5)
hachura(corpo, 28, 3.2, sh, .74, op=.35, w=.42)
pontilhado(corpo, 600, lambda p: sh(p) ** 1.5)
# papilas: pequenos relevos com luz em cima e sombra embaixo
random.seed(99)
feitas = []
for _ in range(4000):
    p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if dentro(p, corpo) and all(math.dist(p, q) > 6.5 for q in feitas):
        feitas.append(p)
    if len(feitas) >= 58: break
for p in feitas:
    r = random.uniform(.9, 1.7)
    g.append(f'<path d="M{p[0] - r:.1f},{p[1]:.1f} a{r:.1f},{r:.1f} 0 0 0 {2 * r:.1f},0" fill="none" stroke="{INK}" stroke-width=".45" opacity=".6"/>')
    g.append(f'<circle cx="{p[0] - r * .25:.1f}" cy="{p[1] - r * .35:.1f}" r="{r * .45:.2f}" fill="{PELE_L}"/>')
contorno(corpo, 1.5)
# dobra suave entre a cabeça e o manto
traco(catmull([(206, 66), (214, 92), (230, 118), (244, 144)], 8), .9, INK, .55)
traco(catmull([(212, 72), (220, 96), (234, 120)], 8), .45, INK, .35)
# sifão (funil) saindo do lado da cabeça
sifao = catmull([(234, 148), (246, 146), (256, 150), (258, 157), (248, 158), (236, 158)], 8, closed=True)
g.append(f'<path d="{poly(sifao)}" fill="{PELE_D}"/>')
hachura(sifao, 50, 1.6, lambda p: 1, .5, op=.5)
contorno(sifao, .9)

# ---------- olho: saliência, pálpebra, íris âmbar e pupila em fenda horizontal ----------
OC = (178, 116)
bossa = oval(OC, 15, 12.5, -12)
g.append(f'<path d="{poly(bossa)}" fill="{PELE}"/>')
hachura(bossa, -30, 1.8, luz(bossa), .6, op=.45)
contorno(bossa, 1.0)
g.append(f'<ellipse cx="{OC[0] + 1}" cy="{OC[1] + 1}" rx="8.6" ry="7.4" fill="{AMBAR}" stroke="{INK}" stroke-width="1" transform="rotate(-12 {OC[0] + 1} {OC[1] + 1})"/>')
for k in range(14):  # estrias da íris
    t = 2 * math.pi * k / 14
    a = (OC[0] + 1 + 3.6 * math.cos(t), OC[1] + 1 + 3.1 * math.sin(t))
    b = (OC[0] + 1 + 7.8 * math.cos(t), OC[1] + 1 + 6.6 * math.sin(t))
    traco([a, b], .35, "#a8742a", .8)
g.append(f'<rect x="{OC[0] - 5.2:.1f}" y="{OC[1] - .6:.1f}" width="12.4" height="3.6" rx="1.8" fill="{INK}" transform="rotate(-12 {OC[0] + 1} {OC[1] + 1})"/>')
g.append(f'<circle cx="{OC[0] - 2.2}" cy="{OC[1] - 3}" r="1.5" fill="{PAPER}"/>')
# pálpebra de cima, grossa, e cílios de pele
traco(catmull([(OC[0] - 12, OC[1] - 2), (OC[0] - 4, OC[1] - 9.5), (OC[0] + 7, OC[1] - 9), (OC[0] + 12, OC[1] - 3)], 8), 1.4, INK, .9)
for dx in (-7, -2, 3, 8):
    traco([(OC[0] + dx, OC[1] - 10), (OC[0] + dx + 1, OC[1] - 13.5)], .5, INK, .6)

# uma ponta de braço segura uma chave âmbar (o arquivo do jogo), pousada no chão
chave_c = (102, 262)
g.append(f'<g transform="rotate(-18 {chave_c[0]} {chave_c[1]})">'
         f'<circle cx="{chave_c[0]}" cy="{chave_c[1]}" r="7" fill="{AMBAR}" stroke="{INK}" stroke-width="1"/>'
         f'<circle cx="{chave_c[0]}" cy="{chave_c[1]}" r="2.6" fill="#3a1f4a" stroke="{INK}" stroke-width=".6"/>'
         f'<rect x="{chave_c[0] + 6}" y="{chave_c[1] - 1.8}" width="26" height="3.6" fill="{AMBAR}" stroke="{INK}" stroke-width=".9"/>'
         f'<rect x="{chave_c[0] + 24}" y="{chave_c[1] + 1.6}" width="3" height="5" fill="{AMBAR}" stroke="{INK}" stroke-width=".7"/>'
         f'<rect x="{chave_c[0] + 29}" y="{chave_c[1] + 1.6}" width="3" height="3.4" fill="{AMBAR}" stroke="{INK}" stroke-width=".7"/>'
         f'<path d="M{chave_c[0] + 8},{chave_c[1] - .6} h20" stroke="#a8742a" stroke-width=".5"/></g>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB[0]} {VB[1]} {VB[2]} {VB[3]}" width="{VB[2]}" height="{VB[3]}" aria-hidden="true">'
       + "".join(g) + '</svg>\n')
with open(OUT, "w") as fh:
    fh.write(svg)
print(OUT, len(svg) // 1024, "KB")
