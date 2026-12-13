"""Ferramentas comuns das gravuras dos pôsteres (estilo das pranchas de história natural do século XIX, como a
cobra-coral do Coral.py): contorno a traço, hachura no lado da sombra, pontilhado, pelo e penas em traços curtos.
Cada jogo tem seu gerador (ferramentas/gerar_gravura_<jogo>.py) que importa este módulo."""
import math, random


def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def poly(pts): return line(pts) + "Z"


def catmull(pts, n=10, closed=False):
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


def forma(pts, n=10): return catmull(pts, n, closed=True)


def oval(c, rx, ry, rot=0, n=64):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + rx * math.cos(t) * ca - ry * math.sin(t) * sa, c[1] + rx * math.cos(t) * sa + ry * math.sin(t) * ca)
            for t in (2 * math.pi * i / n for i in range(n))]


def dentro(p, pol):
    x, y = p; ok = False
    for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ok = not ok
    return ok


def caixa(pol):
    xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
    return min(xs), max(xs), min(ys), max(ys)


def luz(pol, fonte=(-.6, -.8), forca=1.1):
    """Sombra de 0 a 1 dentro da caixa da forma, com a luz vindo de cima à esquerda."""
    x0, x1, y0, y1 = caixa(pol)
    def f(p):
        u = (p[0] - x0) / max(x1 - x0, 1) - .5; v = (p[1] - y0) / max(y1 - y0, 1) - .5
        return max(0, min(1, .5 - (u * fonte[0] + v * fonte[1]) * forca))
    return f


class Gravura:
    def __init__(self, vb, ink, paper, seed=1):
        self.vb, self.ink, self.paper, self.g = vb, ink, paper, []
        random.seed(seed)

    def add(self, s): self.g.append(s)

    def fill(self, pol, cor, op=1):
        self.g.append(f'<path d="{poly(pol)}" fill="{cor}"' + (f' opacity="{op}"' if op != 1 else '') + '/>')

    def contorno(self, pol, w=1.3, cor=None, op=1):
        self.g.append(f'<path d="{poly(pol)}" fill="none" stroke="{cor or self.ink}" stroke-width="{w}" stroke-linejoin="round" opacity="{op}"/>')

    def traco(self, pts, w=1.0, cor=None, op=1):
        self.g.append(f'<path d="{line(pts)}" fill="none" stroke="{cor or self.ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')

    def curva(self, pts, w=1.0, cor=None, op=1, n=8): self.traco(catmull(pts, n), w, cor, op)

    def hachura(self, pol, ang, passo, escuro, limiar, op=.5, w=.5, cor=None):
        """Linhas paralelas só onde escuro(p) > limiar: a sombra da gravura."""
        x0, x1, y0, y1 = caixa(pol)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
        L = math.hypot(x1 - x0, y1 - y0) / 2 + 2
        segs, k = [], -L
        while k < L:
            run, s = [], -L
            while s < L:
                p = (cx + nx * k + dx * s, cy + ny * k + dy * s)
                if dentro(p, pol) and escuro(p) > limiar: run.append(p)
                else:
                    if len(run) > 1: segs.append((run[0], run[-1]))
                    run = []
                s += 1.0
            if len(run) > 1: segs.append((run[0], run[-1]))
            k += passo
        if segs:
            self.g.append(f'<g stroke="{cor or self.ink}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round">' +
                          "".join(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}"/>' for a, b in segs) + '</g>')

    def pontilhado(self, pol, n, escuro, r=(.3, .75), op=.55, cor=None):
        x0, x1, y0, y1 = caixa(pol)
        out = []
        for _ in range(n * 12):
            p = (random.uniform(x0, x1), random.uniform(y0, y1))
            if dentro(p, pol) and random.random() < escuro(p):
                out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(*r):.2f}"/>')
            if len(out) >= n: break
        if out: self.g.append(f'<g fill="{cor or self.ink}" opacity="{op}">{"".join(out)}</g>')

    def pelo(self, pol, n, direcao, comp=(3, 6), escuro=None, w=.45, op=.6, cor=None, curv=.25):
        """Traços curtos de pelo; direcao(p) dá o ângulo em graus do pelo naquele ponto."""
        x0, x1, y0, y1 = caixa(pol)
        out, tent = [], 0
        while len(out) < n and tent < n * 15:
            tent += 1
            p = (random.uniform(x0, x1), random.uniform(y0, y1))
            if not dentro(p, pol): continue
            if escuro and random.random() > escuro(p): continue
            a = math.radians(direcao(p) + random.uniform(-10, 10)); L = random.uniform(*comp)
            q = (p[0] + math.cos(a) * L, p[1] + math.sin(a) * L)
            m = ((p[0] + q[0]) / 2 - math.sin(a) * L * curv * random.uniform(-1, 1), (p[1] + q[1]) / 2 + math.cos(a) * L * curv * random.uniform(-1, 1))
            out.append(f'<path d="M{p[0]:.1f},{p[1]:.1f} Q{m[0]:.1f},{m[1]:.1f} {q[0]:.1f},{q[1]:.1f}"/>')
        if out: self.g.append(f'<g stroke="{cor or self.ink}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round">{"".join(out)}</g>')

    def escamas(self, pol, passo, r, escuro=None, w=.45, op=.55, cor=None, ang=0):
        """Fileiras de meias-luas (penas pequenas ou escamas), deslocadas a cada fileira."""
        x0, x1, y0, y1 = caixa(pol)
        out = []
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        L = max(x1 - x0, y1 - y0)
        j = 0
        y = -L
        while y < L:
            x = -L + (passo / 2 if j % 2 else 0)
            while x < L:
                p = (cx + x * ca - y * sa, cy + x * sa + y * ca)
                if dentro(p, pol) and (not escuro or random.random() < escuro(p)):
                    p1 = (p[0] - r * ca, p[1] - r * sa); p2 = (p[0] + r * ca, p[1] + r * sa)
                    out.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r:.1f},{r:.1f} 0 0 0 {p2[0]:.1f},{p2[1]:.1f}"/>')
                x += passo
            y += passo * .62; j += 1
        if out: self.g.append(f'<g stroke="{cor or self.ink}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round">{"".join(out)}</g>')

    def sombreado(self, pol, base, sombra=None, luzc=None, ang=-35, passo=2.2, fonte=(-.6, -.8), pontos=300, cruzada=True):
        """Preenche e sombreia uma forma do jeito padrão das gravuras: cor, meia-tinta, hachura, pontilhado."""
        self.fill(pol, base)
        sh = luz(pol, fonte)
        if sombra: self.fill(pol, sombra, .0)
        self.hachura(pol, ang, passo, sh, .55, op=.5)
        if cruzada: self.hachura(pol, ang + 62, passo * 1.4, sh, .74, op=.35, w=.42)
        if pontos: self.pontilhado(pol, pontos, lambda p: sh(p) ** 1.6)
        return sh

    def chao(self, x0, x1, y, n=40, cor=None, op=.55):
        """Linhas horizontais curtas de chão ou água."""
        for _ in range(n):
            a = random.uniform(x0, x1); L = random.uniform(6, 26); yy = y + random.uniform(-2, 10)
            self.traco([(a, yy), (min(a + L, x1), yy)], .5, cor, op * random.uniform(.5, 1))

    def salvar(self, out):
        vb = self.vb
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{vb[2]}" height="{vb[3]}" aria-hidden="true">'
               + "".join(self.g) + '</svg>\n')
        with open(out, "w") as fh:
            fh.write(svg)
        print(out, len(svg) // 1024, "KB")
