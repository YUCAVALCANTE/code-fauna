#!/usr/bin/env python3
"""Gera img/jogos/arte/hermit-rs-gravura.svg: um caranguejo-eremita saindo de uma concha de búzio, no estilo
das gravuras de história natural do século XIX, como a cobra-coral do Coral.py e a aranha do Silk.web:
contorno a traço, pontilhado e hachura, patas segmentadas com cerdas, concha com costelas e faixas,
areia gravada em creme. O caranguejo tem o cobre do Hermit.rs, salpicado de pintas claras como nos
caranguejos-eremitas de praia; a concha tem o creme e o ocre da paleta do jogo.
Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_hermit.py [saida.svg]"""
import math, os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/hermit-rs-gravura.svg"
random.seed(1859)
W, H = 400, 420
INK = "#15110f"                       # traço da gravura
PAPER = "#f5efe6"                     # creme (mesma cor do texto do card)
CASCO, CASCO_D = "#d9854c", "#a8572f"   # cobre do caranguejo
CASCO_L = "#f0a06a"
CONCHA, CONCHA_D = "#efe2cc", "#c9a877"  # creme e ocre da concha
FAIXA = "#9a6a3c"                       # faixas castanhas da concha
OLHO = "#0f0c0b"

def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def poly(pts): return line(pts) + "Z"
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

def catmull(pts, n=16):
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            f = lambda a, b, c, d: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (3 * b - a - 3 * c + d) * t3)
            out.append((f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])))
    out.append(pts[-1]); return out

def elipse(c, rx, ry, rot=0.0, n=72):
    ca, sa = math.cos(rot), math.sin(rot)
    return [(c[0] + rx * math.cos(t) * ca - ry * math.sin(t) * sa, c[1] + rx * math.cos(t) * sa + ry * math.sin(t) * ca)
            for t in [2 * math.pi * i / n for i in range(n)]]

def dentro(p, pol):
    x, y = p; ok = False
    for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ok = not ok
    return ok

def pontilhar(pol, n, r=(.4, .8), lado=None, cor=INK, op=.5):
    xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
    out = []
    for _ in range(n * 3):
        p = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
        if not dentro(p, pol): continue
        if lado and random.random() > lado(p): continue
        out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(*r):.1f}"/>')
        if len(out) >= n: break
    return f'<g fill="{cor}" opacity="{op}">{"".join(out)}</g>'

def pintas(pol, n, r=(.9, 1.8)):
    """Pintas claras com contorno fino, como no exoesqueleto dos caranguejos-eremitas de praia."""
    xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
    out = []
    for _ in range(n * 4):
        p = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
        if not dentro(p, pol): continue
        out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(*r):.1f}"/>')
        if len(out) >= n: break
    return f'<g fill="{PAPER}" stroke="{INK}" stroke-width=".35" opacity=".9">{"".join(out)}</g>'

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 120 {W} {H - 120}" aria-hidden="true">',
       '<style>.antena{transform-box:fill-box;transform-origin:0 100%;animation:sonda 6s ease-in-out infinite}'
       '.antena.b{animation-delay:-2.4s}@keyframes sonda{0%,100%{transform:rotate(0)}50%{transform:rotate(-2.2deg)}}'
       '@media (prefers-reduced-motion:reduce){.antena{animation:none}}</style>']

# ---- areia gravada: linha do chão, ondulações, grãos e duas conchinhas
CHAO = 352
g = []
g.append(f'<path d="{line([(0, CHAO + 4), (90, CHAO + 1), (200, CHAO), (300, CHAO + 2), (400, CHAO - 1)])}" stroke-width="1.3"/>')
for k in range(9):  # ondulações deixadas pelo vento
    y = CHAO + 12 + k * 7 + random.uniform(-1.5, 1.5); x0 = random.uniform(-20, 120); x1 = x0 + random.uniform(120, 260)
    pts = [(x0 + (x1 - x0) * i / 12, y + 1.6 * math.sin(i * .9 + k)) for i in range(13)]
    g.append(f'<path d="{line(pts)}" stroke-width="{.8 - k * .05:.2f}"/>')
for _ in range(240):  # grãos de areia
    x = random.uniform(0, W); y = CHAO + 4 + random.random() ** 1.4 * 64
    g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.3, .9):.1f}" fill="{PAPER}" stroke="none"/>')
for cx, cy, s in [(46, CHAO + 22, 1), (372, CHAO + 30, .8)]:  # conchinhas soltas
    leque = [(cx + 12 * s * math.cos(t), cy - 9 * s * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]]
    g.append(f'<path d="{poly(leque)}" stroke-width=".9"/>')
    for i in range(1, 6):
        t = math.pi * i / 6
        g.append(f'<path d="{line([(cx, cy), (cx + 11 * s * math.cos(t), cy - 8 * s * math.sin(t))])}" stroke-width=".5"/>')
svg.append(f'<g fill="none" stroke="{PAPER}" stroke-linecap="round" opacity=".5">{"".join(g)}</g>')
# sombra do bicho na areia: hachura horizontal
sombra = []
for k in range(10):
    y = CHAO - 2 + k * 2.2; w = 150 - k * 11
    sombra.append(f'<path d="M{205 - w:.1f},{y:.1f} h{2 * w:.1f}"/>')
svg.append(f'<g stroke="{INK}" stroke-width="1" opacity=".55">{"".join(sombra)}</g>')

art = []

# ---- concha de búzio: espira para trás e para cima, abertura virada para a direita
EIXO = [(214, 246), (164, 214), (134, 193), (116, 180), (106, 173)]   # do corpo à ponta
RAIOS = [(76, 62), (46, 40), (29, 26), (17, 15), (9, 8)]
ROT = math.atan2(EIXO[-1][1] - EIXO[0][1], EIXO[-1][0] - EIXO[0][0])
voltas = []
for n in range(len(EIXO) - 1, -1, -1):   # da ponta para o corpo, cada volta cobre a anterior
    c = EIXO[n]; rx, ry = RAIOS[n]
    pol = elipse(c, rx, ry, ROT + math.pi / 2 * 0, 96)
    voltas.append((n, c, rx, ry, pol))
def casco_convexo(pts):
    pts = sorted(set((round(x, 1), round(y, 1)) for x, y in pts))
    cruz = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    baixo, cima = [], []
    for p in pts:
        while len(baixo) >= 2 and cruz(baixo[-2], baixo[-1], p) <= 0: baixo.pop()
        baixo.append(p)
    for p in reversed(pts):
        while len(cima) >= 2 and cruz(cima[-2], cima[-1], p) <= 0: cima.pop()
        cima.append(p)
    return baixo[:-1] + cima[:-1]
SILHUETA = casco_convexo([q for _, _, _, _, pol in voltas for q in pol])
art.append(f'<path d="{poly(SILHUETA)}" fill="{CONCHA_D}"/>')   # o fundo das suturas fica em ocre
for n, c, rx, ry, pol in voltas:
    art.append(f'<path d="{poly(pol)}" fill="{CONCHA}"/>')
    # faixas castanhas em espiral: arcos paralelos ao eixo
    for f in (-.45, .05, .5):
        arco = []
        for i in range(31):
            t = math.pi * (.15 + .7 * i / 30)
            u = math.cos(t); v = f * ry * .9 + math.sin(t) * ry * .08
            x = c[0] + u * rx * math.cos(ROT) - v * math.sin(ROT); y = c[1] + u * rx * math.sin(ROT) + v * math.cos(ROT)
            arco.append((x, y))
        art.append(f'<path d="{line(arco)}" stroke="{FAIXA}" stroke-width="{max(1.2, ry * .16):.1f}" opacity=".55" fill="none"/>')
    # costelas axiais: curvas atravessando a volta
    nc = max(4, int(rx / 5))
    for i in range(nc):
        t = -.85 + 1.7 * (i + .5) / nc
        u0 = math.sin(t)
        cost = []
        for j in range(15):
            s = -1 + 2 * j / 14
            u = u0 * math.sqrt(max(0, 1 - s * s)) * .98; v = s * ry * .96
            x = c[0] + u * rx * math.cos(ROT) - v * math.sin(ROT); y = c[1] + u * rx * math.sin(ROT) + v * math.cos(ROT)
            cost.append((x, y))
        art.append(f'<path d="{line(cost)}" stroke="{INK}" stroke-width="{.9 if n == 0 else .7}" fill="none" opacity=".75"/>')
        sh = [(p[0] + 1.6, p[1] + .8) for p in cost]
        art.append(f'<path d="{line(sh)}" stroke="{PAPER}" stroke-width=".7" fill="none" opacity=".7"/>')
    # sombra embaixo: pontilhado mais denso do lado de baixo e da direita
    art.append(pontilhar(pol, int(rx * ry / 30), lado=lambda p, c=c: .15 + .85 * ((p[1] - c[1]) > 0)))
    # sutura com a volta seguinte
    art.append(f'<path d="{poly(pol)}" fill="none" stroke="{INK}" stroke-width="{1.4 if n == 0 else .9}"/>')
art.append(f'<path d="{poly(SILHUETA)}" fill="none" stroke="{INK}" stroke-width="2"/>')
c, (rx, ry) = EIXO[0], RAIOS[0]
# brilho do lado da luz (alto à esquerda) na volta do corpo
for i in range(4):
    rr = .84 - i * .08
    arco = [(c[0] + rx * rr * math.cos(t) * math.cos(ROT) - ry * rr * math.sin(t) * math.sin(ROT),
             c[1] + rx * rr * math.cos(t) * math.sin(ROT) + ry * rr * math.sin(t) * math.cos(ROT)) for t in [-1.9 + k * .07 for k in range(16 - i * 3)]]
    art.append(f'<path d="{line(arco)}" stroke="{PAPER}" stroke-width="{1.2 - i * .2:.2f}" fill="none" opacity=".75"/>')
# abertura: escura, com lábio espesso
AB = (272, 266)
abertura = elipse(AB, 24, 40, -.35, 60)
art.append(f'<path d="{poly(elipse(AB, 29, 46, -.35, 60))}" fill="{CONCHA_D}" stroke="{INK}" stroke-width="1.6"/>')
art.append(f'<path d="{poly(abertura)}" fill="{INK}"/>')
for i in range(14):  # brilho nacarado na borda interna
    t = -2.6 + i * .13
    p = (AB[0] + 20 * math.cos(t) * math.cos(-.35) - 36 * math.sin(t) * math.sin(-.35), AB[1] + 20 * math.cos(t) * math.sin(-.35) + 36 * math.sin(t) * math.cos(-.35))
    art.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r=".9" fill="{PAPER}" opacity=".5"/>')

# ---- caranguejo: patas segmentadas, quelípodes, carapaça, olhos e antenas
def pata(cadeia, w0, w1, cor=CASCO, pint=True, cerdas=True):
    """Pata segmentada: cada artículo é um trapézio com juntas escuras, hachura de sombra, pintas e cerdas."""
    tot = sum(math.dist(a, b) for a, b in zip(cadeia, cadeia[1:]))
    d = 0
    for a, b in zip(cadeia, cadeia[1:]):
        L = math.dist(a, b); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -ty, tx
        wa = w0 + (w1 - w0) * d / tot; wb = w0 + (w1 - w0) * (d + L) / tot
        q = [(a[0] + nx * wa / 2, a[1] + ny * wa / 2), lerp(a, b, .5), (b[0] + nx * wb / 2, b[1] + ny * wb / 2),
             (b[0] - nx * wb / 2, b[1] - ny * wb / 2), (a[0] - nx * wa / 2, a[1] - ny * wa / 2)]
        q[1] = (q[1][0] + nx * (wa + wb) * .3, q[1][1] + ny * (wa + wb) * .3)   # artículo levemente inchado
        art.append(f'<path d="{poly(q)}" fill="{cor}" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>')
        for k in range(max(2, int(L / 2.6))):   # hachura do lado de baixo
            p = lerp(a, b, (k + .5) / max(2, int(L / 2.6)))
            w = wa + (wb - wa) * (k + .5) / max(2, int(L / 2.6))
            art.append(f'<path d="{line([(p[0] - nx * w * .1, p[1] - ny * w * .1), (p[0] - nx * w * .46, p[1] - ny * w * .46)])}" stroke="{INK}" stroke-width=".5" opacity=".55"/>')
        hl = [(lerp(a, b, .15)[0] + nx * wa * .22, lerp(a, b, .15)[1] + ny * wa * .22), (lerp(a, b, .7)[0] + nx * wb * .22, lerp(a, b, .7)[1] + ny * wb * .22)]
        art.append(f'<path d="{line(hl)}" stroke="{CASCO_L}" stroke-width="{max(.8, wa * .16):.1f}" opacity=".8"/>')
        if pint:
            for k in range(int(L / 4)):
                p = lerp(a, b, random.uniform(.1, .9)); s = random.uniform(-.3, .35)
                art.append(f'<circle cx="{p[0] + nx * wa * s:.1f}" cy="{p[1] + ny * wa * s:.1f}" r="{random.uniform(.6, 1.2):.1f}" fill="{PAPER}" stroke="{INK}" stroke-width=".3"/>')
        if cerdas:
            for k in range(int(L / 5)):
                p = lerp(a, b, (k + .6) / (L / 5 + .4)); s = -1 if k % 3 else 1; w = (wa + wb) / 4
                art.append(f'<path d="{line([(p[0] + nx * w * s, p[1] + ny * w * s), (p[0] + nx * (w + 2.6) * s + tx * 2.2, p[1] + ny * (w + 2.6) * s + ty * 2.2)])}" stroke="{INK}" stroke-width=".45"/>')
        # junta escura
        art.append(f'<path d="{line([(b[0] + nx * wb * .5, b[1] + ny * wb * .5), (b[0] - nx * wb * .5, b[1] - ny * wb * .5)])}" stroke="{INK}" stroke-width="1.3"/>')
        d += L
    a, b = cadeia[-2], cadeia[-1]; L = math.dist(a, b); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    art.append(f'<path d="M{b[0]:.1f},{b[1]:.1f} l{tx * 4.5 + ty * 1.2:.1f},{ty * 4.5 - tx * 1.2:.1f}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>')  # unha

CONCHA_FIM = len(art)
# patas do lado de lá (mais escuras, atrás do corpo)
for cad in ([(268, 262), (250, 292), (248, 324), (238, 352)], [(276, 266), (272, 300), (270, 330), (262, 353)]):
    pata(cad, 12, 5, cor=CASCO_D, pint=False)
# quelípode esquerdo (menor), atrás
pata([(282, 250), (300, 272), (316, 284)], 10, 9, cor=CASCO_D, pint=False)
pinca_e = catmull([(312, 276), (326, 270), (340, 278), (344, 292), (334, 302), (318, 298), (312, 286), (312, 276)], 6)
art.append(f'<path d="{poly(pinca_e)}" fill="{CASCO_D}" stroke="{INK}" stroke-width="1.1"/>')

# carapaça (escudo cefálico) saindo da abertura
car = catmull([(258, 236), (276, 222), (300, 220), (316, 230), (318, 248), (306, 262), (282, 266), (262, 258), (258, 236)], 8)
art.append(f'<path d="{poly(car)}" fill="{CASCO}" stroke="{INK}" stroke-width="1.6"/>')
art.append(pintas(car, 26))
art.append(pontilhar(car, 90, lado=lambda p: .2 + .8 * (p[1] > 246)))
art.append(f'<path d="M270,232 q16,-10 34,-6" stroke="{CASCO_L}" stroke-width="1.6" fill="none" opacity=".85"/>')
art.append(f'<path d="M272,246 q18,4 38,-2" stroke="{INK}" stroke-width=".8" fill="none" opacity=".7"/>')   # sulco cervical

# patas do lado de cá (caminhantes), na frente da concha
for cad, w in (([(286, 262), (306, 288), (302, 322), (290, 353)], 15), ([(302, 258), (332, 280), (344, 316), (348, 352)], 14)):
    pata(cad, w, 6)

# antenas: longas, finas e aneladas, para a frente e para baixo
for cls, pts in (("antena", [(314, 228), (336, 220), (356, 232), (370, 256), (378, 290)]),
                 ("antena b", [(316, 234), (340, 240), (358, 260), (366, 288), (370, 318)])):
    cur = catmull(pts, 10)
    aneis = "".join(f'<path d="{line([cur[i], cur[i + 1]])}" stroke="{CASCO if i % 4 < 2 else CASCO_D}" stroke-width="{2.4 - 1.8 * i / len(cur):.2f}"/>' for i in range(len(cur) - 1))
    svg_ant = f'<g class="{cls}" stroke-linecap="round"><path d="{line(cur)}" stroke="{INK}" stroke-width="3.4" fill="none"/>{aneis}</g>'
    art.append(svg_ant)
# antênulas curtas e bifurcadas
for x0, y0, dx in ((312, 222, 10), (306, 220, 6)):
    art.append(f'<path d="M{x0},{y0} q{dx},-14 {dx + 4},-22 M{x0 + dx * .8:.1f},{y0 - 14} l5,-4" stroke="{INK}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')

# pedúnculos oculares e olhos: altos e escuros, com reflexo
for base, topo, r in (((296, 222), (300, 186), 7.2), ((306, 224), (318, 190), 7.6)):
    pata([base, topo], 6.5, 5.2, pint=False, cerdas=False)
    ol = elipse((topo[0] + 1, topo[1] - 6), r * .86, r * 1.15, .15, 40)
    art.append(f'<path d="{poly(ol)}" fill="{OLHO}" stroke="{INK}" stroke-width="1.2"/>')
    art.append(f'<ellipse cx="{topo[0] - 1.5:.1f}" cy="{topo[1] - 10:.1f}" rx="2.2" ry="3.4" fill="{PAPER}" opacity=".85" transform="rotate(-18 {topo[0] - 1.5:.1f} {topo[1] - 10:.1f})"/>')

# quelípode direito: grande, com a mão (própodo) arredondada e granulosa
pata([(298, 250), (318, 266), (334, 262)], 14, 13)
mao = catmull([(328, 252), (350, 244), (372, 254), (380, 276), (372, 300), (352, 310), (334, 302), (326, 282), (328, 252)], 8)
art.append(f'<path d="{poly(mao)}" fill="{CASCO}" stroke="{INK}" stroke-width="1.7"/>')
art.append(pintas(mao, 40, (.8, 1.7)))
art.append(pontilhar(mao, 140, lado=lambda p: .15 + .85 * (p[1] > 280)))
art.append(f'<path d="M336,262 q16,-12 34,-4" stroke="{CASCO_L}" stroke-width="2.2" fill="none" opacity=".85"/>')
for i in range(9):   # hachura da sombra embaixo da mão
    t = .3 + i * .17
    p0 = (352 + 26 * math.cos(t), 278 + 30 * math.sin(t)); p1 = (352 + 18 * math.cos(t), 278 + 21 * math.sin(t))
    art.append(f'<path d="{line([p0, p1])}" stroke="{INK}" stroke-width=".7" opacity=".6"/>')
# dedo fixo e dedo móvel (dáctilo), com dentículos
dedo_f = catmull([(358, 304), (366, 318), (372, 336), (364, 334), (352, 314)], 6)
dedo_m = catmull([(376, 290), (386, 306), (384, 328), (376, 334), (374, 314), (368, 300)], 6)
for dd in (dedo_f, dedo_m):
    art.append(f'<path d="{poly(dd)}" fill="{CASCO_D}" stroke="{INK}" stroke-width="1.3"/>')
    art.append(pintas(dd, 5, (.6, 1)))
for i in range(5):
    p = lerp((368, 312), (373, 330), i / 4)
    art.append(f'<path d="M{p[0]:.1f},{p[1]:.1f} l2.4,-1" stroke="{PAPER}" stroke-width=".8"/>')

ESC = 1.0
svg.append('<defs><filter id="contorno-h" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="1.4" result="d"/>'
           f'<feFlood flood-color="{PAPER}" flood-opacity=".5"/><feComposite in2="d" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
CRAB = 1.16   # o caranguejo é o assunto da gravura: maior que o natural, como nas pranchas
svg.append(f'<g stroke-linecap="round" filter="url(#contorno-h)">{"".join(art[:CONCHA_FIM])}'
           f'<g transform="translate(296 352) scale({CRAB}) translate(-296 -352)">{"".join(art[CONCHA_FIM:])}</g></g>')
svg.append("</svg>")

os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w").write("\n".join(svg) + "\n")
print(OUT, os.path.getsize(OUT), "bytes")
