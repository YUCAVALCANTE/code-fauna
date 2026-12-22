#!/usr/bin/env python3
"""Gera img/jogos/arte/weaver-hub-gravura.svg: um tecelão-de-aldeia (Ploceus cucullatus) macho agarrado ao ninho
de palha que ele mesmo teceu, pendurado num galho, no estilo das gravuras de história natural do século XIX, como a
cobra-coral do Coral.py: contorno a traço, penas em traços curtos, hachura no lado da sombra e pontilhado. Atrás, em
creme, ramos que se separam e voltam a se juntar e um pedido de mudança: o assunto do jogo (colaboração no GitHub).
Paleta do Weaver.hub. Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_gravura_weaver.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, mascara, peca, galho, folha

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/weaver-hub-gravura.svg"
INK, PAPER, ACC = "#14100a", "#f5ecd9", "#d9a55b"
PALHA, PALHA_L, PALHA_D = "#b48c4c", "#dcbc7c", "#6e5028"
AMARELO, AMARELO_D, OLIVA = "#f1c83c", "#c3951c", "#8c8a2c"
G = Gravura((0, -18, 340, 258), INK, PAPER, seed=3401)
M = mascara(G, "wv", 90, 90, 150)

# ---------- fundo: ramos que se separam e se juntam (merge) e um pedido de mudança ----------
fundo = [f'<g fill="none" stroke="{PAPER}" stroke-width="1" opacity=".5" {M}>',
         '<path d="M14,150 H150"/><path d="M40,150 C52,150 56,118 70,118 H104 C118,118 122,150 134,150"/>',
         '<path d="M86,118 C96,118 98,92 110,92 H128"/>']
for x, y in ((14, 150), (40, 150), (70, 118), (104, 118), (134, 150), (150, 150), (110, 92), (128, 92)):
    fundo.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#2b2418"/>')
fundo.append('</g>')
G.add("".join(fundo))
G.add(f'<g fill="none" stroke="{ACC}" stroke-width="1.3" opacity=".85" {M}><circle cx="40" cy="58" r="4"/><circle cx="40" cy="92" r="4"/><circle cx="74" cy="92" r="4"/>'
      '<path d="M40,62 V88 M74,88 V70 C74,62 68,58 60,58 H50"/><path d="M54,54 l-5,4 5,4"/></g>')

# ---------- galho ----------
galho(G, 130, 18, 340, 34, 7, "#6b4a2a", "#3e2a16")
folha(G, (300, 30), 34, -150, "#5f7a3a", INK); folha(G, (318, 33), 30, -30, "#6d8a42", INK)
folha(G, (160, 21), 28, 200, "#5f7a3a", INK)

# ---------- ninho tecido, pendurado, com o túnel de entrada embaixo ----------
ninho = forma([(244, 20), (262, 21), (284, 50), (298, 92), (294, 130), (276, 152), (262, 160), (256, 186), (250, 204),
               (238, 208), (228, 202), (232, 178), (226, 152), (214, 124), (212, 88), (222, 48)], 10)
G.fill(ninho, PALHA)
sh = luz(ninho, (-.7, -.6))
G.fill(forma([(232, 46), (252, 30), (266, 52), (262, 96), (240, 118), (224, 96)], 8), PALHA_L, .55)
# fios de palha que acompanham a forma: arcos em volta do ninho e fios soltos
cx, cy = 254, 100
for k in range(150):
    a0 = random.uniform(0, 2 * math.pi); da = random.uniform(.35, .8)
    rx, ry = random.uniform(14, 44), random.uniform(20, 70)
    pts = [(cx + rx * math.cos(a0 + da * t / 6), cy + ry * math.sin(a0 + da * t / 6)) for t in range(7)]
    from gravura_base import dentro
    if all(dentro(p, ninho) for p in pts):
        d = sh(pts[3])
        G.curva(pts, .55, PALHA_D if d > .5 else PALHA_L, .55 + .35 * d, 4)
G.pelo(ninho, 260, lambda p: 70 + (p[0] - cx) * .8, (5, 11), w=.5, op=.55, cor=PALHA_D, curv=.35)
# trama: fios cruzados em duas direções, como capim trançado
G.pelo(ninho, 170, lambda p: 35, (6, 10), w=.6, op=.5, cor=PALHA_L, curv=.15)
G.pelo(ninho, 170, lambda p: 145, (6, 10), w=.6, op=.5, cor=PALHA_D, curv=.15)
G.hachura(ninho, -35, 2.0, sh, .55, op=.5)
G.hachura(ninho, 27, 2.8, sh, .74, op=.35, w=.42)
G.pontilhado(ninho, 260, lambda p: sh(p) ** 1.5)
G.contorno(ninho, 1.2)
for _ in range(16):  # pontas soltas de capim
    t = random.random(); i = int(t * (len(ninho) - 1)); p = ninho[i]
    a = math.atan2(p[1] - cy, p[0] - cx) + random.uniform(-.5, .5); L = random.uniform(5, 13)
    G.curva([p, (p[0] + math.cos(a) * L * .6, p[1] + math.sin(a) * L * .6 + 2), (p[0] + math.cos(a) * L, p[1] + math.sin(a) * L + 4)], .6, PALHA_D, .8)
boca = oval((239, 204), 8, 3.4, -8)
G.fill(boca, "#1a120a"); G.contorno(boca, .8)

# ---------- tecelão agarrado ao lado do ninho (desenhado em escala 1,3 a partir do ponto em que segura o ninho) ----------
G.add('<g transform="translate(216 140) scale(1.3) translate(-216 -140)">')
# pernas rosadas segurando os fios do ninho
for (a, b) in (((208, 146), (226, 152)), ((212, 124), (227, 128))):
    G.traco([a, b], 1.6, "#c99486"); G.traco([a, b], .5, INK, .6)
    for d in (-35, 0, 35):
        r = math.radians(d); G.traco([b, (b[0] + 5 * math.cos(r), b[1] + 5 * math.sin(r))], .9, "#8a5e54")

cauda = forma([(196, 140), (206, 138), (214, 170), (208, 174), (198, 170)], 6)
peca(G, cauda, OLIVA, pontos=60, contorno=1.0, cruzada=False)
for x in (201, 206, 210): G.traco([(x - 3, 144), (x, 170)], .45, INK, .6)
corpo = forma([(186, 92), (204, 86), (218, 100), (220, 124), (212, 144), (198, 148), (184, 136), (180, 112)], 10)
peca(G, corpo, AMARELO, PALHA_L, pelo=200, dir_pelo=lambda p: 100, comp=(2, 4), pontos=160, cor_pelo=AMARELO_D,
     brilho=forma([(186, 100), (198, 94), (200, 116), (188, 128)], 6))
# asa dobrada: coberteiras pretas com borda amarela, rêmiges oliva
asa = forma([(200, 98), (214, 100), (222, 122), (220, 146), (210, 156), (204, 140), (200, 116)], 8)
G.fill(asa, "#2a2614")
G.escamas(asa, 5.2, 2.6, w=.9, op=.95, cor=AMARELO, ang=-70)
G.fill(forma([(206, 132), (218, 128), (220, 146), (210, 156)], 6), OLIVA, .9)
for k in range(4): G.curva([(204 + k * 3, 140), (209 + k * 3, 150), (212 + k * 2, 158)], .5, INK, .7)
G.hachura(asa, -40, 1.6, luz(asa, (-.8, -.4)), .5, op=.45)
G.contorno(asa, 1.0)
# cabeça: coroa amarela, máscara preta na face e garganta, olho vermelho, bico cônico forte
cab = forma([(170, 76), (178, 62), (194, 58), (206, 66), (208, 82), (200, 94), (184, 96), (172, 88)], 10)
peca(G, cab, AMARELO, pelo=90, dir_pelo=lambda p: 20, comp=(1.6, 3), pontos=40, cor_pelo=AMARELO_D, cruzada=False)
mascara_preta = forma([(170, 74), (178, 66), (190, 68), (196, 80), (194, 96), (186, 106), (178, 100), (171, 88)], 8)
G.fill(mascara_preta, "#1a1712"); G.pelo(mascara_preta, 40, lambda p: 80, (1.5, 3), w=.4, op=.5, cor="#4a4436")
G.contorno(cab, 1.1)
G.add(f'<circle cx="185" cy="74" r="3.2" fill="#b3261e" stroke="{INK}" stroke-width=".7"/><circle cx="185" cy="74" r="1.5" fill="#120c08"/><circle cx="184.2" cy="73.2" r=".6" fill="{PAPER}"/>')
bico = forma([(172, 70), (156, 77), (172, 84)], 4)
G.add(f'<path d="M173,69 Q160,74 154,78 Q162,82 173,85 Z" fill="#2a2620" stroke="{INK}" stroke-width=".9"/><path d="M172,77 L156,78" stroke="#6a6458" stroke-width=".5"/>')
G.add('</g>')

G.salvar(OUT)
