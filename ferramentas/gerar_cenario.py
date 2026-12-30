#!/usr/bin/env python3
"""Nuvens, árvores e construções do planeta das trilhas (img/planeta/cenario/), em gravura, como os bichos.

Nuvem e copa nascem do mesmo jeito: massas grandes que brotam tufos cada vez menores, luz do alto à esquerda.
A sombra vira traço: linhas de buril que acompanham o volume e engrossam onde é escuro. No fim entra a borda de
papel dos recortes. Nada aqui é feito de bolas lisas.

Uso: python3 ferramentas/gerar_cenario.py [peça ...]        Depende de: pip install numpy scipy pillow
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

SAIDA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "img", "planeta", "cenario")
X = 3                                      # superamostragem
PAPEL = np.array((255, 250, 240), float)
# cores: tinta do traço, sombra, meio, luz
CEU = ((44, 70, 98), (158, 187, 208), (226, 234, 234), (255, 253, 246))
OUTONO = ((92, 32, 14), (178, 66, 24), (226, 116, 34), (252, 190, 84))
BRASA = ((78, 24, 20), (146, 42, 30), (204, 78, 40), (244, 150, 74))
SELVA = ((8, 58, 50), (18, 104, 84), (52, 160, 114), (178, 232, 150))
PINHO = ((10, 48, 38), (22, 88, 62), (46, 128, 80), (142, 196, 116))
BARRO = ((82, 30, 14), (150, 66, 30), (202, 106, 56), (246, 176, 112))
NOITE = ((34, 24, 84), (74, 60, 158), (124, 108, 208), (206, 196, 246))
NEVE = ((74, 66, 140), (170, 168, 220), (226, 224, 246), (255, 253, 250))
CIDADE = ((42, 26, 72), (88, 66, 132), (138, 112, 178), (204, 180, 222))
ACO = ((62, 34, 66), (150, 118, 146), (212, 190, 204), (255, 248, 244))
PEDRA = ((62, 66, 74), (150, 146, 134), (214, 204, 180), (255, 248, 230))
OURO = ((104, 58, 10), (190, 122, 26), (238, 184, 60), (255, 232, 150))
ACACIA = ((58, 60, 18), (110, 116, 36), (158, 164, 58), (222, 218, 122))
MADEIRA = ((52, 30, 18), (104, 66, 42), (150, 104, 68), (206, 162, 116))
# massas: (x, altura do centro, raio); galhos: (x0, y0, x1, y1, grossura0, grossura1); tudo em frações da largura
PECAS = {
    "nuvem-1": dict(w=640, h=340, cor=CEU, base=.80, massas=[(.20, .05, .09), (.33, .12, .12), (.47, .21, .135), (.60, .13, .125), (.74, .07, .10), (.86, .03, .06)]),
    "nuvem-2": dict(w=640, h=340, cor=CEU, base=.80, massas=[(.13, .03, .055), (.25, .06, .08), (.40, .08, .095), (.57, .13, .12), (.69, .20, .11), (.81, .08, .095)]),
    "nuvem-3": dict(w=640, h=340, cor=CEU, base=.80, massas=[(.12, .02, .045), (.24, .045, .065), (.38, .06, .075), (.52, .05, .07), (.67, .075, .085), (.80, .045, .065), (.90, .02, .04)]),
    "nuvem-4": dict(w=640, h=340, cor=CEU, base=.80, massas=[(.24, .06, .085), (.37, .18, .12), (.50, .10, .11), (.63, .055, .08), (.77, .04, .06), (.87, .02, .04)]),
    "outono-1": dict(w=330, h=440, cor=OUTONO, massas=[(.30, .66, .15), (.50, .62, .17), (.70, .68, .15), (.40, .88, .17), (.62, .90, .16), (.52, 1.06, .12)],
                     galhos=[(.50, .0, .49, .40, .055, .038), (.49, .34, .30, .62, .030, .015), (.49, .38, .70, .66, .028, .014), (.49, .4, .52, .8, .032, .015)]),
    "outono-2": dict(w=300, h=430, cor=BRASA, massas=[(.34, .58, .13), (.60, .60, .16), (.46, .74, .17), (.62, .84, .14), (.45, .97, .14), (.52, 1.12, .09)],
                     galhos=[(.52, .0, .50, .36, .050, .034), (.50, .30, .34, .56, .026, .013), (.50, .32, .64, .58, .026, .013), (.5, .36, .48, .7, .03, .015)]),
    "selva-1": dict(w=390, h=450, cor=SELVA, massas=[(.19, .70, .11), (.35, .78, .13), (.53, .86, .15), (.70, .77, .13), (.82, .69, .09), (.50, .70, .11)],
                    galhos=[(.51, .0, .50, .52, .060, .034), (.44, .0, .50, .16, .018, .03), (.59, .0, .51, .16, .018, .03), (.50, .46, .22, .70, .026, .012), (.50, .48, .80, .70, .026, .012), (.5, .5, .52, .8, .028, .014)]),
    "selva-2": dict(w=300, h=420, cor=SELVA, massas=[(.36, .74, .13), (.64, .80, .14), (.48, .98, .15), (.58, 1.14, .11), (.32, .92, .09)],
                    galhos=[(.47, .0, .50, .56, .050, .032), (.40, .0, .48, .13, .016, .028), (.55, .0, .48, .13, .016, .028), (.50, .5, .34, .74, .022, .012), (.50, .52, .66, .78, .022, .012), (.5, .55, .5, .95, .024, .012)]),
    "pinheiro-1": dict(w=260, h=420, cor=PINHO, achata=.95, galhos=[(.50, .0, .50, 1.1, .045, .012)],
                       massas=[(.24, .27, .11), (.50, .27, .16), (.76, .28, .11), (.34, .52, .12), (.60, .51, .15), (.42, .70, .12), (.64, .71, .10), (.50, .88, .12), (.47, 1.04, .09), (.52, 1.17, .07), (.50, 1.29, .05), (.50, 1.39, .035)]),
    "pinheiro-2": dict(w=230, h=430, cor=PINHO, achata=.95, galhos=[(.50, .0, .50, 1.2, .045, .012)],
                       massas=[(.30, .25, .14), (.64, .28, .16), (.42, .52, .15), (.62, .68, .13), (.43, .84, .13), (.56, 1.0, .11), (.47, 1.16, .09), (.52, 1.31, .07), (.49, 1.44, .05), (.50, 1.55, .035)]),
    "cupim-1": dict(w=260, h=380, cor=BARRO, corta=1, massas=[(.30, .06, .16), (.52, .05, .19), (.74, .05, .14), (.34, .26, .13), (.55, .28, .15), (.72, .22, .10), (.36, .44, .09), (.55, .50, .12), (.37, .58, .06), (.54, .70, .095), (.55, .88, .07), (.53, 1.02, .05), (.54, 1.13, .03)]),
    "cupim-2": dict(w=300, h=300, cor=BARRO, corta=1, massas=[(.22, .04, .13), (.45, .05, .18), (.66, .05, .15), (.28, .20, .10), (.48, .24, .12), (.70, .27, .13), (.29, .34, .07), (.47, .39, .08), (.71, .46, .10), (.72, .62, .075), (.70, .76, .05), (.71, .86, .03)]),
    "acacia-1": dict(w=440, h=320, cor=ACACIA, achata=.42, massas=[(.18, .46, .10), (.34, .50, .12), (.52, .53, .13), (.70, .49, .12), (.85, .45, .08), (.44, .59, .10), (.62, .58, .09)],
                     galhos=[(.50, .0, .48, .20, .028, .022), (.48, .18, .24, .44, .018, .009), (.48, .18, .42, .48, .016, .009), (.48, .19, .62, .46, .018, .009), (.55, .33, .78, .44, .012, .007)]),
    "acacia-2": dict(w=420, h=330, cor=ACACIA, achata=.42, massas=[(.22, .42, .10), (.36, .44, .11), (.60, .57, .13), (.76, .55, .11), (.88, .52, .07), (.50, .55, .08)],
                     galhos=[(.46, .0, .50, .24, .028, .021), (.49, .20, .28, .40, .017, .009), (.50, .23, .60, .52, .018, .010), (.55, .37, .78, .52, .013, .007)]),
}


def ruido(rs, forma, escala, oitavas=4):
    """ruído suave somado em oitavas, de -1 a 1"""
    s = np.zeros(forma); peso = 1.0; total = 0.0
    yy, xx = np.mgrid[0:forma[0], 0:forma[1]]
    for _ in range(oitavas):
        g = rs.standard_normal((int(forma[0] / escala) + 4, int(forma[1] / escala) + 4))
        s += peso * nd.map_coordinates(g, [yy / escala + 1, xx / escala + 1], order=3, mode="reflect"); total += peso
        escala = max(2, escala / 2); peso *= .5
    return s / total


def risca(z, luz, escuro, desvio, xx, yy, passo):
    """linhas de buril que sobem e descem com o volume; onde é bem escuro, cruzam"""
    f = (yy - z * .20 + xx * .10 + desvio) / passo; g = (yy * .55 - xx * .84 + z * .12) / passo
    a = np.abs(f - np.round(f)) * 2 < np.clip(escuro * 1.05 - .24, 0, .62)
    return a | (np.abs(g - np.round(g)) * 2 < np.clip(escuro - .62, 0, .4))


def pinta(cores, escuro):
    tinta, sombra, meio, luz = (np.array(c, float) for c in cores); e = np.clip(escuro * 1.2 - .06, 0, 1)[..., None]
    return np.where(e < .5, luz + (meio - luz) * e * 2, meio + (sombra - meio) * (e * 2 - 1))


def peca(nome):
    p = PECAS[nome]; rs = np.random.RandomState(sum(map(ord, nome)) * 7); L, A = p["w"], p["h"]; W, H = L * X, A * X
    ceu = p["cor"] is CEU; chao = H * p.get("base", .97); achata = p.get("achata", 1)
    tufos = [(x * W, chao - y * W, r * W, 0) for x, y, r in p["massas"]]
    if ceu:                                 # recheio: a base da nuvem não abre buracos
        x0, x1 = p["massas"][0][0], p["massas"][-1][0]; tufos += [(x * W, chao - .02 * W, .05 * W, 1) for x in np.linspace(x0, x1, 14)]
    for nivel, (qt, enc) in enumerate(((11, .50), (9, .46), (5, .45)) if ceu else ((12, .50), (9, .48), (6, .5)), 1):
        for x, y, r, _ in [t for t in tufos if t[3] == nivel - 1]:
            for _ in range(qt):
                a = rs.uniform(-2.95, -.19) if ceu else rs.uniform(-3.6, .45); q = r * enc * rs.uniform(.55, 1.25); d = r * rs.uniform(.62, .98)
                tufos.append((x + np.cos(a) * d * 1.05, y + np.sin(a) * d * achata, q, nivel))
    yy, xx = np.mgrid[0:H, 0:W].astype(float); esc = 70 if ceu else 26
    wx, wy = ruido(rs, (H, W), esc * X / 3) * (9 if ceu else 7) * X, ruido(rs, (H, W), esc * X / 3) * (7 if ceu else 6) * X
    alt = np.full((H, W), -1.0)
    for x, y, r, k in tufos:                # cada tufo é uma calota torta; a mais alta aparece
        a0, a1, b0, b1 = (int(max(0, v)) for v in (x - r * 1.4 - 60, x + r * 1.4 + 60, y - r * 1.4 - 60, y + r * 1.4 + 60)); f = (slice(b0, b1), slice(a0, a1))
        d2 = ((xx[f] + wx[f] - x) / 1.08) ** 2 + ((yy[f] + wy[f] - y) / achata) ** 2
        alt[f] = np.maximum(alt[f], np.where(d2 < r * r, np.sqrt(np.maximum(0, r * r - d2)) + k * .16 * r + 1, -1))
    copa = alt > 0
    if ceu:                                 # base quase reta, desfiada em fiapos
        fiapo = nd.gaussian_filter1d(nd.gaussian_filter1d(rs.standard_normal((H, W)), 30 * X, axis=1), 1.6 * X, axis=0); fiapo /= fiapo.std()
        copa &= yy < chao + 5 * X * np.sin(xx / W * 9 + len(tufos)) + fiapo * 5 * X
    if p.get("corta"): copa &= yy < chao
    copa = nd.gaussian_filter(copa.astype(float), 1.5 * X) > .5
    rot, q = nd.label(copa); tam = nd.sum(copa, rot, range(1, q + 1)); copa = nd.binary_fill_holes(np.isin(rot, [i + 1 for i, t in enumerate(tam) if t > 60 * X * X]))
    z = nd.gaussian_filter(np.where(copa, np.maximum(alt, 0), 0), (1.3 if ceu else .9) * X); gy, gx = np.gradient(z)
    luz = np.clip((gx * .50 + gy * .68 + .55) / np.sqrt(gx * gx + gy * gy + 1), 0, 1)
    vale = np.clip((nd.gaussian_filter(z, 9 * X) - z) / (9 * X), 0, 1)
    ys = np.where(copa.any(1))[0]; topo, pe = ys[0], ys[-1]
    fundo = np.clip((yy - (chao - H * .42)) / (H * .42), 0, 1) if ceu else np.clip((yy - topo) / (pe - topo), 0, 1)
    escuro = nd.gaussian_filter(np.clip((1 - luz) * .72 + fundo ** 1.6 * .42 + vale * .55 - .20, 0, 1), .8 * X)
    gume = np.hypot(*np.gradient(nd.gaussian_filter(np.maximum(alt, 0), .5 * X)))
    cor = pinta(p["cor"], escuro); ink = risca(z, luz, escuro, wy * .3, xx, yy, (5 if ceu else 4.2) * X) | ((gume > 3.1) & (luz < .62)); tinta = np.array(p["cor"][0], float)
    cor = np.where((ink & copa)[..., None], tinta * .86 + cor * .14, cor); corpo = copa.copy()
    if p.get("galhos"):                     # tronco e galhos passam por trás da copa
        zt = np.zeros((H, W)); g = p["galhos"]; tx = ruido(rs, (H, W), 40 * X) * 5 * X
        for x0, y0, x1, y1, w0, w1 in g:
            ax, ay, bx, by = x0 * W, chao - y0 * W, x1 * W, chao - y1 * W; t = np.clip(((xx + tx - ax) * (bx - ax) + (yy - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            w = (w0 + (w1 - w0) * t) * W * (1 + .55 * np.exp(-t * 9) * (y0 == 0 and w0 > .02)); d = np.hypot(xx + tx - ax - (bx - ax) * t, yy - ay - (by - ay) * t)
            zt = np.maximum(zt, np.sqrt(np.maximum(0, w * w - d * d)))
        pau = (zt > 0) & ~copa & (yy < chao); gy, gx = np.gradient(nd.gaussian_filter(zt, X)); lz = np.clip((gx * .7 + gy * .3 + .6) / np.sqrt(gx * gx + gy * gy + 1), 0, 1)
        sombra = nd.gaussian_filter(copa.astype(float), 9 * X); ep = np.clip((1 - lz) * .95 + sombra * .7 - .1, 0, 1); cp = pinta(MADEIRA, ep)
        casca = np.abs(((xx + tx * 2) / (3.4 * X)) % 1 - .5) * 2 < np.clip(ep - .12, 0, .55); cp = np.where((casca | (pau & ~nd.binary_erosion(pau, iterations=X)))[..., None], np.array(MADEIRA[0], float), cp)
        cor = np.where(pau[..., None], cp, cor); corpo |= pau
    borda = (copa & ~nd.binary_erosion(copa, iterations=X)); cor = np.where(borda[..., None], tinta, cor)
    rot, q = nd.label(corpo); tam = nd.sum(corpo, rot, range(1, q + 1)); solto = np.isin(rot, [i + 1 for i, t in enumerate(tam) if t < tam.max() * .02]); corpo &= ~solto
    papel = nd.distance_transform_edt(~corpo) < (5.5 if ceu else 4.5) * X
    im = np.dstack([np.where(corpo[..., None], cor, PAPEL), papel * 255.0]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(im, "RGBA").resize((L, A), Image.LANCZOS); im = im.crop(im.getchannel("A").getbbox())
    im.save(os.path.join(SAIDA, nome + ".webp"), quality=84, method=6); return nome, im.size


def recorta(cv, L, A, nome):
    """desenho em cv (RGBA, fundo vazio) ganha a borda de papel e vai para o arquivo"""
    a = np.array(cv, float); cheio = a[..., 3:] / 255; papel = nd.distance_transform_edt(a[..., 3] < 128) < 4.5 * X
    im = Image.fromarray(np.dstack([a[..., :3] * cheio + PAPEL * (1 - cheio), papel * 255.0]).clip(0, 255).astype(np.uint8), "RGBA").resize((L, A), Image.LANCZOS)
    im = im.crop(im.getchannel("A").getbbox()); im.save(os.path.join(SAIDA, nome + ".webp"), quality=84, method=6); return nome, im.size


def curva(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2 = (np.array(p, float) for p in (p0, p1, p2)); return p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t


def palmeira(nome):
    """coqueiro: estipe curvo com anéis e folhas de folíolos soltos, as de trás mais escuras"""
    n = int(nome[-1]); rs = np.random.RandomState(n * 11); L, A = 380, 430; W, H = L * X, A * X; cv = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(cv)
    tinta, sombra, meio, luz = SELVA[0], (24, 98, 66), (58, 146, 78), (168, 210, 106); pend = (.13, -.15)[n - 1]
    topo = np.array((W * (.5 + pend * .5), H * .36)); eixo = curva((W * (.5 - pend * .5), H * .975), (W * (.5 - pend * .75), H * .66), topo, 60)
    def folha(ang, comp, queda, cores):
        fim = topo + np.array((np.cos(ang), np.sin(ang))) * comp + (0, queda); mei = topo + np.array((np.cos(ang), np.sin(ang))) * comp * .55 - (0, comp * .24)
        c = curva(topo, mei, fim, 46); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
        for lado in (1, -1):
            for k in range(3, 46):
                t = k / 45; q = comp * (.34 * np.sin(np.pi * min(1, t * .86 + .12)) + .03) * rs.uniform(.86, 1.1); nx = np.array((-tg[k][1], tg[k][0])) * lado
                v = tg[k] * .72 + nx * .8 + (0, .34); v /= np.linalg.norm(v); a, b = c[k], c[k] + v * q; g = np.array((-v[1], v[0])) * (2.5 * X * (1 - t * .45)); m = a + (b - a) * .45
                cor = cores[1] if (lado * tg[k][0] > 0) else cores[0]
                d.polygon([tuple(a), tuple(m + g), tuple(b), tuple(m - g)], fill=cor + (255,), outline=tinta + (255,)); d.line([tuple(a), tuple(b)], fill=tinta + (255,), width=max(1, X // 3))
        d.line([tuple(q) for q in c], fill=tinta + (255,), width=int(1.9 * X)); d.line([tuple(q - (0, .5 * X)) for q in c], fill=luz + (255,), width=int(.8 * X))
    R = W * .40
    for a in (-2.75, -2.2, -1.62, -1.0, -.42): folha(a + rs.uniform(-.1, .1), R * rs.uniform(.78, .92), R * .16, (sombra, meio))
    for k, q in enumerate(eixo[:-1]):
        t = k / 59; w = W * (.030 - .012 * t + .018 * np.exp(-t * 14)); u = eixo[k + 1]
        d.polygon([(q[0] - w, q[1]), (q[0] + w, q[1]), (u[0] + w, u[1] - 2), (u[0] - w, u[1] - 2)], fill=MADEIRA[2] + (255,)); d.rectangle([q[0] + w * .25, u[1] - 2, q[0] + w, q[1]], fill=MADEIRA[1] + (255,)); d.rectangle([q[0] - w, u[1] - 2, q[0] - w * .55, q[1]], fill=MADEIRA[3] + (255,))
        for s in (-1, 1): d.line([(q[0] + s * w, q[1]), (u[0] + s * w, u[1])], fill=MADEIRA[0] + (255,), width=int(1.1 * X))
        if k and k % 3 == 0: d.arc([q[0] - w, q[1] - w * .5, q[0] + w, q[1] + w * .5], 0, 180, fill=MADEIRA[0] + (255,), width=int(.8 * X))
    for a in (3.02, .12, 3.5, -.42 + .05, -2.25, -.95): folha(a + rs.uniform(-.1, .1), R * rs.uniform(.86, 1.02), R * (.42 if np.sin(a) > -.2 else .2), (meio, luz))
    for x, y in ((-.028, .02), (.024, .03), (-.002, .045)):
        c = topo + (x * W, y * W); e = W * .021; d.ellipse([c[0] - e * .9, c[1] - e, c[0] + e * .9, c[1] + e * 1.15], fill=(134, 82, 40, 255), outline=MADEIRA[0] + (255,), width=X); d.arc([c[0] - e * .5, c[1] - e * .6, c[0] + e * .5, c[1] + e * .7], 170, 260, fill=(214, 160, 100, 255), width=X)
    return recorta(cv, L, A, nome)


def estufa(nome):
    """estufa de ferro e vidro: nave alta no meio, duas alas, plantas por dentro"""
    rs = np.random.RandomState(5); L, A = 460, 320; W, H = L * X, A * X; ferro, chao = (20, 74, 62), H * .95
    def forma(x0, x1, parede, alto, arco):
        pts = [(x0, chao), (x0, parede)]; m = (x0 + x1) / 2
        pts += [tuple(q) for q in curva((x0, parede), (x0 + (m - x0) * arco, alto + (parede - alto) * .12), (m, alto), 24)] + [tuple(q) for q in curva((m, alto), (x1 - (x1 - m) * arco, alto + (parede - alto) * .12), (x1, parede), 24)]
        return pts + [(x1, chao)]
    cv = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(cv); yy, xx = np.mgrid[0:H, 0:W]
    for x0, x1, parede, alto, arco, nv in ((W * .03, W * .40, H * .60, H * .40, .5, 7), (W * .60, W * .97, H * .60, H * .40, .5, 7), (W * .29, W * .71, H * .46, H * .13, .42, 8)):
        f = forma(x0, x1, parede, alto, arco); mk = Image.new("L", (W, H)); ImageDraw.Draw(mk).polygon(f, fill=255); m = np.array(mk) > 0
        g = np.clip((yy - alto) / (chao - alto), 0, 1)[..., None]; vidro = np.array((236, 251, 240)) + (np.array((150, 208, 190)) - np.array((236, 251, 240))) * g
        verde = Image.new("RGBA", (W, H)); dv = ImageDraw.Draw(verde)          # plantas atrás do vidro
        for x in np.linspace(x0 + W * .03, x1 - W * .03, 9 if nv == 7 else 11):
            hp = (chao - parede) * rs.uniform(.55, 1.25)
            for k in range(9):
                a = -np.pi / 2 + (k - 4) * .27 + rs.uniform(-.08, .08); c = curva((x, chao), (x + np.cos(a) * hp * .5, chao + np.sin(a) * hp * .9), (x + np.cos(a) * hp * .95, chao + np.sin(a) * hp * .8), 14); n = np.array((-(c[-1] - c[0])[1], (c[-1] - c[0])[0])); n /= np.linalg.norm(n); larg = np.sin(np.linspace(0, np.pi, 14))[:, None] * n * hp * .06
                dv.polygon([tuple(q) for q in np.vstack([c + larg, (c - larg)[::-1]])], fill=((44, 132, 84), (86, 168, 92), (24, 98, 72))[(k + int(x)) % 3] + (255,), outline=(16, 76, 56, 255))
        pv = np.array(verde, float); al = pv[..., 3:] / 255 * .82; vidro = vidro * (1 - al) + pv[..., :3] * al
        brilho = (np.abs(((xx + yy * .55) / (W * .19)) % 1 - .5) < .07)[..., None]; vidro = np.where(brilho, vidro * .55 + 255 * .45, vidro)
        cv.paste(Image.fromarray(vidro.clip(0, 255).astype(np.uint8), "RGB"), (0, 0), mk); d = ImageDraw.Draw(cv); fer = Image.new("RGBA", (W, H)); df = ImageDraw.Draw(fer); mei = (x0 + x1) / 2
        for k in range(1, nv):                                                  # montantes sobem retos e seguem a curva até a cumeeira
            x = x0 + (x1 - x0) * k / nv; q = abs(x - mei) / (mei - x0); df.line([(x, chao), (x, parede)], fill=ferro + (255,), width=int(1.5 * X))
            c = curva((x, parede), (mei + (x - mei) * (1 - (1 - arco) * .35), alto + (parede - alto) * .2), (mei, alto), 24); df.line([tuple(z) for z in c], fill=ferro + (255,), width=int(1.5 * X))
        for y in (parede + (chao - parede) * .5, alto + (parede - alto) * .55): df.line([(x0, y), (x1, y)], fill=ferro + (255,), width=int(1.2 * X))
        cv.paste(fer, (0, 0), Image.fromarray((np.array(fer)[..., 3] * m).astype(np.uint8))); d.line(f, fill=ferro + (255,), width=int(3 * X), joint="curve"); d.line([(x0, parede), (x1, parede)], fill=ferro + (255,), width=int(3 * X))
        tj = [(x0 - X * 2, chao - H * .075), (x1 + X * 2, chao)]; d.rectangle(tj, fill=(190, 108, 74, 255), outline=(92, 40, 24, 255), width=int(1.3 * X))
        for l in range(2):
            y = chao - H * .0375 * l
            d.line([(x0, y - H * .0375), (x1, y - H * .0375)], fill=(92, 40, 24, 255), width=X)
            for x in np.arange(x0 + (l * W * .011), x1, W * .022): d.line([(x, y), (x, y - H * .0375)], fill=(92, 40, 24, 255), width=X)
        d.line([(mei, alto), (mei, alto - H * .055)], fill=ferro + (255,), width=int(2 * X)); e = W * .007; d.polygon([(mei, alto - H * .085), (mei + e, alto - H * .055), (mei, alto - H * .03), (mei - e, alto - H * .055)], fill=(232, 196, 106, 255), outline=ferro + (255,))
    px, pw, ph = W * .5, W * .042, H * .30; d.rectangle([px - pw, chao - ph, px + pw, chao], fill=(226, 246, 234, 255), outline=ferro + (255,), width=int(2.4 * X)); d.pieslice([px - pw, chao - ph - pw, px + pw, chao - ph + pw], 180, 360, fill=(226, 246, 234, 255), outline=ferro + (255,), width=int(2.4 * X))
    d.line([(px, chao), (px, chao - ph)], fill=ferro + (255,), width=int(1.6 * X)); d.rectangle([px - pw, chao - ph * .35, px + pw, chao], fill=ferro + (255,)); return recorta(cv, L, A, nome)


# ---------- peças de linha reta: cada face recebe cor e hachura conforme a sombra ----------
class Prancha:
    def __init__(self, L, A):
        self.L, self.A, self.W, self.H = L, A, L * X, A * X; self.cv = Image.new("RGBA", (self.W, self.H)); self.yy, self.xx = np.mgrid[0:self.H, 0:self.W].astype(float)

    def face(self, pts, cores, e0, e1, dir_="x", ang=.9, passo=3.6, fio=1.5):
        """polígono (em frações da largura e da altura); e0 e e1: sombra de uma ponta à outra"""
        q = [(x * self.W, y * self.H) for x, y in pts]; mk = Image.new("L", (self.W, self.H)); ImageDraw.Draw(mk).polygon(q, fill=255)
        xs, ys = [a for a, _ in q], [b for _, b in q]; g = (self.xx - min(xs)) / max(1, max(xs) - min(xs)) if dir_ == "x" else (self.yy - min(ys)) / max(1, max(ys) - min(ys)) if dir_ == "y" else np.abs((self.xx - min(xs)) / max(1, max(xs) - min(xs)) - .36) * 1.55
        self.tom(np.array(mk) > 0, cores, e0 + (e1 - e0) * np.clip(g, 0, 1), ang, passo)
        if fio: ImageDraw.Draw(self.cv).line(q + [q[0], q[1]], fill=cores[0] + (255,), width=int(fio * X), joint="curve")

    def tom(self, m, cores, e, ang=.9, passo=3.6, fase=None):
        f = (self.yy * np.cos(ang) + self.xx * np.sin(ang)) / (passo * X) if fase is None else fase; ink = np.abs(f - np.round(f)) * 2 < np.clip(e * .95 - .22, 0, .6)
        c = np.where(ink[..., None], np.array(cores[0], float), pinta(cores, e)).clip(0, 255).astype(np.uint8); self.cv.paste(Image.fromarray(c, "RGB"), (0, 0), Image.fromarray((m * 255).astype(np.uint8)))

    def linha(self, pts, cor, g): ImageDraw.Draw(self.cv).line([(x * self.W, y * self.H) for x, y in pts], fill=tuple(cor) + (255,), width=max(1, int(g * X)), joint="curve")

    def oval(self, x, y, a, b, cores, e0, e1, fio=1.3, ang=.9):
        t = np.linspace(0, 2 * np.pi, 60); self.face([(x + np.cos(k) * a, y + np.sin(k) * b) for k in t], cores, e0, e1, "x", ang, fio=fio)

    def fim(self, nome): return recorta(self.cv, self.L, self.A, nome)


def montanha(nome):
    n = int(nome[-1]); rs = np.random.RandomState(20 + n); P = Prancha(*((420, 340), (340, 380))[n - 1]); W, H, xx, yy = P.W, P.H, P.xx, P.yy; chao = H * .96
    picos = (((.70, .34, .24), (.24, .46, .19), (.46, .05, .36)), ((.30, .40, .29), (.58, .05, .38)))[n - 1]
    for k, (ax, ay, meia) in enumerate(picos):
        cx, cy = ax * W, ay * H; t = np.clip((yy - cy) / (chao - cy), 1e-3, 1); torto = ruido(rs, (H, W), 34 * X); fino = ruido(rs, (H, W), 9 * X)
        u = (xx - cx + torto * 9 * X * t) / (meia * W * t ** .88); m = (np.abs(u + fino * .07) < 1) & (yy > cy) & (yy < chao + torto * 3 * X); m = nd.binary_opening(m, iterations=X)
        crista = (.10 + .16 * np.sin(t * 9 + k * 2) + torto * .20) * np.sqrt(t); lado = 1 / (1 + np.exp(np.clip(-(u - crista) * 16, -50, 50))); sulco = np.sin((u * 7.5 + torto * 1.5) * (1 + .3 * t) + k) * .5 + .5
        e = np.clip(.16 + lado * .52 + (sulco ** 3) * .30 * (.4 + t) + fino * .12, 0, 1); fase = u * W * meia / (5.2 * X) + torto * 1.2 + yy / (26 * X) * np.where(u > crista, 1, -1)
        P.tom(m, NOITE, e, fase=fase); neve = m & (t < .36 + .10 * np.sin(u * 16 + k) + fino * .10 - lado * .05); P.tom(neve, NEVE, np.clip(e - .16, 0, 1), fase=fase)
        a = np.array(P.cv); a[m & ~nd.binary_erosion(m, iterations=X)] = NOITE[0] + (255,); a[neve & ~nd.binary_erosion(neve, iterations=max(1, X // 2))] = NEVE[0] + (255,); P.cv = Image.fromarray(a)
    return P.fim(nome)


def observatorio(nome):
    P = Prancha(300, 330); c, esc = .47, ((40, 28, 88), (28, 20, 70), (36, 26, 84), (52, 40, 110)); f = P.face
    f([(.13, .95), (.15, .52), (.79, .52), (.81, .95)], PEDRA, .0, .95, "arco"); f([(.10, .95), (.10, .91), (.84, .91), (.84, .95)], PEDRA, .2, .8)
    for x in (.22, .62): f([(x, .78), (x, .64), (x + .05, .60), (x + .10, .64), (x + .10, .78)], esc, .1, .5, fio=1.2)
    f([(.405, .92), (.405, .70), (.47, .65), (.535, .70), (.535, .92)], MADEIRA, .1, .7, ang=1.57)
    t = np.linspace(np.pi, 0, 40); R, RY = .345, .345 * 300 / 330 * 1.04; y0 = .49; f([(c + np.cos(a) * -R * -1, y0 - np.sin(a) * RY) for a in t], NOITE, -.05, .92, "arco", ang=1.2)
    for q in (-.75, -.42, .55, .82): P.linha([(c + q * R * np.cos(a), y0 - np.sin(a) * RY) for a in np.linspace(0, np.pi / 2, 20)], NOITE[0], .9)
    g = np.linspace(0, 1.35, 20); f([(c - .06 * np.cos(a) - .02, y0 - np.sin(a) * RY * 1.0) for a in g] + [(c + .14 * np.cos(a) + .02, y0 - np.sin(a) * RY * 1.0) for a in g[::-1]], esc, .5, .9, fio=1.8)
    d = np.array((.30, -.285)); o = np.array((c + .02, y0 - .06)); nx = np.array((.68, .72)) * .040
    f([tuple(o - nx), tuple(o + d - nx * 1.15), tuple(o + d + nx * 1.15), tuple(o + nx)], ACO, .1, .85, ang=.1); z = o + d; f([tuple(z - nx * 1.6), tuple(z + d * .10 - nx * 1.6), tuple(z + d * .10 + nx * 1.6), tuple(z + nx * 1.6)], OURO, .1, .8)
    f([(.10, .53), (.10, .485), (.84, .485), (.84, .53)], OURO, .1, .8); return P.fim(nome)


def predio(nome):
    """arranha-céus em três quartos: frente clara com janelas acesas, lado na sombra, coroamento de cada época"""
    n = int(nome[-1]); rs = np.random.RandomState(60 + n); P = Prancha(230, 440); f = P.face; luzes = ((255, 214, 120), (255, 236, 176), (66, 46, 104), (84, 62, 126))
    def bloco(x0, x1, topo, base, prof, col, lin, porta=False):
        dy = prof * .30; f([(x1, topo), (x1 + prof, topo - dy), (x1 + prof, base - dy * .5), (x1, base)], CIDADE, .72, .95, ang=.35); f([(x0, topo), (x0 + prof, topo - dy), (x1 + prof, topo - dy), (x1, topo)], CIDADE, .0, .2)
        f([(x0, topo), (x1, topo), (x1, base), (x0, base)], CIDADE, .12, .42, ang=1.57); lw, lh = (x1 - x0) / (col + .5), (base - topo) / (lin + .6)
        for i in range(col):
            for j in range(lin - (1 if porta else 0)):
                x, y = x0 + lw * (i + .42), topo + lh * (j + .45); cor = luzes[rs.choice(4, p=(.34, .22, .26, .18))]; f([(x, y), (x + lw * .62, y), (x + lw * .62, y + lh * .60), (x, y + lh * .60)], (CIDADE[0], cor, cor, cor), 0, 0, fio=.8)
        for j in range(1, lin): P.linha([(x1 + prof * .12, topo + lh * (j + .3) - dy * .1), (x1 + prof * .88, topo + lh * (j + .3) - dy * (.88 - .4 * j / lin))], CIDADE[0], .8)
        P.linha([(x0 - .012, topo), (x1 + .012, topo)], CIDADE[0], 2.6)
    if n == 1:      # art déco em degraus, com agulha
        bloco(.14, .66, .50, .96, .17, 5, 9, True); bloco(.20, .60, .27, .50, .14, 4, 5); bloco(.28, .52, .15, .27, .10, 2, 2); f([(.30, .15), (.44, .055), (.61, .125), (.52, .15)], CIDADE, .1, .9, ang=.6); P.linha([(.44, .06), (.44, .015)], CIDADE[0], 2)
        f([(.35, .96), (.35, .905), (.45, .905), (.45, .96)], OURO, 0, .5, fio=1.2)
    elif n == 2:    # caixa d'água de madeira no telhado
        bloco(.12, .64, .30, .96, .20, 4, 11, True)
        for x in (.30, .40, .50): P.linha([(x, .285), (x, .22)], MADEIRA[0], 1.8)
        f([(.27, .23), (.28, .135), (.52, .135), (.53, .23)], MADEIRA, .05, .85, ang=1.57); f([(.255, .14), (.40, .085), (.545, .14)], MADEIRA, .3, .95); f([(.33, .96), (.33, .91), (.43, .91), (.43, .96)], OURO, 0, .5, fio=1.2)
    else:           # par de prédios: o de trás com antena, o da frente baixo
        bloco(.34, .74, .24, .96, .16, 3, 12); P.linha([(.56, .22), (.56, .09)], CIDADE[0], 2); P.linha([(.50, .14), (.62, .14)], CIDADE[0], 1.5); P.linha([(.52, .175), (.60, .175)], CIDADE[0], 1.5); bloco(.08, .50, .58, .965, .13, 4, 6, True); f([(.24, .965), (.24, .91), (.34, .91), (.34, .965)], OURO, 0, .5, fio=1.2)
    return P.fim(nome)


def torre(nome):
    """torre de transmissão: treliça que afina, três braços e isoladores"""
    P = Prancha(300, 440); c = .5; lar = lambda y: .040 + max(0, y - .36) ** 1.25 * .50; esc, cla = ACO[0], (176, 120, 156)
    def barra(a, b, g): P.linha([a, b], esc, g + 1.8); P.linha([a, b], cla, g)
    ys = [.12, .20, .28, .36, .46, .58, .74, .96]
    for a, b in zip(ys, ys[1:]):
        for l in (-1, 1): barra((c - l * lar(a), a), (c + l * lar(b), b), 1.3)
        barra((c - lar(b), b), (c + lar(b), b), 1.3) if b < .9 else None
    for l in (-1, 1): barra((c + l * .012, .045), (c + l * lar(.12), .12), 2.4); [barra((c + l * lar(a), a), (c + l * lar(b), b), 3) for a, b in zip(ys, ys[1:])]
    for y, w in ((.14, .25), (.23, .37), (.32, .29)):
        for l in (-1, 1):
            barra((c + l * lar(y), y), (c + l * w, y + .008), 2.2); barra((c + l * lar(y - .05), y - .045), (c + l * w, y + .008), 2)
            for k in (.38, .68): x = c + l * (lar(y) + (w - lar(y)) * k); barra((x, y + .004), (x - l * .03, y - .045 * (1 - k)), 1)
            for k in range(4): P.oval(c + l * w, y + .024 + k * .014, .017, .0075, ((38, 70, 96), (90, 150, 176), (150, 206, 218), (226, 248, 250)), .1, .8, 1)
    for l in (-1, 1): P.face([(c + l * lar(.96) - .035, .975), (c + l * lar(.96) - .028, .945), (c + l * lar(.96) + .028, .945), (c + l * lar(.96) + .035, .975)], PEDRA, .1, .8)
    return P.fim(nome)


def turbina(nome):
    n = int(nome[-1]); P = Prancha(380, 470); c, y0, k = .5, .36, 380 / 470; P.face([(c - .034, .97), (c - .014, y0), (c + .014, y0), (c + .034, .97)], ACO, -.05, .95, ang=.25); P.face([(c - .05, .975), (c - .045, .95), (c + .045, .95), (c + .05, .975)], PEDRA, .1, .8)
    P.face([(c - .035, y0 - .026), (c + .055, y0 - .022), (c + .06, y0 + .012), (c - .035, y0 + .02)], ACO, .2, .9)
    for i in range(3):
        a = (-1.35, -.95)[n - 1] + i * 2 * np.pi / 3; v, w = np.array((np.cos(a), np.sin(a) * k)), np.array((-np.sin(a), np.cos(a) * k)); o = np.array((c, y0)); R = .41
        q = lambda t, s: tuple(o + v * R * t + w * s); P.face([q(.0, -.012), q(.10, -.018), q(.22, -.036), q(.6, -.022), q(1, -.002), q(1, .004), q(.6, .008), q(.2, .013), q(.0, .012)], ACO, .05, .62, ang=a + 1.2, passo=3); P.linha([q(.12, .001), q(.96, -.001)], ACO[0], .7); P.face([q(.86, -.008), q(.94, -.0055), q(.94, .005), q(.86, .006)], ((110, 26, 40), (190, 56, 62), (220, 84, 80), (240, 130, 110)), .2, .5, fio=.6)
    P.oval(c, y0, .032, .032 * k, ACO, .05, .95); P.oval(c - .004, y0 - .004, .012, .012 * k, OURO, .1, .7, 1); return P.fim(nome)


def banco(nome):
    P = Prancha(440, 310); f = P.face
    for i in range(3): f([(.05 + i * .025, .965 - i * .045), (.05 + i * .025, .92 - i * .045), (.95 - i * .025, .92 - i * .045), (.95 - i * .025, .965 - i * .045)], PEDRA, .0, .45, ang=.0)
    f([(.14, .83), (.14, .40), (.86, .40), (.86, .83)], ((46, 58, 66), (78, 100, 108), (104, 130, 136), (130, 156, 160)), .5, .9, ang=.6); f([(.43, .83), (.43, .53), (.57, .53), (.57, .83)], MADEIRA, .2, .9, ang=1.57); P.linha([(.5, .83), (.5, .53)], MADEIRA[0], 1.4)
    for x in np.linspace(.15, .85, 6):
        f([(x - .034, .815), (x - .029, .45), (x + .029, .45), (x + .034, .815)], PEDRA, -.1, .95, "arco", ang=1.57, passo=4)
        for q in (-.014, .0, .014): P.linha([(x + q * 1.1, .80), (x + q, .47)], PEDRA[0], .7)
        for y in (.43, .805): f([(x - .043, y), (x - .043, y + .03), (x + .043, y + .03), (x + .043, y)], PEDRA, .05, .7, fio=1.2)
    f([(.09, .43), (.09, .345), (.91, .345), (.91, .43)], PEDRA, .05, .5, ang=.0)
    for x in np.linspace(.13, .87, 17): f([(x - .009, .41), (x - .009, .37), (x + .009, .37), (x + .009, .41)], PEDRA, .3, .8, fio=.8)
    f([(.055, .35), (.5, .05), (.945, .35)], PEDRA, .0, .7, ang=.6); f([(.17, .318), (.5, .098), (.83, .318)], PEDRA, .45, .85, "y", ang=.6); P.oval(.5, .235, .05, .05 * 440 / 310, OURO, .0, .8, 1.6); P.oval(.5, .235, .033, .033 * 440 / 310, OURO, .1, .5, 1); return P.fim(nome)


def moedas(nome):
    n = int(nome[-1]); rs = np.random.RandomState(n); P = Prancha(300, 280); r = .155; b = .062; esp = .050; t = np.linspace(0, np.pi, 30)
    for x, y, q in ((.30, .60, 6), (.66, .62, 4), (.48, .84, 3))[:3] if n == 1 else ((.62, .60, 7), (.28, .74, 4), (.70, .86, 1)):
        for k in range(q):
            dx = rs.uniform(-.010, .010); yy = y - k * esp; P.face([(x + dx + np.cos(a) * r, yy + np.sin(a) * b) for a in t] + [(x + dx - r, yy - esp)] + [(x + dx - np.cos(a) * r, yy - esp + np.sin(a) * b) for a in t] + [(x + dx + r, yy - esp)], OURO, .1, 1, "arco", ang=1.57, fio=1.4)
            for a in np.linspace(.12, np.pi - .12, 26): P.linha([(x + dx + np.cos(a) * r, yy + np.sin(a) * b), (x + dx + np.cos(a) * r, yy - esp + np.sin(a) * b)], OURO[0], .7)
            P.oval(x + dx, yy - esp, r, b, OURO, .0, .55, 1.4)
        P.oval(x + dx, yy - esp, r * .74, b * .74, OURO, .18, .6, 1); z = x + dx; P.linha([(z + r * .22, yy - esp - b * .28), (z - r * .05, yy - esp - b * .42), (z - r * .22, yy - esp - b * .12), (z + r * .2, yy - esp + b * .12), (z + r * .04, yy - esp + b * .42), (z - r * .24, yy - esp + b * .28)], OURO[0], 1.6)
    return P.fim(nome)


DESENHOS = {"palmeira": palmeira, "estufa": estufa, "montanha": montanha, "observatorio": observatorio, "predio": predio, "torre": torre, "turbina": turbina, "banco": banco, "moedas": moedas}
SOLTAS = ["palmeira-1", "palmeira-2", "estufa-1", "montanha-1", "montanha-2", "observatorio-1", "predio-1", "predio-2", "predio-3", "torre-1", "turbina-1", "turbina-2", "banco-1", "moedas-1", "moedas-2"]


def faz(nome):
    return DESENHOS.get(nome[:-2], peca)(nome)


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(SAIDA, exist_ok=True); nomes = sys.argv[1:] or [*PECAS, *SOLTAS]
    with Pool(4) as pool:
        for r in pool.imap(faz, nomes):
            print(*r)
