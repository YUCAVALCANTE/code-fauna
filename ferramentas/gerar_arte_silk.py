#!/usr/bin/env python3
"""Gera img/jogos/arte/silk-web-teia.svg: a aranha Silk no centro de uma teia furta-cor, nas cores de
Loom (lavanda, turquesa, pêssego e sálvia), com gotas de orvalho e quarteirões isométricos ao pé.
A Silk é a mesma do jogo (silk-web, js/jogo.js) e balança no fio; a teia cintila devagar.
Desenho original, feito por código para ser reproduzível.
Uso: python3 ferramentas/gerar_arte_silk.py [saida.svg]"""
import math, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img/jogos/arte/silk-web-teia.svg"
random.seed(2026)
W, H = 400, 420
CX, CY, R = 214, 180, 178
CORES = ["#C9B8F2", "#8FD3D6", "#BFE0A6", "#F5C48F", "#F2A7C3", "#F3E39A"]  # lilás, turquesa, sálvia, pêssego, rosa, ouro: as cores de Loom acesas no escuro

def cor(ang):
    """Cor furta-cor pelo ângulo: passa por todas as cores de Loom numa volta."""
    t = (ang / (2 * math.pi)) % 1 * len(CORES)
    i = int(t); f = t - i
    a, b = CORES[i % len(CORES)], CORES[(i + 1) % len(CORES)]
    mix = lambda x, y: round(int(x, 16) * (1 - f) + int(y, 16) * f)
    return "#" + "".join(f"{mix(a[k:k+2], b[k:k+2]):02x}" for k in (1, 3, 5))

N = 28
angs = [i * 2 * math.pi / N + random.uniform(-.06, .06) for i in range(N)]
raios = [R * random.uniform(.9, 1.05) for _ in range(N)]
pt = lambda a, r: (CX + r * math.cos(a), CY + r * math.sin(a))

partes = []
# raios da teia
for a, r in zip(angs, raios):
    x, y = pt(a, r)
    partes.append(f'<path d="M{CX} {CY}L{x:.1f} {y:.1f}" stroke="{cor(a)}" stroke-width=".9" opacity=".8"/>')
# espiral: anéis que cedem um pouco entre os raios (curva para dentro)
aneis = []
PASSO = 6.6
for k in range(1, 26):
    rr = 12 + k * PASSO
    seg = []
    for i in range(N):
        a1, a2 = angs[i], angs[(i + 1) % N] + (2 * math.pi if i == N - 1 else 0)
        r1 = min(rr, raios[i] - 4); r2 = min(rr, raios[(i + 1) % N] - 4)
        x1, y1 = pt(a1, r1); x2, y2 = pt(a2, r2)
        am = (a1 + a2) / 2; xm, ym = pt(am, (r1 + r2) / 2 * .965)
        seg.append(f'<path d="M{x1:.1f} {y1:.1f}Q{xm:.1f} {ym:.1f} {x2:.1f} {y2:.1f}" stroke="{cor(am + math.sin(k * .7) * .5)}"/>')
    aneis.append(f'<g class="anel" style="animation-delay:{-k * .3:.2f}s" stroke-width="{1.15 - k * .02:.2f}" fill="none">{"".join(seg)}</g>')
# gotas de orvalho em alguns cruzamentos
gotas = []
for _ in range(22):
    i = random.randrange(N); k = random.randint(5, 25)
    x, y = pt(angs[i], min(12 + k * PASSO, raios[i] - 4))
    rg = random.uniform(1.2, 2.4)
    gotas.append(f'<circle class="gota" style="animation-delay:{-random.uniform(0, 4):.1f}s" cx="{x:.1f}" cy="{y:.1f}" r="{rg:.1f}" fill="#fff" stroke="{cor(angs[i])}" stroke-width=".8"/>')

# quarteirões isométricos de Loom ao pé da teia
def bloco(x, y, w, h, topo, esq, dir_):
    a = w * .5
    return (f'<path d="M{x} {y}l{a} {-a/2}l{a} {a/2}l{-a} {a/2}Z" fill="{topo}"/>'
            f'<path d="M{x} {y}v{h}l{a} {a/2}v{-h}Z" fill="{esq}"/>'
            f'<path d="M{x+a} {y+a/2}v{h}l{a} {-a/2}v{-h}Z" fill="{dir_}"/>')
cidade = "".join([
    bloco(150, 360, 40, 26, "#D9E6D2", "#A3B899", "#7E9670"),
    bloco(196, 344, 44, 46, "#F3D6C0", "#E6AC83", "#B98260"),
    bloco(246, 362, 38, 22, "#CFE4E6", "#83B6BA", "#5E9599"),
    bloco(286, 352, 36, 34, "#E3DCF0", "#B9ADD7", "#8F84B0"),
])

# Corpo da Silk (mesmo desenho do jogo, js/jogo.js, sem as classes de animação)
SILK = """<path d="M32 0v18" stroke="#B9ADD7" stroke-width="1.6"/><g><g stroke="#4A3B6B" stroke-width="3.2" stroke-linecap="round" fill="none"><g><path d="M24 33q-9-9-15-4"/><path d="M23 37q-11-3-16 4"/><path d="M24 41q-10 3-13 11"/><path d="M26 44q-6 7-6 14"/></g><g><path d="M40 33q9-9 15-4"/><path d="M41 37q11-3 16 4"/><path d="M40 41q10 3 13 11"/><path d="M38 44q6 7 6 14"/></g></g><ellipse cx="32" cy="45" rx="12.5" ry="11.5" fill="#7E68AE"/><g stroke="#B9ADD7" stroke-width="1.1" opacity=".8" fill="none"><path d="M32 36.5v17M25 40.5l14 9M39 40.5l-14 9"/><circle cx="32" cy="45" r="4.2"/></g><g><circle cx="32" cy="27" r="12" fill="#63508D"/><ellipse cx="28" cy="21.5" rx="4.5" ry="2.6" fill="#fff" opacity=".18"/><circle cx="23.6" cy="31.5" r="2.4" fill="#E6AC83" opacity=".9"/><circle cx="40.4" cy="31.5" r="2.4" fill="#E6AC83" opacity=".9"/><circle cx="27.6" cy="26.5" r="4.2" fill="#fff"/><circle cx="36.4" cy="26.5" r="4.2" fill="#fff"/><circle cx="28.200000000000003" cy="27.3" r="2.2" fill="#2B2238"/><circle cx="37" cy="27.3" r="2.2" fill="#2B2238"/><circle cx="29" cy="26.2" r=".85" fill="#fff"/><circle cx="37.8" cy="26.2" r=".85" fill="#fff"/><path d="M28.8 31.6q3.2 3.4 6.4 0" fill="none" stroke="#F2EDE6" stroke-width="1.8" stroke-linecap="round"/></g></g>"""
silk = SILK
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>
.anel{{animation:cintila 6s ease-in-out infinite}}
.gota{{animation:brilho 4s ease-in-out infinite}}
.silk{{transform-origin:{CX}px 0;animation:balanco 5s ease-in-out infinite}}
@keyframes cintila{{0%,100%{{opacity:.6}}50%{{opacity:1}}}}
@keyframes brilho{{0%,100%{{opacity:.5}}50%{{opacity:1}}}}
@keyframes balanco{{0%,100%{{transform:rotate(-2.5deg)}}50%{{transform:rotate(2.5deg)}}}}
@media (prefers-reduced-motion:reduce){{.anel,.gota,.silk{{animation:none}}}}
</style>
<defs><radialGradient id="luz"><stop offset="0" stop-color="#fff8ea" stop-opacity=".95"/><stop offset=".45" stop-color="#f3e3c4" stop-opacity=".35"/><stop offset="1" stop-color="#f3e3c4" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#9c86d8" stop-opacity=".35"/><stop offset="1" stop-color="#9c86d8" stop-opacity="0"/></radialGradient></defs>
<circle cx="{CX}" cy="{CY}" r="{R * 1.1:.0f}" fill="url(#halo)"/>
<circle cx="{CX}" cy="{CY}" r="{R * .42:.0f}" fill="url(#luz)"/>
<g stroke-linecap="round">{"".join(partes)}{"".join(aneis)}</g>
{"".join(gotas)}
<g>{cidade}</g>
<g class="silk"><path d="M{CX} 0V{CY - 34}" stroke="#E9E1FA" stroke-width="1.2" opacity=".8"/><g transform="translate({CX - 44} {CY - 52}) scale(1.375)">{silk}</g></g>
</svg>
'''
open(OUT, "w").write(svg)
print(OUT, len(svg), "bytes")
