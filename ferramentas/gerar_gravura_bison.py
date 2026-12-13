#!/usr/bin/env python3
"""Gera img/jogos/arte/bison-sys-gravura.svg: um bisão-americano (Bison bison) de perfil, no estilo das gravuras de
história natural do século XIX, como a cobra-coral do Coral.py: contorno a traço, hachura no lado da sombra,
pontilhado e a capa de pelo grosso e encaracolado na corcova, nos ombros, na cabeça e na barba. Atrás, em creme, as
trilhas de uma placa de circuito com um chip: o assunto do jogo (arquitetura de computadores). Paleta do Bison.sys.
Desenho original, feito por código para ser reproduzível. Uso: python3 ferramentas/gerar_gravura_bison.py [saida.svg]"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravura_base import Gravura, forma, oval, catmull, luz, line, caixa

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/bison-sys-gravura.svg"
INK, PAPER, OURO = "#1c110a", "#f6ebdc", "#d9a066"
CAPA, CAPA_D, CAPA_L = "#5e3c22", "#3e2615", "#86593a"
CORPO, CORPO_L, CORPO_D = "#a7774a", "#c9996a", "#7a522f"
CHIFRE = "#2a2420"
VB = (0, 10, 360, 250)
G = Gravura(VB, INK, PAPER, seed=2026)

# ---------- fundo: trilhas de circuito em creme, apagando nas bordas ----------
G.add(f'<defs><radialGradient id="bs-fade" cx="190" cy="130" r="210" gradientUnits="userSpaceOnUse">'
      '<stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      f'<mask id="bs-mask"><rect x="0" y="10" width="360" height="250" fill="url(#bs-fade)"/></mask></defs>')
trilhas = [[(196, 30), (196, 46), (236, 46), (236, 24)], [(262, 22), (262, 40), (300, 40)], [(254, 74), (276, 74), (290, 60), (346, 60)],
           [(254, 56), (270, 56), (282, 44), (282, 24)], [(230, 74), (230, 82), (212, 82), (212, 66)], [(300, 74), (300, 86), (340, 86)],
           [(14, 40), (40, 40), (52, 52), (96, 52)], [(14, 70), (30, 70), (42, 82), (54, 82)], [(118, 24), (118, 36), (162, 36)]]
f = []
for t in trilhas:
    f.append(f'<path d="{line(t)}"/>')
    for c in (t[0], t[-1]): f.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="2.2"/>')
G.add(f'<g fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".34" stroke-linecap="round" mask="url(#bs-mask)">{"".join(f)}</g>')
# chip com pernas
chip = '<rect x="238" y="20" width="16" height="0"/>'
pernas = "".join(f'<path d="M{x},{24} v-6 M{x},{70} v6"/>' for x in range(244, 286, 6)) + \
         "".join(f'<path d="M{236},{y} h-6 M{294},{y} h6"/>' for y in range(32, 66, 6))
G.add(f'<g fill="none" stroke="{OURO}" stroke-width=".9" opacity=".7" mask="url(#bs-mask)"><rect x="236" y="24" width="58" height="46" rx="3"/>'
      f'<rect x="250" y="36" width="30" height="22" rx="1.5" stroke-dasharray="2 2"/>{pernas}</g>')

# ---------- chão: capim e linhas ----------
G.chao(10, 350, 238, 46, PAPER, .4)
for x in range(18, 350, 9):
    if random.random() < .55:
        h = random.uniform(4, 10)
        G.curva([(x, 240), (x + random.uniform(-2, 2), 240 - h / 2), (x + random.uniform(-3, 3), 240 - h)], .5, PAPER, .45)

# ---------- pernas de trás e cauda (atrás do corpo) ----------
def perna(pts, cor, sombra=True):
    p = forma(pts, 8)
    G.fill(p, cor)
    if sombra: G.hachura(p, -60, 1.8, luz(p, (-1, 0)), .5, op=.55)
    G.contorno(p, 1.0)
    return p

perna([(262, 160), (284, 160), (288, 186), (284, 206), (288, 226), (290, 238), (276, 240), (276, 226), (272, 204), (264, 186)], CORPO_D)
perna([(122, 178), (140, 178), (140, 204), (140, 226), (142, 238), (128, 240), (126, 226), (124, 204)], CAPA_D)
# cauda com tufo
G.curva([(314, 116), (322, 130), (324, 150), (322, 170)], 2.2, INK)
tufo = forma([(316, 166), (328, 166), (330, 184), (322, 194), (314, 184)], 6)
G.fill(tufo, CAPA_D); G.pelo(tufo, 30, lambda p: 95, (3, 7), op=.7, cor=PAPER, w=.35); G.contorno(tufo, .8)

# perna de trás da frente, com jarrete (o corpo cobre o alto da coxa)
perna([(270, 140), (306, 136), (312, 176), (304, 204), (308, 226), (310, 238), (294, 240), (294, 224), (286, 200), (276, 178)], CORPO)
# perna da frente visível (a capa cobre o alto)
perna([(140, 180), (172, 180), (170, 214), (166, 228), (170, 238), (156, 240), (154, 226), (148, 210)], CAPA_D)

# ---------- corpo: ancas e barriga, pelo curto ----------
corpo = forma([(120, 92), (170, 80), (230, 88), (282, 96), (308, 112), (318, 138), (312, 166), (298, 184), (264, 192),
               (220, 194), (176, 196), (140, 192), (120, 172)])
sh = luz(corpo, (-.5, -.9))
G.fill(corpo, CORPO)
G.fill(forma([(200, 96), (250, 94), (290, 104), (300, 120), (260, 116), (210, 112)]), CORPO_L, .7)
G.hachura(corpo, -28, 2.1, sh, .5, op=.5)
G.hachura(corpo, 34, 3.0, sh, .7, op=.35, w=.4)
G.pontilhado(corpo, 500, lambda p: sh(p) ** 1.5)
G.pelo(corpo, 160, lambda p: 100, (2.5, 5), op=.45, w=.4)
G.contorno(corpo, 1.4)
G.curva([(286, 150), (300, 160), (306, 184)], .7, INK, .5)
# músculo da coxa
G.curva([(262, 106), (286, 120), (296, 146), (288, 176)], .8, INK, .6)

for x, y in ((302, 240), (284, 240), (142, 240), (164, 240)):
    G.add(f'<path d="M{x - 9},{y} q1,-6 9,-6 q8,0 9,6z" fill="{CHIFRE}" stroke="{INK}" stroke-width=".8"/>')

# ---------- capa de pelo: corcova, ombros e calças ----------
capa = forma([(66, 112), (88, 80), (116, 58), (146, 46), (174, 56), (192, 80), (204, 110), (206, 146), (198, 176), (186, 196),
              (166, 210), (144, 214), (124, 206), (106, 186), (90, 164), (74, 140)])
shc = luz(capa, (-.4, -.9))
G.fill(capa, CAPA)
G.fill(forma([(110, 66), (146, 52), (170, 60), (160, 76), (130, 80)]), CAPA_L, .8)
G.hachura(capa, -40, 2.0, shc, .45, op=.5)
G.pontilhado(capa, 400, lambda p: shc(p) ** 1.3)
# cachos: pequenos arcos em espiral, mais claros em cima
for _ in range(240):
    x0, x1, y0, y1 = caixa(capa)
    p = (random.uniform(x0, x1), random.uniform(y0, y1))
    from gravura_base import dentro
    if not dentro(p, capa): continue
    r = random.uniform(1.6, 3.2); a0 = random.uniform(0, 6.28)
    pts = [(p[0] + r * (1 - k / 14) * math.cos(a0 + k * .5), p[1] + r * (1 - k / 14) * math.sin(a0 + k * .5)) for k in range(12)]
    clara = shc(p) < .45
    G.traco(pts, .45, CAPA_L if clara else INK, .75 if clara else .55)
G.pelo(capa, 220, lambda p: 92 + (p[0] - 140) * .2, (4, 9), op=.55, w=.45)
# franja grossa embaixo da capa (calças e peito)
borda = [(198, 176), (186, 196), (166, 210), (144, 214), (124, 206), (106, 186)]
for a, b in zip(catmull(borda, 6)[:-1], catmull(borda, 6)[1:]):
    for _ in range(2):
        x = a[0] + (b[0] - a[0]) * random.random(); y = a[1] + (b[1] - a[1]) * random.random()
        G.curva([(x, y - 4), (x + random.uniform(-2, 2), y + 3), (x + random.uniform(-3, 3), y + random.uniform(7, 12))], .6, INK, .7)
G.contorno(capa, 1.5)

# ---------- cabeça baixa, barba e chifre ----------
barba = forma([(66, 196), (92, 192), (106, 208), (102, 232), (90, 250), (78, 240), (70, 220)], 8)
G.fill(barba, CAPA_D); G.pelo(barba, 90, lambda p: 92, (5, 10), op=.65, w=.45); G.pelo(barba, 30, lambda p: 92, (4, 8), op=.5, w=.35, cor=CAPA_L)
G.contorno(barba, 1.0)
cabeca = forma([(36, 150), (42, 126), (58, 110), (84, 104), (106, 116), (114, 140), (110, 170), (98, 196), (82, 214),
                (62, 222), (46, 220), (36, 206), (32, 184)])
shh = luz(cabeca, (-.3, -.8))
G.fill(cabeca, CAPA)
G.hachura(cabeca, -35, 1.9, shh, .45, op=.5)
G.pontilhado(cabeca, 220, lambda p: shh(p) ** 1.3)
for _ in range(110):
    x0, x1, y0, y1 = caixa(cabeca)
    p = (random.uniform(x0, x1), random.uniform(y0, y1))
    if not dentro(p, cabeca) or p[1] > 196: continue
    r = random.uniform(1.4, 2.6); a0 = random.uniform(0, 6.28)
    pts = [(p[0] + r * (1 - k / 14) * math.cos(a0 + k * .5), p[1] + r * (1 - k / 14) * math.sin(a0 + k * .5)) for k in range(12)]
    G.traco(pts, .4, CAPA_L if shh(p) < .45 else INK, .6)
# focinho mais liso e escuro
focinho = forma([(36, 196), (44, 188), (60, 192), (66, 208), (60, 220), (46, 221), (36, 210)], 8)
G.fill(focinho, "#3a2617"); G.hachura(focinho, 20, 1.4, lambda p: 1, .5, op=.4); G.contorno(focinho, .8, INK, .8)
G.add(f'<ellipse cx="43" cy="204" rx="2.4" ry="1.6" fill="{INK}" transform="rotate(30 43 204)"/>')
G.curva([(50, 216), (58, 218), (64, 214)], .7, INK, .8)
G.contorno(cabeca, 1.4)
# chifre: curto, curvo para cima e para dentro
chifre = forma([(70, 118), (72, 104), (80, 92), (92, 86), (98, 88), (90, 94), (84, 104), (82, 118)], 8)
G.fill(chifre, CHIFRE); G.hachura(chifre, 60, 1.2, lambda p: (p[0] - 70) / 30, .3, op=.5, cor=PAPER, w=.3); G.contorno(chifre, 1.0)
# olho com brilho
G.add(f'<ellipse cx="62" cy="148" rx="3.4" ry="2.6" fill="{INK}"/><circle cx="61" cy="147" r=".9" fill="{PAPER}"/>')
G.curva([(55, 143), (62, 140), (69, 144)], .7, INK, .8)
# orelha
orelha = forma([(88, 124), (100, 118), (106, 126), (96, 132)], 6)
G.fill(orelha, CAPA_D); G.contorno(orelha, .8)

G.salvar(OUT)
