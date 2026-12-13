#!/usr/bin/env python3
"""Gera img/jogos/arte/honeybee-auto-gravura.svg: uma abelha-europeia (Apis mellifera) pousada numa flor, no estilo
das gravuras de história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, pelo do tórax em
traços curtos, faixas do abdome, asas translúcidas com nervuras, a cesta de pólen, hachura e pontilhado. Atrás, em
creme e âmbar, favos que formam um fluxograma (gatilho, regra, ação) com setas: o assunto do jogo (automação de
processos). Paleta do Honeybee.auto. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_honeybee.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/honeybee-auto-gravura.svg"
INK, PAPER, AMBAR = "#120f0c", "#f7efdf", "#f2b233"
PELO, PELO_D, FAIXA, OURO, ASA = "#c99a4a", "#7a5a2a", "#2a2018", "#e8b23a", "#e6eef2"
PET, PET_L, PET_D = "#e9e2f2", "#ffffff", "#b6a6cc"
G = Gravura((0, 0, 330, 240), INK, PAPER, seed=1851)
M = mascara(G, "hb", 240, 70, 180)

# ---------- fundo: favos-fluxograma ----------
def hexa(c, r): return [(c[0] + r * math.cos(math.radians(60 * k + 30)), c[1] + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
cel = [((206, 30), "gatilho"), ((246, 30), ""), ((226, 64), ""), ((266, 64), "regra"), ((306, 64), ""), ((286, 98), "ação"), ((246, 98), "")]
f = "".join(f'<path d="{line(hexa(c, 19))}Z"/>' for c, _ in cel)
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".4" {M}>{f}</g>')
for c in ((206, 30), (266, 64), (286, 98)):
    G.add(f'<path d="{line(hexa(c, 19))}Z" fill="{AMBAR}" fill-opacity=".18" stroke="{AMBAR}" stroke-width="1.2" opacity=".9" {M}/>')
G.add(f'<defs><marker id="hb-s" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{AMBAR}"/></marker></defs>')
G.add(f'<g stroke="{AMBAR}" stroke-width="1.1" fill="none" {M}><path d="M218,40 L252,58" marker-end="url(#hb-s)"/><path d="M272,78 L280,88" marker-end="url(#hb-s)"/></g>')
G.add(f'<g {M}><path d="M200,30 h12 M206,24 v12" stroke="{AMBAR}" stroke-width="1.4"/><path d="M260,64 l4,4 l8,-8" stroke="{AMBAR}" stroke-width="1.4" fill="none"/><path d="M280,98 l12,0 l-4,-4 M292,98 l-4,4" stroke="{AMBAR}" stroke-width="1.3" fill="none"/></g>')

# ---------- flor ----------
G.curva([(120, 240), (118, 214), (126, 190)], 3, "#4f7a46"); G.curva([(120, 240), (118, 214), (126, 190)], .6, INK)
for k in range(8):
    a = math.radians(k * 45 + 10)
    c = (126 + math.cos(a) * 20, 186 + math.sin(a) * 9)
    p = oval(c, 20, 8, math.degrees(a))
    G.fill(p, PET); G.hachura(p, math.degrees(a) + 90, 1.6, lambda q, a=a: 1 if math.sin(a) > -.2 else 0, .5, op=.3)
    G.traco([(126, 186), (126 + math.cos(a) * 32, 186 + math.sin(a) * 15)], .4, PET_D, .8); G.contorno(p, .8)
G.add(f'<ellipse cx="126" cy="184" rx="11" ry="6" fill="{OURO}" stroke="{INK}" stroke-width=".8"/>')
G.pontilhado(oval((126, 184), 10, 5.4), 50, lambda p: 1, op=.6)

# ---------- asas (atrás) ----------
for pts in ([(150, 104), (176, 62), (214, 44), (236, 52), (220, 76), (176, 104)], [(156, 108), (196, 90), (230, 92), (236, 104), (206, 114), (168, 114)]):
    a = forma(pts, 8)
    G.fill(a, ASA, .45)
    for k in range(4): G.curva([pts[0], ((pts[0][0] + pts[3][0]) / 2 + k * 3, (pts[0][1] + pts[3][1]) / 2 + k * 4 - 6), (pts[3][0] - k * 8, pts[3][1] + k * 6)], .45, PAPER, .7)
    G.contorno(a, .8, PAPER, .8)

# ---------- pernas ----------
for pts in ([(140, 130), (128, 152), (122, 176)], [(156, 132), (154, 156), (142, 178)], [(170, 130), (186, 154), (166, 180)]):
    G.traco(pts, 2.2, INK); G.traco(pts, 1.2, PELO_D)
G.add(f'<ellipse cx="180" cy="158" rx="6" ry="8" fill="{OURO}" stroke="{INK}" stroke-width=".8" transform="rotate(30 180 158)"/>')
G.pontilhado(oval((180, 158), 5, 7, 30), 30, lambda p: 1, op=.5)

# ---------- abdome com faixas ----------
abd = oval((206, 132), 38, 24, 18)
G.fill(abd, OURO)
from gravura_base import poly
G.add(f'<defs><clipPath id="hb-abd"><path d="{poly(abd)}"/></clipPath></defs><g clip-path="url(#hb-abd)">')
for k in range(4):
    x = 190 + k * 15
    G.fill(forma([(x, 90), (x + 7, 90), (x + 2, 180), (x - 5, 180)], 4), FAIXA, .9)
G.add('</g>')
G.pelo(abd, 70, lambda p: 110, (2, 3.5), op=.5, w=.35)
G.hachura(abd, -20, 1.7, luz(abd, (-.3, -1)), .55, op=.45)
G.add(f'<path d="M180,116 q20,-10 40,0" fill="none" stroke="{PAPER}" stroke-width="1.6" opacity=".5" stroke-linecap="round"/>')
G.contorno(abd, 1.2)

# ---------- tórax peludo e cabeça ----------
tor = oval((154, 114), 22, 20, 0)
peca(G, tor, PELO, pelo=180, dir_pelo=lambda p: math.degrees(math.atan2(p[1] - 114, p[0] - 154)), comp=(2.5, 5), pontos=120, contorno=1.2)
for k in range(30):
    a = 2 * math.pi * k / 30; b = (154 + 21 * math.cos(a), 114 + 19 * math.sin(a))
    G.traco([b, (b[0] + 3 * math.cos(a), b[1] + 3 * math.sin(a))], .5, PELO_D, .8)
cab = oval((122, 120), 15, 16, -10)
peca(G, cab, "#5a4430", pelo=60, dir_pelo=180, comp=(2, 3), pontos=60, contorno=1.1)
olho = oval((124, 114), 6, 9, -10)
G.fill(olho, "#1e1812"); G.escamas(olho, 2, .8, w=.3, op=.6, cor=PAPER); G.contorno(olho, .7)
for base, ponta in [((114, 108), (90, 88)), ((118, 106), (100, 80))]:
    seg = catmull([base, ((base[0] + ponta[0]) / 2 + 2, (base[1] + ponta[1]) / 2 + 4), ponta], 6)
    G.traco(seg, 1.4, PELO)
G.traco([(112, 130), (108, 142)], 1.4, PELO)

G.salvar(OUT)
