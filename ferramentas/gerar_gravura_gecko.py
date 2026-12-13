#!/usr/bin/env python3
"""Gera img/jogos/arte/gecko-test-gravura.svg: uma lagartixa-diurna (Phelsuma) vista de cima, subindo na diagonal,
no estilo das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, escamas
miúdas, hachura no lado da sombra, pontilhado, manchas e as almofadas dos dedos. Atrás, em creme e verde, uma lista
de verificação com casos marcados e uma lupa sobre um defeito: o assunto do jogo (qualidade e testes de software).
Paleta do Gecko.test. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_gecko.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca, tubo, dentro

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/gecko-test-gravura.svg"
INK, PAPER, VERDE_N = "#07160f", "#ecf8ea", "#8fe08a"
PELE, PELE_L, PELE_D, MANCHA = "#6fbe68", "#b4e39c", "#356f3d", "#e7963f"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=909)
M = mascara(G, "gt", 240, 70, 190)

# ---------- fundo: lista de testes e lupa ----------
f = []
for k in range(6):
    y = 22 + k * 18
    f.append(f'<rect x="196" y="{y - 5}" width="10" height="10" rx="2"/>')
    f.append(f'<path d="M214,{y} h{random.randint(40, 80)}" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".42" {M}>{"".join(f)}</g>')
for k in (0, 1, 2, 4, 5):
    y = 22 + k * 18
    G.add(f'<path d="M198,{y} l3,3 l6,-7" fill="none" stroke="{VERDE_N}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
G.add(f'<path d="M198,{22 + 3 * 18 - 3} l6,6 M204,{22 + 3 * 18 - 3} l-6,6" stroke="#f08a6a" stroke-width="1.5" stroke-linecap="round" opacity=".9"/>')
G.add(f'<g fill="none" stroke="{PAPER}" opacity=".7"><circle cx="300" cy="76" r="16" stroke-width="1.6"/><path d="M311,88 l14,14" stroke-width="3.4" stroke-linecap="round"/></g>')
G.add(f'<circle cx="300" cy="76" r="15" fill="{PAPER}" opacity=".06"/>')
G.add(f'<g fill="#f08a6a" opacity=".85"><ellipse cx="298" cy="76" rx="4" ry="3"/></g><g stroke="#f08a6a" stroke-width=".8" opacity=".85">'
      '<path d="M294,73 l-3,-2 M294,79 l-3,2 M302,73 l3,-2 M302,79 l3,2 M298,73 v-3"/></g>')

# ---------- folha larga onde a lagartixa sobe ----------
fol = forma([(10, 220), (60, 150), (140, 96), (230, 128), (300, 196), (290, 228), (40, 230)], 10)
G.fill(fol, "#24543c")
G.curva([(30, 226), (130, 150), (290, 214)], 1.0, PAPER, .3)
for t in range(1, 9):
    a = (30 + t * 30, 226 - t * 9 + (t - 4) ** 2 * .9)
    G.curva([a, (a[0] - 6, a[1] - 26), (a[0] - 18, a[1] - 46)], .6, PAPER, .22)
G.hachura(fol, 20, 2.2, lambda p: 1 if p[1] > 200 else .0, .5, op=.4)
G.contorno(fol, .9, PAPER, .25)

# ---------- patas ----------
def pata(ombro, cot, mao, ang):
    G.traco([ombro, cot, mao], 8.4, INK); G.traco([ombro, cot, mao], 6.6, PELE_D)
    G.traco([ombro, cot], 3, PELE, .9)
    for k in range(5):
        a = math.radians(ang - 60 + k * 30)
        q = (mao[0] + math.cos(a) * 9, mao[1] + math.sin(a) * 9)
        G.traco([mao, q], 2.2, INK); G.traco([mao, q], 1.3, PELE_D)
        G.add(f'<ellipse cx="{q[0]:.1f}" cy="{q[1]:.1f}" rx="2.6" ry="2" fill="{PELE_L}" stroke="{INK}" stroke-width=".6" transform="rotate({math.degrees(a):.0f} {q[0]:.1f} {q[1]:.1f})"/>')
        for d in (-1, 0, 1): G.traco([(q[0] + math.cos(a + 1.57) * d * .9 - math.cos(a), q[1] + math.sin(a + 1.57) * d * .9 - math.sin(a)), (q[0] + math.cos(a + 1.57) * d * .9 + math.cos(a), q[1] + math.sin(a + 1.57) * d * .9 + math.sin(a))], .3, INK, .6)

pata((122, 98), (100, 112), (88, 132), 130)
pata((136, 82), (154, 60), (170, 54), -40)
pata((188, 136), (172, 160), (176, 182), 100)
pata((204, 122), (232, 116), (244, 96), -60)

# ---------- corpo: cabeça, tronco e cauda que enrola ----------
esp = [(80, 56), (96, 70), (112, 84), (134, 96), (160, 112), (190, 126), (214, 140), (236, 160), (246, 184), (236, 204), (214, 208), (206, 194), (216, 184)]
lar = [5, 11, 9, 15, 19, 17, 12, 9, 6.5, 4.6, 3, 1.8, .8]
pol, sp, l1, l2 = tubo(esp, lar)
sh = luz(pol, (-.5, -.85))
G.fill(pol, PELE)
dorso = tubo(esp[1:9], [4, 3, 6, 7, 6, 4, 3, 2])[0]
G.fill(dorso, PELE_L, .55)
random.seed(4)
for _ in range(40):
    i = random.randint(8, len(sp) - 12)
    p = sp[i]; r = random.uniform(1.2, 2.8)
    q = (p[0] + random.uniform(-6, 6), p[1] + random.uniform(-6, 6))
    if dentro(q, pol): G.add(f'<ellipse cx="{q[0]:.1f}" cy="{q[1]:.1f}" rx="{r:.1f}" ry="{r * .7:.1f}" fill="{MANCHA}" opacity=".85"/>')
G.escamas(pol, 3.2, 1.3, w=.3, op=.35, cor=PELE_D)
G.hachura(pol, -40, 1.8, sh, .55, op=.5)
G.pontilhado(pol, 300, lambda p: sh(p) ** 1.5)
for i in range(30, len(sp) - 6, 6):
    a, b = l1[i], l2[i]
    G.traco([a, b], .45, INK, .4)
G.contorno(pol, 1.3)
cab = forma([(66, 46), (80, 40), (98, 48), (110, 66), (104, 82), (88, 84), (74, 72), (64, 56)], 8)
G.fill(cab, PELE); G.fill(forma([(76, 50), (92, 50), (100, 64), (90, 70), (80, 62)], 6), PELE_L, .6)
G.escamas(cab, 2.6, 1.1, w=.3, op=.35, cor=PELE_D)
G.hachura(cab, -40, 1.6, luz(cab, (-.5, -.85)), .58, op=.5)
G.contorno(cab, 1.3)
# olhos grandes e narinas
for c in ((80, 72), (100, 54)):
    G.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="4.4" fill="#d8b04a" stroke="{INK}" stroke-width=".8"/>')
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx=".9" ry="3.4" fill="{INK}" transform="rotate(45 {c[0]} {c[1]})"/>')
    G.add(f'<circle cx="{c[0] - 1.4}" cy="{c[1] - 1.6}" r=".8" fill="{PAPER}"/>')
G.add(f'<circle cx="69" cy="52" r=".9" fill="{INK}"/><circle cx="73" cy="47" r=".9" fill="{INK}"/>')

G.salvar(OUT)
