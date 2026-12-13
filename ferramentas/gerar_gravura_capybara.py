#!/usr/bin/env python3
"""Gera img/jogos/arte/capybara-digital-gravura.svg: uma capivara (Hydrochoerus hydrochaeris) deitada na beira do
rio com um passarinho nas costas, no estilo das gravuras de história natural do século XIX, como a cobra-coral do
Coral.py: contorno a traço, pelo em traços curtos, hachura no lado da sombra e pontilhado. Atrás, em creme e terracota,
um envelope, um cadeado e o sinal de wi-fi: o assunto do jogo (letramento digital e segurança no dia a dia).
Paleta do Capybara.digital. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_capybara.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, mascara, peca

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/capybara-digital-gravura.svg"
INK, PAPER, TERRA = "#101510", "#f3efe4", "#e08a5f"
PELO, PELO_L, PELO_D = "#9a6c46", "#c69a6e", "#5e3f26"
G = Gravura((0, 0, 340, 230), INK, PAPER, seed=1800)
M = mascara(G, "cp", 250, 60, 170)

# ---------- fundo: envelope, cadeado, wi-fi ----------
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".5" {M}><rect x="204" y="22" width="44" height="30" rx="2"/><path d="M204,22 l22,16 l22,-16"/>'
      '<path d="M274,40 a16,16 0 0 1 28,0 M279,47 a10,10 0 0 1 18,0"/><circle cx="288" cy="54" r="2"/></g>')
G.add(f'<g {M}><rect x="240" y="74" width="24" height="20" rx="3" fill="none" stroke="{TERRA}" stroke-width="1.4" opacity=".9"/>'
      f'<path d="M245,74 v-6 a7,7 0 0 1 14,0 v6" fill="none" stroke="{TERRA}" stroke-width="1.4" opacity=".9"/><circle cx="252" cy="83" r="2.2" fill="{TERRA}"/><path d="M252,85 v4" stroke="{TERRA}" stroke-width="1.4"/></g>')
G.add(f'<g {M}><path d="M300,88 l12,-12" stroke="{PAPER}" stroke-width=".8" stroke-dasharray="2 2" opacity=".5"/><path d="M226,52 l18,20" stroke="{PAPER}" stroke-width=".8" stroke-dasharray="2 2" opacity=".5"/></g>')

# ---------- rio e margem ----------
for k in range(7):
    y = 196 + k * 4.4
    for _ in range(4):
        a = random.uniform(0, 320); L = random.uniform(20, 70)
        G.traco([(a, y), (a + L, y)], .6, PAPER, .45 - k * .05)
margem = forma([(0, 196), (60, 184), (180, 180), (300, 186), (340, 192), (340, 200), (0, 204)], 6)
G.fill(margem, "#5d6a3e"); G.hachura(margem, 0, 1.6, lambda p: 1, .5, op=.4); G.contorno(margem, .9)
for x in range(4, 336, 6):
    if random.random() < .7:
        h = random.uniform(5, 14); G.curva([(x, 190), (x + random.uniform(-2, 2), 190 - h / 2), (x + random.uniform(-4, 4), 190 - h)], .6, "#8fae6a", .7)
# aguapé
for c in ((40, 210), (300, 216)):
    G.add(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="12" ry="3.2" fill="#5f8f4a" stroke="{INK}" stroke-width=".6"/>')

# ---------- corpo deitado ----------
corpo = forma([(90, 150), (104, 118), (140, 100), (194, 96), (244, 104), (280, 124), (290, 154), (276, 178), (232, 186), (170, 188), (114, 182), (92, 170)], 10)
peca(G, corpo, PELO, pelo=520, dir_pelo=lambda p: 160 + (p[1] - 140) * .4, comp=(3, 7), pontos=380)
G.fill(forma([(140, 104), (194, 100), (240, 108), (220, 118), (160, 118)], 8), PELO_L, .55)
G.curva([(244, 112), (270, 136), (274, 166), (258, 182)], .9, INK, .55)
for x in (120, 160, 236, 262):
    pe = forma([(x - 10, 182), (x + 10, 182), (x + 12, 190), (x - 12, 190)], 4)
    G.fill(pe, PELO_D); G.contorno(pe, .8)

# ---------- cabeça quadrada ----------
cab = forma([(34, 128), (40, 108), (62, 96), (96, 94), (118, 104), (124, 128), (116, 154), (94, 166), (60, 166), (38, 154)], 8)
peca(G, cab, PELO, pelo=180, dir_pelo=lambda p: 170, comp=(2.5, 5), pontos=160, passo=1.8)
G.fill(forma([(32, 130), (38, 122), (50, 126), (52, 148), (40, 154)], 6), PELO_D, .9)
G.add(f'<ellipse cx="38" cy="132" rx="2.6" ry="1.8" fill="{INK}"/>')
G.curva([(36, 148), (46, 152), (54, 150)], .8, INK, .8)
G.add(f'<circle cx="74" cy="114" r="3" fill="{INK}"/><circle cx="73" cy="113" r=".9" fill="{PAPER}"/>')
G.curva([(66, 110), (74, 106), (82, 110)], .7, INK, .7)
orelha = oval((106, 98), 7, 5, -30)
G.fill(orelha, PELO_D); G.contorno(orelha, .9)

# ---------- passarinho nas costas (bem-te-vi) ----------
G.add(f'<path d="M200,96 q4,-18 20,-20 q10,0 12,8 l8,2 l-8,2 q-2,10 -14,12 q-10,2 -18,-4z" fill="#e8c23a" stroke="{INK}" stroke-width=".9"/>')
G.add(f'<path d="M214,78 q8,-4 16,2 l-2,4 q-8,-4 -14,-2z" fill="{PAPER}" stroke="{INK}" stroke-width=".5"/>')
G.add(f'<path d="M212,76 q8,-6 18,0 l-2,2 q-8,-4 -16,0z" fill="#2a2420"/>')
G.add(f'<path d="M200,96 q10,-10 22,-6 q-6,8 -22,6z" fill="#6b5a3a" stroke="{INK}" stroke-width=".6"/>')
G.add(f'<circle cx="227" cy="83" r="1.3" fill="{INK}"/><path d="M200,94 l-10,4 l10,0z" fill="#6b5a3a" stroke="{INK}" stroke-width=".5"/>')
G.add(f'<path d="M210,98 v4 M216,98 v4" stroke="{INK}" stroke-width=".8"/>')

G.salvar(OUT)
