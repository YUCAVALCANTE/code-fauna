#!/usr/bin/env python3
"""Gera as gravuras pequenas dos jogos que já têm ementa no ar (Mole.sql, Beaver.flow, Raven.sh,
Tern.net, Mantis.sec, Nautilus.math, Finch.stat e Octopus.alg), no mesmo espírito das gravuras de história natural do Coral.py,
do Silk.web, do Sepia.lab e do Hermit.rs: contorno a traço, hachura no lado da sombra, pontilhado e
um chão ou galho gravado em creme. Cada bicho usa a paleta do próprio jogo.
Desenhos originais, feitos por código para serem reproduzíveis.
Uso: python3 ferramentas/gerar_gravuras_ementa.py   (grava em img/jogos/arte/<jogo>-gravura.svg)"""
import math, random

W, H = 300, 240
INK = "#120e0b"


def line(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def poly(pts): return line(pts) + "Z"


def catmull(pts, n=10, closed=True):
    P = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1]]
    out = []
    rng = range(len(pts)) if closed else range(len(pts) - 1)
    for i in rng:
        p0, p1, p2, p3 = (P[i], P[i + 1], P[i + 2], P[i + 3]) if closed else (P[i], P[i + 1], P[i + 2], P[i + 3])
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            f = lambda a, b, c, d: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (3 * b - a - 3 * c + d) * t3)
            out.append((f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])))
    if not closed: out.append(pts[-1])
    return out


def elipse(c, rx, ry, rot=0.0, n=48):
    ca, sa = math.cos(rot), math.sin(rot)
    return [(c[0] + rx * math.cos(t) * ca - ry * math.sin(t) * sa, c[1] + rx * math.cos(t) * sa + ry * math.sin(t) * ca)
            for t in [2 * math.pi * i / n for i in range(n)]]


def dentro(p, pol):
    x, y = p; ok = False
    for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ok = not ok
    return ok


class Gravura:
    def __init__(self, paper):
        self.paper = paper
        self.g = []

    def forma(self, pts, cor, traco=1.3, hach=.55, ang=-35, passo=3.2, sombra=.45, pont=40, lado=1):
        """Parte do bicho: preenchimento, hachura do lado da sombra, pontilhado e contorno."""
        pol = catmull(pts) if len(pts) < 40 else pts
        self.g.append(f'<path d="{poly(pol)}" fill="{cor}"/>')
        xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
        nx, ny = -dy, dx
        L = math.hypot(x1 - x0, y1 - y0)
        # luz vem de cima à esquerda: sombra embaixo (lado=1) ou à direita
        def escuro(p):
            return ((p[1] - y0) / max(y1 - y0, 1)) if lado == 1 else ((p[0] - x0) / max(x1 - x0, 1))
        segs = []
        k = -L
        while k < L:
            run = []
            for i in range(int(L * 2 / 1.5) + 1):
                s = -L + i * 1.5
                p = (cx + nx * k + dx * s, cy + ny * k + dy * s)
                if dentro(p, pol) and escuro(p) > sombra:
                    run.append(p)
                else:
                    if len(run) > 2: segs.append(run)
                    run = []
            if len(run) > 2: segs.append(run)
            k += passo
        if segs and hach:
            self.g.append(f'<g stroke="{INK}" stroke-width=".6" opacity="{hach}" fill="none">' +
                          "".join(f'<path d="{line([s[0], s[-1]])}"/>' for s in segs) + '</g>')
        dots = []
        for _ in range(pont * 6):
            p = (random.uniform(x0, x1), random.uniform(y0, y1))
            if dentro(p, pol) and random.random() < escuro(p):
                dots.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{random.uniform(.35, .75):.2f}"/>')
            if len(dots) >= pont: break
        if dots: self.g.append(f'<g fill="{INK}" opacity=".55">{"".join(dots)}</g>')
        if traco: self.g.append(f'<path d="{poly(pol)}" fill="none" stroke="{INK}" stroke-width="{traco}" stroke-linejoin="round"/>')
        return pol

    def traco(self, pts, w=1.0, cor=INK, op=1, suave=True):
        p = catmull(pts, 8, closed=False) if suave and len(pts) > 2 else pts
        self.g.append(f'<path d="{line(p)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')

    def ponto(self, c, r, cor=INK):
        self.g.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{cor}"/>')

    def chao(self, y, x0=10, x1=290, linhas=6, graos=90):
        """Chão gravado em creme: linha, sulcos e grãos."""
        g = [f'<path d="{line([(x0, y + 2), (W * .5, y), (x1, y + 1)])}" stroke-width="1.2"/>']
        for k in range(linhas):
            yy = y + 7 + k * 6; a = random.uniform(x0, x0 + 80); b = a + random.uniform(90, 180)
            g.append(f'<path d="{line([(a + (b - a) * i / 10, yy + 1.2 * math.sin(i + k)) for i in range(11)])}" stroke-width="{.7 - k * .06:.2f}"/>')
        for _ in range(graos):
            g.append(f'<circle cx="{random.uniform(x0, x1):.1f}" cy="{y + 3 + random.random() ** 1.5 * 40:.1f}" r="{random.uniform(.3, .8):.1f}" fill="{self.paper}" stroke="none"/>')
        self.g.insert(0, f'<g fill="none" stroke="{self.paper}" stroke-linecap="round" opacity=".5">{"".join(g)}</g>')

    def sombra(self, cx, y, w):
        s = "".join(f'<path d="M{cx - (w - k * w / 9):.1f},{y + k * 2:.1f} h{2 * (w - k * w / 9):.1f}"/>' for k in range(7))
        self.g.insert(1, f'<g stroke="{INK}" stroke-width="1" opacity=".45">{s}</g>')

    def svg(self, vb=f"0 0 {W} {H}"):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" aria-hidden="true">' + "".join(self.g) + '</svg>\n'


def mole():
    random.seed(1758); P = "#f3e6cf"; v = Gravura(P)
    v.chao(196); v.sombra(150, 196, 95)
    # montinho de terra atrás
    v.forma([(40, 198), (70, 168), (120, 150), (180, 152), (240, 172), (270, 198)], "#7a5432", hach=.5, ang=-20, sombra=.3, pont=120, traco=1)
    for _ in range(14):
        c = (random.uniform(60, 250), random.uniform(166, 194)); v.forma(elipse(c, random.uniform(3, 6), random.uniform(2, 4), random.random()), "#5e3f24", traco=.7, hach=0, pont=4)
    corpo = v.forma([(70, 190), (64, 160), (88, 128), (140, 116), (196, 124), (228, 146), (236, 176), (214, 192), (130, 196)], "#9a8a7c", ang=-30, sombra=.45, pont=160)
    # pelagem: tracinhos curtos
    for _ in range(70):
        p = (random.uniform(80, 225), random.uniform(122, 188))
        if dentro(p, corpo): v.traco([p, (p[0] - 3, p[1] + 2.5)], .5, INK, .5, suave=False)
    # focinho rosado
    v.forma([(224, 146), (250, 150), (266, 158), (262, 166), (240, 168), (228, 166)], "#e9a49a", traco=1.1, sombra=.55, pont=20)
    v.ponto((265, 160), 1.6)
    for k in range(5):  # bigodes
        v.traco([(252, 156 + k * 2.5), (276, 148 + k * 5)], .45, P, .8)
    v.ponto((214, 146), 1.4)  # olhinho quase escondido
    # pata da frente em pá, rosada, com garras
    pa = v.forma([(200, 178), (222, 172), (244, 178), (248, 190), (230, 198), (206, 196)], "#e3988c", traco=1.1, sombra=.5, pont=16)
    for k in range(5):
        x = 226 + k * 5; v.traco([(x, 196), (x + 3, 205)], 1.4, P, 1, suave=False); v.traco([(x, 196), (x + 3, 205)], .5, INK, 1, suave=False)
    v.forma([(98, 186), (118, 184), (124, 196), (100, 198)], "#d68a80", traco=1, pont=6)
    return v.svg("30 100 260 120")


def beaver():
    random.seed(1851); P = "#eef6fb"; v = Gravura(P)
    # água com reflexos
    agua = "".join(f'<path d="{line([(20 + 260 * i / 14, 206 + k * 6 + 1.5 * math.sin(i * 1.3 + k)) for i in range(15)])}"/>' for k in range(5))
    v.g.append(f'<g fill="none" stroke="{P}" stroke-width=".8" opacity=".55">{agua}</g>')
    # tronco
    v.forma([(30, 196), (250, 186), (256, 202), (34, 212)], "#7a5232", ang=0, passo=2.6, sombra=.4, pont=40)
    v.forma(elipse((253, 194), 7, 9), "#d9b383", traco=1, hach=0, pont=6)
    for r in (2.5, 5): v.traco(elipse((253, 194), r * .8, r), .5, INK, .7, suave=False)
    # cauda achatada com escamas
    cauda = v.forma([(60, 178), (40, 170), (20, 176), (16, 188), (34, 194), (70, 190)], "#4b3424", hach=.3, sombra=.6, pont=10)
    for i in range(6):
        for j in range(3):
            p = (24 + i * 7 + (j % 2) * 3.5, 176 + j * 5.5)
            if dentro(p, cauda): v.traco(elipse(p, 3, 2.4, 0, 10) + [elipse(p, 3, 2.4, 0, 10)[0]], .45, P, .55, suave=False)
    corpo = v.forma([(64, 188), (60, 156), (86, 118), (124, 98), (162, 98), (184, 114), (190, 146), (180, 176), (150, 190), (100, 192)], "#9b6236", ang=-40, sombra=.42, pont=150)
    for _ in range(80):
        p = (random.uniform(70, 186), random.uniform(104, 186))
        if dentro(p, corpo): v.traco([p, (p[0] - 2, p[1] + 3.5)], .5, INK, .45, suave=False)
    cab = v.forma([(158, 104), (170, 84), (196, 76), (222, 84), (232, 100), (226, 116), (200, 124), (172, 120)], "#a96c3e", ang=-30, sombra=.5, pont=70)
    v.forma(elipse((168, 82), 6, 5), "#7a4a28", traco=1, pont=4)  # orelha
    v.ponto((205, 92), 2.4); v.ponto((205.7, 91.2), .7, P)
    v.forma([(224, 96), (236, 98), (234, 106), (224, 104)], "#2a1c14", traco=.8, hach=0, pont=0)  # nariz
    v.forma([(214, 116), (222, 116), (222, 128), (214, 128)], "#f0a33a", traco=.9, hach=0, pont=0)  # dentes laranja
    v.traco([(218, 116), (218, 128)], .6)
    for k in range(4): v.traco([(226, 108 + k * 2), (248, 102 + k * 5)], .45, P, .8)
    # mãozinhas segurando um galho
    v.traco([(150, 150), (222, 128)], 3.2, "#6b8f3c"); v.traco([(150, 150), (222, 128)], .6)
    for x in (196, 210):
        v.traco([(x - 3, 140), (x + 6, 132), (x + 10, 140)], 1, INK, 1); v.traco([(x + 20, 126), (x + 28, 118)], 1.2, "#7fae45")
    v.forma(elipse((180, 142), 9, 6, -.4), "#8a552e", traco=1, pont=8)
    return v.svg("10 64 270 160")


def raven():
    random.seed(1845); P = "#e3f2d6"; v = Gravura(P)
    # galho
    v.forma([(20, 186), (150, 178), (280, 184), (282, 192), (150, 188), (22, 196)], "#4a3a26", ang=0, passo=2.4, sombra=.3, pont=30)
    v.traco([(210, 182), (236, 160), (250, 150)], 2.2, "#4a3a26"); v.traco([(236, 160), (256, 162)], 1.4, "#4a3a26")
    NEGRO = "#353f31"
    cauda = v.forma([(92, 158), (52, 196), (44, 214), (64, 212), (110, 176)], NEGRO, hach=0, pont=10, traco=1)
    corpo = v.forma([(96, 168), (98, 132), (124, 102), (160, 90), (186, 96), (196, 120), (186, 158), (156, 178), (120, 180)], NEGRO, hach=0, pont=0, traco=1.2)
    asa = v.forma([(104, 160), (114, 124), (146, 106), (176, 114), (170, 144), (140, 168), (96, 186)], "#2b3428", hach=0, pont=0, traco=1)
    # penas em escamas, com brilho verde do Raven.sh
    for i in range(7):
        for j in range(4):
            p = (122 + i * 8 - j * 6, 122 + j * 11 + i * 2.5)
            if dentro(p, asa):
                v.traco([(p[0] - 6, p[1] - 3), (p[0], p[1] + 3), (p[0] + 5, p[1] - 1)], .7, "#a6e07a", .55)
    for k in range(5):  # rêmiges longas
        v.traco([(118 + k * 7, 150 + k * 3), (80 + k * 4, 196 + k * 2)], .8, "#a6e07a", .45)
    for _ in range(60):
        p = (random.uniform(100, 196), random.uniform(96, 176))
        if dentro(p, corpo) and not dentro(p, asa): v.traco([p, (p[0] - 2.5, p[1] + 2)], .5, P, .3, suave=False)
    cab = v.forma([(170, 96), (176, 74), (196, 64), (216, 70), (222, 88), (210, 104), (186, 108)], NEGRO, hach=0, pont=0, traco=1.2)
    for parte in (corpo, cab):  # luz de borda em creme, como nas gravuras sobre fundo escuro
        v.g.append(f'<path d="{line(parte[: len(parte) // 2])}" fill="none" stroke="{P}" stroke-width=".8" opacity=".5"/>')
    # bico forte
    v.forma([(214, 76), (252, 84), (258, 90), (240, 92), (216, 94)], "#2b3228", hach=0, pont=0, traco=1.1)
    v.traco([(216, 86), (250, 88)], .6, P, .6)
    v.traco([(214, 78), (236, 80)], .7, "#a6e07a", .6)
    v.ponto((202, 80), 2.6, P); v.ponto((202.6, 80.2), 1.6); v.ponto((203.2, 79.4), .5, P)
    for k in range(6): v.traco([(190 + k * 4, 104 + k), (186 + k * 4, 116 + k * 2)], .6, P, .35)  # penas do papo
    for x in (150, 168):  # patas no galho
        v.traco([(x, 176), (x + 2, 184)], 1.6, "#3a4236"); v.traco([(x - 4, 186), (x + 2, 184), (x + 8, 187)], 1.2, "#3a4236")
    return v.svg("30 54 250 166")


def tern():
    random.seed(1758); P = "#ffffff"; v = Gravura(P)
    # mar estilizado lá embaixo
    ond = "".join(f'<path d="{line([(10 + 280 * i / 20, 214 + k * 7 + 2 * math.sin(i * .9 + k * 1.7)) for i in range(21)])}"/>' for k in range(3))
    v.g.append(f'<g fill="none" stroke="{P}" stroke-width=".8" opacity=".45">{ond}</g>')
    BRANCO, CINZA = "#f4f6f8", "#c9d3dc"
    # asa de trás
    v.forma([(150, 112), (184, 84), (232, 52), (274, 40), (238, 72), (196, 110), (168, 124)], CINZA, ang=10, sombra=.35, pont=40, traco=1)
    # cauda bifurcada
    v.forma([(96, 128), (40, 150), (18, 168), (54, 150), (36, 176), (78, 146), (104, 138)], BRANCO, ang=20, sombra=.5, pont=20, traco=1)
    corpo = v.forma([(98, 130), (130, 116), (176, 110), (212, 112), (232, 118), (222, 128), (182, 140), (130, 142)], BRANCO, ang=-10, sombra=.55, pont=50)
    # asa da frente, grande, com pontas escuras
    asa = v.forma([(146, 124), (124, 150), (96, 186), (70, 214), (110, 196), (150, 166), (182, 132)], BRANCO, ang=60, sombra=.4, pont=60)
    for k in range(6):
        v.traco([(150 - k * 6, 136 + k * 9), (110 - k * 6, 190 + k * 3)], .6, INK, .45)
    v.traco([(96, 186), (70, 214), (92, 198)], 2.2, "#2a2f36")
    # cabeça com boné preto e bico laranja
    v.forma([(208, 112), (214, 100), (232, 96), (246, 102), (244, 114), (230, 120)], BRANCO, sombra=.6, pont=10)
    v.forma([(210, 108), (216, 98), (234, 94), (248, 102), (240, 106), (222, 104)], "#15181c", hach=0, pont=0, traco=1)
    v.forma([(244, 104), (282, 110), (246, 114)], "#f2533a", traco=1, hach=0, pont=0)
    v.traco([(246, 109), (276, 110)], .5)
    v.ponto((238, 104), 1.6, P); v.ponto((238.3, 104), .9)
    return v.svg("6 30 286 196")


def mantis():
    random.seed(1838); P = "#ece8f5"; v = Gravura(P)
    VERDE, VERDE_D = "#79c98d", "#4c9a64"
    # caule e folha
    v.traco([(30, 200), (120, 190), (200, 186), (290, 176)], 3.4, "#5a7d3c"); v.traco([(30, 200), (120, 190), (200, 186), (290, 176)], .7)
    v.forma([(236, 182), (262, 160), (290, 156), (280, 176), (250, 186)], "#6f9a46", ang=30, sombra=.45, pont=20, traco=1)
    v.traco([(240, 182), (286, 158)], .6)
    # patas traseiras e do meio, finas e segmentadas
    for a, b, c in [((110, 168), (86, 150), (70, 190)), ((128, 166), (118, 146), (106, 190)), ((150, 160), (164, 140), (176, 188))]:
        v.traco([a, b], 2.2, VERDE_D, suave=False); v.traco([b, c], 1.8, VERDE_D, suave=False)
        v.traco([a, b, c], .5, INK, 1, suave=False)
    # abdômen e asas
    v.forma([(40, 170), (70, 154), (120, 152), (150, 158), (126, 172), (70, 176)], VERDE, ang=-15, sombra=.45, pont=50)
    asa = v.forma([(52, 162), (80, 148), (132, 148), (150, 154), (110, 162)], "#a8dfb2", ang=0, hach=.25, sombra=.6, pont=10, traco=.9)
    for k in range(5): v.traco([(140, 152), (60 + k * 14, 154 + k * .5)], .4, INK, .5, suave=False)
    # tórax longo, erguido
    v.forma([(144, 158), (160, 128), (176, 98), (184, 94), (182, 104), (166, 136), (156, 162)], VERDE, ang=-60, sombra=.45, pont=30)
    # cabeça triangular com olhos grandes
    v.forma([(178, 92), (190, 78), (210, 80), (214, 90), (200, 104), (186, 104)], VERDE, sombra=.55, pont=12)
    v.forma(elipse((206, 84), 6, 7), "#d9e86a", traco=1, hach=.4, sombra=.5, pont=8); v.ponto((208, 84), 1.4)
    v.traco([(192, 80), (200, 50), (214, 30)], .7); v.traco([(198, 80), (222, 56), (240, 46)], .7)
    # patas dianteiras raptoriais dobradas, como em oração
    v.forma([(176, 104), (196, 112), (214, 128), (208, 134), (190, 122), (172, 112)], VERDE, ang=40, sombra=.45, pont=14, traco=1.1)
    v.forma([(212, 128), (222, 112), (226, 98), (232, 100), (226, 118), (216, 134)], VERDE_D, sombra=.5, pont=10, traco=1.1)
    for k in range(4): v.traco([(222 + k * 1.5, 114 - k * 4), (218 + k * 1.5, 112 - k * 4)], .7, INK, 1, suave=False)  # espinhos
    v.ponto((196, 118), 1.8, "#15131c"); v.ponto((196, 118), .8, P)  # ocelo da pata
    return v.svg("24 22 270 190")


def nautilus():
    random.seed(1689); P = "#f3ead2"; v = Gravura(P)
    # areia do fundo e bolhas
    v.chao(206, graos=110)
    for c, r in [((246, 60), 3), ((256, 42), 2), ((240, 30), 1.4), ((262, 80), 1.8)]:
        v.g.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{P}" stroke-width=".7" opacity=".6"/>')
    CREME, LISTRA = "#f1e4c4", "#a5562c"
    C = (140, 128); b = .17
    def esp(t, s=1.0):  # espiral logarítmica
        r = 7 * math.exp(b * t) * s
        return (C[0] + r * math.cos(t), C[1] - r * math.sin(t) * .96)
    T0, T1 = 2.0, 4 * math.pi - .35
    contorno = [esp(T1 - 2 * math.pi + i * .05) for i in range(int(2 * math.pi / .05) + 1)]
    v.forma(contorno, CREME, ang=-25, sombra=.55, pont=90, traco=1.4)
    # listras flamejantes castanhas, só na volta externa, do umbigo para a borda
    for k in range(12):
        t = T1 - 2 * math.pi + .5 + k * .44
        pts = []
        for j in range(9):
            f = .55 + j * .05
            q = esp(t - j * .04, f); pts.append((q[0] + 1.5 * math.sin(j + k), q[1]))
        v.traco(pts, 3.6 - k * .15, LISTRA, .85)
    # suturas internas e a volta interna
    for t in [T1 - 2 * math.pi - .3 - k * .5 for k in range(8)]:
        a, bb = esp(t, .55), esp(t, 1.0)
        v.traco([a, ((a[0] + bb[0]) / 2 + 2, (a[1] + bb[1]) / 2 + 2), bb], .6, INK, .5)
    v.traco([esp(T0 + i * .06) for i in range(int((T1 - 2 * math.pi - T0) / .06))], 1.1)
    # abertura virada para a direita: capuz e tentáculos saindo dela
    fora, dentro_ = esp(T1), esp(T1 - 2 * math.pi)
    mx, my = (fora[0] + dentro_[0]) / 2, (fora[1] + dentro_[1]) / 2
    capuz = [dentro_, (dentro_[0] + 12, dentro_[1] - 8), (mx + 22, my - 6), (fora[0] + 14, fora[1] - 2), fora, (mx + 2, my + 4)]
    v.forma(capuz, "#c98a5a", ang=20, sombra=.4, pont=30, traco=1.1)
    for k in range(10):
        y0 = my - 6 + k * 3.4
        pts = [(mx + 18, y0), (mx + 36 + k, y0 + 3 + k * .8), (mx + 54 + k * 2.4, y0 + 8 + k * 2 + 3 * math.sin(k))]
        v.traco(pts, 1.3, "#b9764a"); v.traco(pts, .4, INK, .8)
    olho = (mx + 16, my - 10)
    v.ponto(olho, 3.2, INK); v.ponto((olho[0] + .8, olho[1] - .8), .9, P)
    return v.svg("40 20 250 210")


def finch():
    random.seed(1835); P = "#f7f4ea"; v = Gravura(P)
    def S(pts): return [(x * .6 + 40, y * .6 + 20) for x, y in pts]
    # galho de aveleira, folhas serrilhadas e uma avelã
    v.forma([(12, 214), (150, 207), (294, 196), (295, 204), (150, 215), (12, 221)], "#6b543f", ang=0, sombra=.5, pont=30, traco=1.1)
    v.traco([(236, 202), (256, 186), (282, 178)], 3, "#6b543f"); v.traco([(236, 202), (256, 186), (282, 178)], .6, INK, .9)
    for base, ang, cor in [((58, 212), 2.9, "#4f8069"), ((270, 182), -.5, "#386c59"), ((286, 200), .35, "#6c9678")]:
        ca, sa = math.cos(ang), math.sin(ang)
        R = lambda x, y: (base[0] + x * ca - y * sa, base[1] + x * sa + y * ca)
        folha = [R(0, 0), R(10, -9), R(24, -12), R(38, -8), R(46, 0), R(36, 7), R(22, 9), R(9, 6)]
        v.forma(folha, cor, ang=-30, sombra=.5, pont=14, traco=1)
        v.traco([R(1, 0), R(44, 0)], .6, P, .8, suave=False)
        for k in (12, 22, 32): v.traco([R(k, 0), R(k + 6, -7)], .45, P, .7, suave=False); v.traco([R(k, 0), R(k + 6, 6)], .45, P, .7, suave=False)
    v.forma(elipse((244, 207), 6, 7, .3), "#a8743d", sombra=.4, pont=10, traco=1)
    v.forma([(237, 203), (244, 198), (252, 201), (248, 205), (240, 206)], "#7a9a6a", traco=.9, pont=4)
    # cauda, patas, corpo, peito, asa, barrete e bico
    v.forma(S([(296, 256), (350, 290), (394, 318), (380, 340), (330, 312), (288, 284)]), "#33463f", ang=30, sombra=.3, pont=30, traco=1.1)
    for a, b in [((166, 194), (162, 211)), ((180, 196), (179, 212))]:
        v.traco([a, b], 2.2, "#6b543f", 1, suave=False); v.traco([(b[0] - 4, b[1] + 1), (b[0] + 4, b[1] + 1)], 1.2, "#6b543f", 1, suave=False)
    corpo = v.forma(S([(128, 150), (140, 105), (184, 90), (236, 104), (276, 156), (314, 238), (300, 286), (236, 298), (166, 274), (132, 210)]), "#8ea586", ang=-30, sombra=.5, pont=110)
    v.forma(S([(131, 166), (150, 240), (206, 284), (286, 288), (222, 236), (204, 196), (168, 152)]), "#cc915a", ang=-35, sombra=.45, pont=70, traco=0)
    for _ in range(40):  # penugem do peito
        q = (random.uniform(122, 205), random.uniform(118, 190))
        if dentro(q, corpo) and q[0] < 150 + (q[1] - 110) * .8: v.traco([q, (q[0] + 3, q[1] + 1.5)], .45, "#85562a", .6, suave=False)
    v.forma(S([(194, 168), (260, 170), (302, 214), (318, 260), (314, 286), (252, 248), (210, 206)]), "#2f4a42", ang=40, sombra=.4, pont=30, traco=1.1)
    v.traco(S([(212, 186), (248, 186), (284, 222)]), 3.4, P, .95)
    v.traco(S([(236, 216), (264, 228), (292, 258)]), 2, P, .9)
    v.forma(S([(134, 134), (146, 100), (188, 89), (230, 100), (249, 125), (200, 124), (160, 139)]), "#557d9b", ang=-20, sombra=.55, pont=30, traco=1.1)
    v.forma(elipse((136, 111), 14, 9, .1), "#ddaa78", traco=0, hach=0, pont=8)
    v.forma([(120, 99), (110, 102), (98, 107.5), (110, 112), (120, 116), (122, 107)], "#9a6a37", sombra=.5, pont=6, traco=1.1)
    v.traco([(120, 107.5), (101, 107.5)], .6, INK, 1, suave=False)
    v.ponto((130, 99), 3.4, INK); v.ponto((131.2, 97.8), 1, P)
    return v.svg("8 64 322 168")


def octopus():
    random.seed(1758); P = "#fbeef3"; v = Gravura(P)
    ROSA, ESCURO, TURQ, AMBAR = "#f08fb0", "#c9688c", "#3fb8af", "#f4b860"
    v.chao(206, graos=100)
    # rede de nós no fundo (o arquivo do Octo): pontos ligados por fios finos
    nos = [(30, 60), (62, 34), (96, 58), (232, 40), (268, 66), (250, 104), (40, 112)]
    for a, b in [(0, 1), (1, 2), (0, 6), (3, 4), (4, 5), (3, 5)]:
        v.traco([nos[a], nos[b]], .6, P, .45, suave=False)
    for c in nos:
        v.g.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="2.6" fill="none" stroke="{P}" stroke-width=".7" opacity=".6"/>')
    for c, r in [((206, 30), 2.6), ((214, 16), 1.8), ((200, 8), 1.2)]:
        v.g.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{P}" stroke-width=".7" opacity=".6"/>')
    # rocha com coral turquesa e uma chave âmbar no chão
    v.forma([(214, 210), (226, 186), (252, 176), (280, 184), (292, 210)], "#5a4466", ang=10, sombra=.35, pont=40, traco=1.1)
    for x0, h in [(246, 30), (262, 22), (232, 18)]:
        v.traco([(x0, 182), (x0 - 3, 182 - h * .5), (x0 + 2, 182 - h)], 2.4, TURQ)
        v.traco([(x0 - 2, 182 - h * .5), (x0 - 9, 182 - h * .75)], 1.6, TURQ)
    v.forma(elipse((44, 204), 6, 6), AMBAR, sombra=.5, pont=8, traco=1)
    v.forma([(49, 202), (70, 202), (70, 206), (49, 206)], AMBAR, sombra=.6, pont=4, traco=.9)
    v.traco([(64, 206), (64, 210)], 1.4, INK, 1, suave=False); v.traco([(68, 206), (68, 211)], 1.4, INK, 1, suave=False)
    v.ponto((44, 204), 1.8, INK)
    # oito braços: fita afinando ao longo de uma curva, com ventosas
    def braco(pts, w0, cor):
        c = catmull(pts, 10, closed=False)
        esq, dir_ = [], []
        for i, q in enumerate(c):
            a, b = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
            w = w0 * (1 - i / len(c)) + .6
            esq.append((q[0] - dy / n * w, q[1] + dx / n * w)); dir_.append((q[0] + dy / n * w, q[1] - dx / n * w))
        v.forma(esq + dir_[::-1], cor, ang=30, sombra=.5, pont=18, traco=1)
        for i in range(3, len(c) - 4, 5):
            v.g.append(f'<circle cx="{esq[i][0]:.1f}" cy="{esq[i][1]:.1f}" r="{max(.6, w0 * (1 - i / len(c)) * .32):.1f}" fill="{P}" stroke="{INK}" stroke-width=".4"/>')
    C = (150, 150)
    caminhos = [
        [(132, 150), (100, 168), (80, 196), (58, 194)],
        [(140, 156), (124, 186), (112, 206), (92, 210)],
        [(150, 158), (150, 190), (142, 208), (128, 214)],
        [(160, 156), (176, 186), (196, 204), (212, 196)],
        [(168, 150), (200, 160), (222, 150), (228, 132)],
        [(126, 144), (96, 140), (78, 122), (84, 104)],
    ]
    for k, pts in enumerate(caminhos):
        braco(pts, 7.5, ESCURO if k % 2 else "#d97b9c")
    # manto (cabeça) do polvo
    manto = [(118, 146), (112, 112), (124, 76), (150, 62), (178, 74), (190, 110), (184, 146), (150, 160)]
    v.forma(manto, ROSA, ang=-30, sombra=.5, pont=90, traco=1.4)
    for c, r in [((136, 92), 3), ((166, 86), 2.4), ((152, 76), 2), ((172, 112), 2.6), ((128, 120), 2.2)]:
        v.forma(elipse(c, r, r * .8), ESCURO, traco=.5, hach=0, pont=3)
    # dois braços da frente segurando uma pérola-nó
    braco([(140, 150), (126, 172), (138, 186), (156, 180)], 6, "#e889aa")
    braco([(162, 150), (180, 170), (170, 186), (158, 182)], 6, "#e889aa")
    v.forma(elipse((157, 178), 6.5, 6.5), TURQ, sombra=.55, pont=10, traco=1.1)
    v.ponto((155, 176), 1.4, P)
    # olhos grandes e simpáticos
    for x in (138, 164):
        v.forma(elipse((x, 128), 8, 8.5), P, traco=1.1, hach=0, pont=0)
        v.ponto((x + 1.5, 129), 4.2, INK); v.ponto((x + 3, 127), 1.3, P)
    v.traco([(146, 142), (151, 145), (156, 142)], .9, INK, .9)
    return v.svg("30 0 270 230")


def squirrel():
    random.seed(2929); P = "#f4f0e2"; v = Gravura(P)
    RUIVO, ESCURO, AREIA, VERDE, AMBAR = "#c8693a", "#9e4b26", "#f6e3c4", "#3e7d5a", "#e6cf95"
    v.chao(208, graos=90)
    # papel quadriculado ao fundo (a planilha do armazém), com uma célula selecionada
    for x in range(40, 300, 22):
        v.traco([(x, 14), (x, 196)], .5, P, .28, suave=False)
    for y in range(14, 200, 16):
        v.traco([(36, y), (296, y)], .5, P, .28, suave=False)
    v.g.append(f'<rect x="238" y="46" width="22" height="16" fill="none" stroke="{AMBAR}" stroke-width="1.6"/>')
    # bolota no chão
    v.forma(elipse((262, 200), 8, 9), "#a9773f", sombra=.5, pont=12, traco=1)
    v.forma([(252, 194), (272, 194), (270, 188), (254, 188)], "#6e4a24", sombra=.4, pont=8, traco=1)
    v.traco([(262, 188), (264, 182)], 1.2)
    # cauda grande em S atrás do corpo
    cauda = [(176, 200), (214, 186), (232, 150), (224, 104), (200, 72), (178, 70), (186, 96), (206, 126), (200, 160), (176, 180)]
    v.forma(cauda, RUIVO, ang=40, sombra=.42, pont=80, traco=1.3, lado=0)
    v.traco([(196, 90), (212, 116), (214, 150), (198, 178)], .9, ESCURO, .7)
    # corpo sentado e barriga clara
    v.sombra(150, 206, 40)
    corpo = [(124, 204), (114, 172), (122, 140), (150, 128), (178, 140), (186, 172), (176, 204)]
    v.forma(corpo, RUIVO, ang=-30, sombra=.5, pont=60, traco=1.3)
    v.forma([(134, 200), (130, 170), (150, 150), (170, 170), (166, 200)], AREIA, traco=.9, hach=.3, sombra=.65, pont=12)
    # pés
    for x in (134, 166):
        v.forma(elipse((x, 205), 11, 5), ESCURO, traco=1, hach=0, pont=4)
    # prancheta com uma planilha pequena nas patas
    v.forma([(130, 150), (170, 150), (172, 186), (128, 186)], "#fbfaf4", traco=1.2, hach=0, pont=0)
    v.forma([(144, 146), (156, 146), (156, 152), (144, 152)], VERDE, traco=.8, hach=0, pont=0)
    for x in (141, 152, 163):
        v.traco([(x, 156), (x, 182)], .6, VERDE, .9, suave=False)
    for y in (162, 170, 178):
        v.traco([(132, y), (168, y)], .6, VERDE, .9, suave=False)
    v.g.append(f'<rect x="152" y="162" width="11" height="8" fill="{VERDE}" opacity=".8"/>')
    for x in (128, 172):
        v.forma(elipse((x, 168), 6, 8), RUIVO, traco=1, hach=0, pont=4)
    # cabeça, orelhas com tufo, focinho claro
    for pts in ([(126, 98), (120, 64), (140, 86)], [(174, 98), (180, 64), (160, 86)]):
        v.forma(pts, RUIVO, traco=1.1, hach=.3, pont=6)
    v.traco([(120, 64), (116, 54)], 1.4, ESCURO); v.traco([(180, 64), (184, 54)], 1.4, ESCURO)
    cabeca = elipse((150, 108), 30, 26)
    v.forma(cabeca, RUIVO, ang=-30, sombra=.55, pont=40, traco=1.3)
    v.forma(elipse((150, 120), 17, 12), AREIA, traco=.8, hach=0, pont=4)
    for x in (139, 161):
        v.forma(elipse((x, 104), 6.5, 7), P, traco=1, hach=0, pont=0)
        v.ponto((x + 1, 105), 3.6, INK); v.ponto((x + 2.2, 103.4), 1.1, P)
    v.ponto((150, 115), 2.4, INK)
    v.traco([(145, 120), (150, 123), (155, 120)], .9, INK, .9)
    v.g.append(f'<rect x="147.6" y="122" width="4.8" height="4" fill="{P}" stroke="{INK}" stroke-width=".5"/>')
    return v.svg("30 0 270 230")


ARTES = {"squirrel-sheet": squirrel, "octopus-alg": octopus, "mole-sql": mole, "beaver-flow": beaver, "raven-sh": raven, "tern-net": tern, "mantis-sec": mantis, "nautilus-math": nautilus, "finch-stat": finch}

if __name__ == "__main__":
    for slug, f in ARTES.items():
        with open(f"img/jogos/arte/{slug}-gravura.svg", "w") as fh:
            fh.write(f())
        print(slug)
