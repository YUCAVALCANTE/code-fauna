#!/usr/bin/env python3
"""Gera img/jogos/arte/cat-q-gravura.svg: uma gata doméstica frajola (Felis catus), a Cat do jogo, sentada de três
quartos, no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço,
pelo em traços curtos, hachura no lado da sombra e pontilhado. A pelagem preta é gravada ao contrário, com o pelo claro
aberto no preto onde a luz bate; o branco (focinho, peito, luvas e botas) recebe hachura escura. Atrás, discretos, um
circuito quântico com porta H e duas portas controladas, e as franjas de duas ondas que se somam e se cancelam: o
assunto do jogo. Paleta do Cat.q. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_cat.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, poly, mascara, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/cat-q-gravura.svg"
INK, PAPER, LUA = "#17141c", "#f6f0e2", "#f6d696"
PRETO, PRETO_L, FIO, FIO_L = "#26232b", "#3a3640", "#8d8794", "#c9c3cb"
BRANCO, SOMBRA, ROSA, VERDE = "#f4eee0", "#b9ae9c", "#cf8d86", "#5fae6c"
G = Gravura((0, 0, 340, 250), INK, PAPER, seed=1935)
M = mascara(G, "ct", 92, 96, 150, .5)
M2 = mascara(G, "ct2", 262, 170, 92, .3)

# ---------- fundo: o circuito (à esquerda) e as franjas de interferência (à direita) ----------
fios = "".join(f'<path d="M6,{y} H150"/>' for y in (66, 98, 130))
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".62" {M}>{fios}'
      '<path d="M66,66 V98 M98,98 V130"/>'
      + "".join(f'<path d="M{x - 6},{y} h12 M{x},{y - 6} v12"/><circle cx="{x}" cy="{y}" r="6"/>' for x, y in ((66, 98), (98, 130)))
      + f'<circle cx="66" cy="66" r="2.6" fill="{PAPER}"/><circle cx="98" cy="98" r="2.6" fill="{PAPER}"/>'
      + '</g>')
G.add(f'<g {M}><rect x="24" y="56" width="20" height="20" fill="{LUA}" fill-opacity=".16" stroke="{LUA}" stroke-width="1"/>'
      f'<path d="M30,61 V71 M38,61 V71 M30,66 H38" stroke="{LUA}" stroke-width="1.3" fill="none"/>')
G.add('</g>')
arcos = "".join(f'<circle cx="{cx}" cy="214" r="{r}"/>' for cx in (238, 292) for r in range(10, 100, 9))
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".5" {M2}>{arcos}</g>')

# ---------- chão ----------
G.add(f'<ellipse cx="186" cy="232" rx="104" ry="7" fill="{INK}" opacity=".32"/>')
G.chao(56, 300, 230, 34, PAPER, .4)


def pelagem(pol, direcao, n, fonte=(-.75, -.65), comp=(3, 6.5), base=PRETO, contorno=1.3):
    """Pelo preto: o claro é riscado sobre o escuro, do lado da luz; a sombra fica cheia."""
    sh = luz(pol, fonte, 1.25)
    G.fill(pol, base)
    G.pelo(pol, n, direcao, comp, escuro=lambda p: max(0, .95 - sh(p) * 1.25), op=.75, w=.45, cor=FIO)
    G.pelo(pol, n // 4, direcao, comp, escuro=lambda p: max(0, .8 - sh(p) * 1.7), op=.85, w=.45, cor=FIO_L)
    G.pelo(pol, n // 3, direcao, comp, escuro=lambda p: sh(p) * .6, op=.55, w=.4, cor=FIO)
    if contorno: G.contorno(pol, contorno)
    return sh


def branco(pol, direcao, n, ang=-35, fonte=(-.7, -.7), contorno=1.0, comp=(2.5, 5)):
    sh = luz(pol, fonte)
    G.fill(pol, BRANCO)
    G.pelo(pol, n, direcao, comp, escuro=lambda p: .25 + sh(p) * .7, op=.55, w=.4, cor="#6d6358")
    G.hachura(pol, ang, 1.7, sh, .6, op=.45, w=.42)
    G.pontilhado(pol, n // 2, lambda p: max(0, sh(p) - .5) * 1.6, r=(.25, .5))
    if contorno: G.contorno(pol, contorno)


# ---------- cauda: sai da garupa, contorna pelo chão e termina na ponta branca ----------
eixo = catmull([(238, 192), (258, 201), (270, 214), (262, 227), (236, 231), (204, 231), (178, 229)], 10)
def tubo(eixo, larg):
    a, b = [], []
    for i, p in enumerate(eixo):
        q0, q1 = eixo[max(0, i - 1)], eixo[min(len(eixo) - 1, i + 1)]
        d = math.hypot(q1[0] - q0[0], q1[1] - q0[1]) or 1; n = (-(q1[1] - q0[1]) / d, (q1[0] - q0[0]) / d); w = larg(i / (len(eixo) - 1))
        a.append((p[0] + n[0] * w, p[1] + n[1] * w)); b.append((p[0] - n[0] * w, p[1] - n[1] * w))
    return a, b

# ---------- corpo de trás: costas, garupa ----------
corpo = forma([(150, 96), (166, 98), (184, 110), (206, 126), (230, 146), (250, 172), (257, 200), (250, 222), (228, 230), (190, 230),
               (160, 228), (142, 206), (134, 176), (128, 146), (130, 118)], 10)
def dir_corpo(p): return 62 + (p[0] - 150) * .28 - (p[1] - 160) * .12
pelagem(corpo, dir_corpo, 900)
# mechas que saem do contorno das costas
for p in catmull([(168, 99), (186, 111), (208, 127), (231, 147), (250, 172), (257, 198)], 9):
    G.traco([p, (p[0] + random.uniform(2, 4), p[1] + random.uniform(1.5, 4))], .6, INK, .9)
# sulco da escápula e das costelas, riscado em claro
for pts in ([(170, 118), (184, 140), (184, 166), (174, 186)], [(176, 118), (191, 142), (191, 164), (184, 182)]):
    G.curva(pts, .5, FIO_L, .5)

# ---------- coxa e pé de trás ----------
coxa = forma([(190, 160), (212, 150), (236, 160), (250, 184), (248, 210), (232, 226), (206, 228), (188, 220), (180, 198), (180, 176)], 10)
pelagem(coxa, lambda p: 95 + (p[0] - 214) * 1.1, 520, contorno=0)
G.curva([(236, 160), (212, 150), (190, 160), (180, 178), (180, 198), (188, 218)], 1.2, INK, .95)
G.curva([(233, 163), (212, 154), (193, 163), (184, 180), (184, 198)], .55, FIO_L, .7)
pe = forma([(216, 220), (200, 215), (182, 215), (168, 218), (161, 224), (164, 230), (182, 232), (206, 232), (220, 229)], 8)
branco(pe, lambda p: 178, 60, ang=10)
for x in (167, 172, 178): G.curva([(x, 221), (x - 2.5, 225), (x - 1.5, 230)], .8, INK, .8)

# ---------- pernas da frente ----------
def perna(pts, corte, op=1):
    """Perna preta com a luva branca de borda irregular; corte = altura média da luva."""
    p = forma(pts, 9)
    pelagem(p, lambda q: 93, 260, comp=(2.5, 5.5), contorno=0)
    x0, x1 = min(q[0] for q in p), max(q[0] for q in p)
    borda = [(x0 - 1 + (x1 - x0 + 2) * k / 7, corte + (3 if k % 2 else -2) + random.uniform(-1, 1)) for k in range(8)]
    G.add(f'<clipPath id="ct-p{int(x0)}"><path d="{poly(p)}"/></clipPath><g clip-path="url(#ct-p{int(x0)})">')
    branco(borda + [(x1 + 1, 240), (x0 - 1, 240)], lambda q: 92, 90, ang=-60, contorno=0)
    G.add('</g>'); G.contorno(p, 1.2)

# a de lá, um pouco atrás
perna([(150, 150), (166, 150), (170, 176), (166, 200), (166, 214), (170, 224), (166, 230), (152, 231), (147, 226), (151, 212), (150, 190), (146, 168)], 196)
for x in (155, 161): G.curva([(x, 222), (x - 1, 226), (x, 230)], .8, INK, .8)
# a de cá
perna([(124, 140), (146, 142), (152, 170), (146, 196), (144, 212), (147, 223), (142, 231), (125, 232), (117, 227), (122, 216), (126, 200), (124, 174), (120, 154)], 200)
for x in (124, 130, 137): G.curva([(x, 222), (x - 2, 227), (x - 1, 231)], .85, INK, .85)

# ---------- peito branco, em mechas ----------
peito = forma([(116, 104), (132, 102), (146, 110), (152, 126), (150, 142), (145, 154), (142, 168), (137, 156), (132, 162), (128, 150), (123, 152), (120, 140), (115, 134), (113, 118)], 6)
branco(peito, lambda p: 84 + (p[0] - 130) * .9, 190, ang=-55, comp=(3.5, 7.5))
G.pelo(peito, 34, lambda p: 84 + (p[0] - 130) * .9, (6, 11), op=.6, w=.5)

# cauda por cima dos pés, no primeiro plano
A, B = tubo(eixo, lambda t: 6.8 - 1.2 * t if t < .93 else 6.8 - 1.2 * t - (t - .93) * 60)
cauda = A[9:] + B[::-1][:-9]
pelagem(cauda, lambda p: 178 if p[1] > 222 else 60, 260, fonte=(-.1, -1), comp=(3, 6), contorno=0)
k = int(len(A) * .8)
ponta = A[k:] + B[k:][::-1]
G.fill(ponta, BRANCO); G.pelo(ponta, 40, lambda p: 180, (3, 6), op=.6, w=.45, cor="#6d6358")
G.hachura(ponta, 5, 1.6, luz(ponta, (0, -1)), .55, op=.5)
for q in range(5):
    y = A[k][1] + (B[k][1] - A[k][1]) * (q + .5) / 5
    G.traco([(A[k][0] + 3, y), (A[k][0] - random.uniform(3, 7), y)], 1.4, PRETO)
G.traco(A[7:] + B[::-1][:-7], 1.2)

# ---------- cabeça de três quartos, voltada para a esquerda ----------
G.add('<g transform="translate(132 78) scale(1.12) translate(-132 -78)">')
# orelha de lá
o1 = forma([(108, 62), (109, 48), (107, 33), (119, 43), (128, 54)], 6)
G.fill(o1, PRETO); G.fill(forma([(111.5, 58), (112, 48), (110, 39), (118, 47), (123, 55)], 5), ROSA)
G.hachura(o1, 70, 1.6, lambda p: 1 if p[0] > 113 else 0, .5, op=.5); G.contorno(o1, 1.1)
# orelha de cá
o2 = forma([(136, 53), (146, 41), (161, 30), (163, 46), (162, 64), (152, 66)], 6)
G.fill(o2, PRETO); G.fill(forma([(142, 54), (149, 45), (158, 36.500), (159, 48), (156, 60), (149, 60)], 5), ROSA)
G.hachura(o2, 105, 1.6, lambda p: 1 if p[0] < 153 else 0, .5, op=.45)
G.contorno(o2, 1.1)
for k in range(9): G.curva([(143 + k * 1.3, 60 - k * .4), (146 + k * 1.2, 52 - k * .8), (149 + k * 1.1, 45 - k * .6)], .45, BRANCO, .8)
for k in range(5): G.curva([(113 + k * 1.6, 58), (113 + k * 1.4, 52), (112.5 + k * 1.2, 46)], .4, BRANCO, .7)
# crânio, bochecha e queixo
cab = forma([(106, 62), (116, 53), (131, 50), (146, 53), (158, 62), (163, 76), (160, 90), (150, 100), (136, 106), (120, 107), (110, 101), (104, 91), (101, 77)], 10)
def dir_cab(p):
    return math.degrees(math.atan2(p[1] - 84, p[0] - 119))
sh = pelagem(cab, dir_cab, 420, comp=(2, 4.4))
for p in catmull([(161, 84), (155, 96), (146, 102)], 5): G.traco([p, (p[0] + 2.5, p[1] + 2.5)], .7, INK)
# listra branca da testa, focinho e queixo
mancha = forma([(118, 55), (121, 64), (123, 74), (130, 82), (139, 90), (142, 97), (134, 104), (121, 106), (111, 100), (106, 91), (109, 82), (115, 74), (116, 64)], 7)
branco(mancha, dir_cab, 120, ang=-40, contorno=0, comp=(1.8, 3.6))
for i, p in enumerate(mancha[::3]):  # borda de pelo, não de recorte
    a = math.radians(dir_cab(p)); G.traco([p, (p[0] + math.cos(a) * 2.6, p[1] + math.sin(a) * 2.6)], .8, BRANCO, .95)
# olhos: fenda vertical, reflexo e canto escuro
def olho(cx, cy, rx, ry, rot, px):
    G.add(f'<g transform="rotate({rot} {cx} {cy})"><path d="M{cx - rx - 1.5},{cy + 1.2} Q{cx - rx * .3},{cy - ry * 1.55} {cx + rx + 1.2},{cy - .8} Q{cx + rx * .3},{cy + ry * 1.5} {cx - rx - 1.5},{cy + 1.2}Z" fill="{INK}" stroke="{FIO_L}" stroke-width=".6"/>'
          f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{VERDE}"/><path d="M{cx - rx},{cy - .6} A{rx},{ry} 0 0 1 {cx + rx},{cy - .6} Q{cx},{cy - ry * .5} {cx - rx},{cy - .6}Z" fill="#2c5f3c" opacity=".85"/>'
          + "".join(f'<path d="M{cx + px + math.cos(t) * 1.6:.1f},{cy + math.sin(t) * 2:.1f} L{cx + math.cos(t) * rx * .86:.1f},{cy + math.sin(t) * ry * .86:.1f}" stroke="#1f4a2c" stroke-width=".3"/>' for t in [k * math.pi / 8 for k in range(16)])
          + f'<ellipse cx="{cx + px}" cy="{cy}" rx="1.25" ry="{ry * .86:.1f}" fill="{INK}"/><circle cx="{cx + px - 1.5}" cy="{cy - 1.8}" r=".95" fill="#fff"/></g>')
olho(109.5, 78, 4.3, 4.6, 8, -.6)
olho(136, 77, 5.6, 5, -12, -1)
# nariz, boca, almofadas do bigode
G.curva([(117, 74), (114, 82), (112.5, 87)], .5, "#6d6358", .8); G.curva([(126, 78), (123, 84), (121, 88)], .5, "#6d6358", .8)
nz = forma([(111.5, 88), (116, 86.6), (121, 88), (118.5, 91.3), (116, 92.6), (113.6, 91.3)], 5)
G.fill(nz, ROSA); G.contorno(nz, .8); G.traco([(114, 90.4), (114.8, 90.8)], .8); G.traco([(118.4, 90.4), (117.6, 90.8)], .8)
G.traco([(116, 92.6), (116, 95.4)], .8)
G.curva([(116, 95.4), (112.5, 98), (108.5, 96.6)], .9); G.curva([(116, 95.4), (121, 98.6), (128, 96.4)], .9)
G.curva([(111, 101.5), (117, 103.4), (124, 102)], .5, INK, .6)
for r in range(3):
    for c in range(4):
        G.add(f'<circle cx="{123 + c * 2.6 + r * .5:.1f}" cy="{90.500 + r * 2.1 - c * .3:.1f}" r=".5" fill="{INK}" opacity=".8"/>')
        if c < 2: G.add(f'<circle cx="{109.8 - c * 1.8:.1f}" cy="{91 + r * 2:.1f}" r=".45" fill="{INK}" opacity=".7"/>')
for k in range(4):
    G.curva([(127, 91 + k * 1.6), (148, 88 + k * 4.6), (171 - k * 2, 90 + k * 8.5)], .5, PAPER, .95)
    G.curva([(108.500, 92 + k * 1.4), (92, 90 + k * 4), (74 + k * 2, 92 + k * 7.5)], .5, PAPER, .95)
for k in range(3): G.curva([(134 + k * 2.4, 69), (138 + k * 3, 60), (145 + k * 4, 54 + k)], .4, FIO_L, .8)
G.add('</g>')

G.salvar(OUT)
