#!/usr/bin/env python3
"""Recortes dos bichos para o planeta das trilhas (img/planeta/<jogo>.webp).

Parte da gravura do pôster (img/jogos/arte/<jogo>-gravura.svg), separa o bicho dos desenhos de apoio
(gráficos, janelas, setas) e salva só ele, com fundo transparente. Jogo sem recorte aparece no planeta
com o ícone, então este passo é opcional: a página funciona sem ele.

Uso: python3 ferramentas/gerar_recortes.py [jogo ...]     (sem nomes: só os que faltam)
Depende de: node com playwright; pip install numpy scipy pillow
Depois: python3 ferramentas/gerar_pagina.py
"""
import glob
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy import ndimage

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTE, SAIDA = os.path.join(RAIZ, "img/jogos/arte"), os.path.join(RAIZ, "img/planeta")
# Gravuras em que o bicho tem partes translúcidas (asas, nadadeiras, chão): o corte aceita opacidade menor.
SOLTO = {"capybara-digital", "otter-ops", "platypus-bio", "meerkat-bot", "weaver-hub", "lynx-ai", "axolotl-dl",
         "sepia-lab", "termite-cicd", "honeybee-auto", "collie-dev", "lyrebird-nlp"}
# Restos de desenho de apoio que encostam no bicho: retângulos apagados, em fração da figura (x0, y0, x1, y1).
APAGA = {"termite-cicd": [(.53, 0, .65, .12)], "lynx-ai": [(.57, 0, 1, .37)], "capybara-digital": [(.69, 0, .8, .27)],
         "honeybee-auto": [(.46, 0, .68, .155), (.7, 0, 1, .5)]}
FOTO = """const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1360,height:1500}});for(const [de,para] of JSON.parse(process.argv[2])){
await p.setContent('<body style="margin:0;background:transparent"><img id=i style="display:block;width:1360px;height:auto" src="data:image/svg+xml;base64,'+fs.readFileSync(de).toString('base64')+'">');
await p.waitForTimeout(80);await (await p.$('#i')).screenshot({path:para,omitBackground:true});}await b.close()})()"""


def recorta(slug, png):
    a = np.array(Image.open(png).convert("RGBA"))
    if slug == "honeybee-auto":  # hexágonos dourados e translúcidos atrás da asa
        a[(a[..., 3] < 240) & (a[..., 0].astype(int) - a[..., 2] > 45), 3] = 0
    m = a[..., 3] > (150 if slug in SOLTO else 243)
    lab, n = ndimage.label(ndimage.binary_closing(m, iterations=2))
    tam = ndimage.sum(m, lab, range(1, n + 1))
    maior = int(np.argmax(tam)) + 1
    fica = lab == maior
    dist = ndimage.distance_transform_edt(~fica)
    for i in range(1, n + 1):  # partes vizinhas do bicho (patas soltas do corpo)
        if i != maior and tam[i - 1] > 250 and dist[lab == i].min() < 9:
            fica |= lab == i
    a[..., 3] = np.where(ndimage.binary_dilation(fica, iterations=2), a[..., 3], 0)
    im = Image.fromarray(a)
    im = im.crop(im.getbbox())
    for q in APAGA.get(slug, []):
        im.paste((0, 0, 0, 0), (int(q[0] * im.width), int(q[1] * im.height), int(q[2] * im.width), int(q[3] * im.height)))
    im = im.crop(im.getbbox())
    im.thumbnail((360, 360), Image.LANCZOS)
    im.save(os.path.join(SAIDA, slug + ".webp"), "WEBP", quality=84, method=6)


todos = sorted(os.path.basename(f)[:-len("-gravura.svg")] for f in glob.glob(ARTE + "/*-gravura.svg"))
pedidos = sys.argv[1:] or [s for s in todos if not os.path.exists(f"{SAIDA}/{s}.webp")]
os.makedirs(SAIDA, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    js = os.path.join(tmp, "foto.cjs")
    open(js, "w").write(FOTO)
    subprocess.run(["node", js, json.dumps([[f"{ARTE}/{s}-gravura.svg", f"{tmp}/{s}.png"] for s in pedidos])], check=True)
    for s in pedidos:
        recorta(s, f"{tmp}/{s}.png")
        print(s)
