#!/usr/bin/env python3
"""Gera as páginas de ementa dos jogos que ainda só têm GDD (decisão 0019).

Cada jogo de FUTUROS (ferramentas/gerar_pagina.py) ganha ementa/<slug>/index.html,
montada a partir de docs/gdd/<slug>.md (ver ferramentas/gdd_ementa.py) e marcada "em breve".
Quando o jogo ganha o site da ementa no próprio repositório (SITE_PROPRIO em gerar_pagina.py,
em yucavalcante.com/<slug>/) ou começa a ser desenvolvido, a página daqui vira um redirecionamento
para lá, para não quebrar links, e o índice aponta direto para o site do jogo.

Uso: python3 ferramentas/gerar_ementas_futuras.py            (escreve as páginas)
     python3 ferramentas/gerar_ementas_futuras.py --conferir (falha se alguma estiver desatualizada)
"""
import ast, html, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gdd_ementa  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://yucavalcante.com/code-fauna/"
GH = "https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/"
# Jogos que já começaram a ser desenvolvidos têm a ementa no próprio repositório (/<slug>/ementa/)
EM_DESENVOLVIMENTO = {"octopus-alg", "bison-sys", "fox-fin", "penguin-money", "squirrel-sheet", "owl-bi"}


def _dados():
    """Lê FUTUROS, FUTUROS_STUDIO, PORTFOLIO, SITE_PROPRIO e PROXIMOS do gerador da página sem executá-lo."""
    arv = ast.parse((RAIZ / "ferramentas" / "gerar_pagina.py").read_text(encoding="utf-8"))
    out = {}
    for no in arv.body:
        if isinstance(no, ast.Assign) and isinstance(no.targets[0], ast.Name) and no.targets[0].id in ("FUTUROS", "FUTUROS_STUDIO", "PORTFOLIO", "SITE_PROPRIO", "PROXIMOS"):
            out[no.targets[0].id] = ast.literal_eval(no.value)
    return out


def _en():
    """ferramentas/ementa_en.txt: competências dos mundos em inglês, por jogo."""
    out, atual = {}, None
    for ln in (RAIZ / "ferramentas" / "ementa_en.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("# ") and " " not in ln[2:].strip():
            atual = ln[2:].strip(); out[atual] = []
        elif ln.strip() and not ln.startswith("#") and atual:
            out[atual].append(ln.strip())
    return out


D = _dados()
EN = _en()
NUM = {s: k + 1 for k, s in enumerate(D["PORTFOLIO"])}
SITE = D.get("SITE_PROPRIO", set())
e = lambda s: html.escape(s, quote=False)
a = lambda s: html.escape(s, quote=True)


def T(pt, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-pt="{a(pt)}" data-en="{a(en)}">{e(pt)}</{tag}>'


def pagina(f):
    slug, nome, bg, acc, ink, apt, aen, slogan, mpt, men, rpt, ren = f
    g = gdd_ementa.ler(slug)
    studio = slug in D["FUTUROS_STUDIO"]
    linha_pt = "Code Fauna Studio" if studio else "Core Learning Games"
    n = len(g["mundos"])
    titulo_pt = f"Ementa do curso de {apt} · {nome} (em breve)"
    titulo_en = f"{aen} course syllabus · {nome} (coming soon)"
    desc = f"Ementa do {nome}, curso grátis de {apt.lower() if apt[1:].islower() else apt} da Code Fauna, em breve: {n} mundos, " \
           f"do {g['mundos'][0]['nome']} ao {g['mundos'][-1]['nome']}. {rpt}"
    url = f"{BASE}ementa/{slug}/"

    mundos_pt = "\n".join(
        f'''      <li><span class="m-n">{m["n"]:02d}</span><div><h3 lang="en">{e(m["nome"])}</h3><p>{e(m["comp"])}</p>'''
        + (f'<p class="m-missao"><span>Missão:</span> {e(m["missao"])}</p>' if m["missao"] else "") + "</div></li>"
        for m in g["mundos"])
    en = EN.get(slug, [])
    if len(en) != n:
        sys.exit(f"ferramentas/ementa_en.txt: {slug} tem {len(en)} linhas, mas o GDD tem {n} mundos")
    mundos_en = "\n".join(f'      <li><span class="m-n">{m["n"]:02d}</span><div><h3>{e(m["nome"])}</h3><p>{e(t)}</p></div></li>' for m, t in zip(g["mundos"], en))

    ciclo = ""
    if g["ciclo"]:
        ciclo = "<ol class=\"ciclo\">" + "".join(f"<li><b>{e(t)}</b> {e(x)}</li>" for t, x in g["ciclo"]) + "</ol>"
    como = (f"<p>{e(g['progressao'])}</p>" if g["progressao"] else "") + ciclo
    missao = ""
    if g["missao"]:
        tit = f": {e(g['missao_titulo'])}" if g["missao_titulo"] else ""
        missao = f'''
    <h2>Uma missão de exemplo{tit}</h2>
    {"".join(f"<p>{e(p)}</p>" for p in g["missao"])}'''

    ld = {
        "@context": "https://schema.org", "@type": "Course", "name": f"{nome}: {apt}",
        "description": rpt, "url": url, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
        "educationalLevel": "Beginner", "teaches": [m["comp"] for m in g["mundos"]],
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": BASE},
        "syllabusSections": [{"@type": "Syllabus", "name": m["nome"], "description": m["comp"]} for m in g["mundos"]],
    }

    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src https://*.goatcounter.com; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(titulo_pt)}</title>
<meta name="description" content="{a(desc)}">
<meta name="theme-color" content="{bg}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{url}">
<link rel="icon" href="../../img/jogos/futuros/{slug}.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{a(nome)} · {a(slogan)}">
<meta property="og:description" content="{a(rpt)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og-code-fauna.png">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../../css/code-fauna.css?v=11">
<link rel="stylesheet" href="../../css/validar.css?v=2">
<link rel="stylesheet" href="../../css/legal.css?v=1">
<link rel="stylesheet" href="../../css/ementa.css?v=1">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body class="legal ementa-futura" style="--bg:{bg};--acc:{acc};--ink:{ink}" data-titulo-pt="{a(titulo_pt)}" data-titulo-en="{a(titulo_en)}">
<a class="skip" href="#conteudo" data-pt="Pular para o conteúdo" data-en="Skip to content">Pular para o conteúdo</a>
<header class="v-topo wrap e-topo">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna" data-pt-aria="Voltar para a Code Fauna" data-en-aria="Back to Code Fauna"><span aria-hidden="true">&lt;</span><span class="voltar-txt"> Code Fauna</span></a>
  <span class="e-marca"><img src="../../img/jogos/futuros/{slug}.svg" alt="" width="34" height="34"><span>{e(nome)}</span></span>
  <div class="lang" role="group" aria-label="Idioma / Language">
    <button type="button" data-set-lang="pt" aria-pressed="true">PT</button>
    <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
  </div>
</header>

<main id="conteudo" class="wrap l-main e-main">
  <article lang="pt-BR">
    <div class="e-capa">
      <p class="e-selo"><span>Nº {NUM[slug]:02d} · {linha_pt}</span><span class="e-breve">Em breve</span></p>
      <img class="e-icone" src="../../img/jogos/futuros/{slug}.svg" alt="" width="72" height="72">
      <p class="l-sobre">Ementa do curso</p>
      <h1 class="l-titulo">{e(nome)}</h1>
      <p class="e-slogan" lang="en">{e(slogan)}</p>
      <p class="e-area">{e(apt)} · {n} mundos · grátis, em português e inglês</p>
    </div>
    <p class="e-lead">{e(rpt)}</p>
    <div class="l-resumo e-aviso">
      <h2>Este curso ainda não está no ar</h2>
      <p>A ementa abaixo vem do documento de design do jogo (GDD) e pode mudar até o lançamento. Enquanto isso, os jogos que já estão no ar ficam na <a href="/code-fauna/">página da Code Fauna</a>.</p>
    </div>

    <h2>Sobre o curso</h2>
    {"".join(f"<p>{e(p)}</p>" for p in g["intro"])}
    {f"<h3>Para quem é</h3><p>{e(g['publico'])}</p>" if g["publico"] else ""}

    <h2 id="mundos">O que você vai aprender</h2>
    <p>São {n} mundos, em ordem sugerida. Cada um junta uma ideia nova, prática guiada, um desafio e uma situação nova para aplicar o que aprendeu.</p>
    <ol class="e-mundos">
{mundos_pt}
    </ol>

    <h2>Como funciona</h2>
    {como}
{missao}
    {f"<h2>Projeto final</h2><p>{e(g['projeto'])}</p>" if g["projeto"] else ""}
    {f"<h2>Primeiro lote</h2><p>{e(g['mvp'])}</p>" if g["mvp"] else ""}

    <p class="e-fonte">Fonte: <a href="{GH}{slug}.md">GDD do {e(nome)}</a> no repositório da Code Fauna.</p>
  </article>

  <article lang="en">
    <div class="e-capa">
      <p class="e-selo"><span>No. {NUM[slug]:02d} · {linha_pt}</span><span class="e-breve">Coming soon</span></p>
      <img class="e-icone" src="../../img/jogos/futuros/{slug}.svg" alt="" width="72" height="72">
      <p class="l-sobre">Course syllabus</p>
      <h1 class="l-titulo">{e(nome)}</h1>
      <p class="e-slogan">{e(slogan)}</p>
      <p class="e-area">{e(aen)} · {n} worlds · free, in Portuguese and English</p>
    </div>
    <p class="e-lead">{e(ren)}</p>
    <div class="l-resumo e-aviso">
      <h2>This course is not live yet</h2>
      <p>The syllabus comes from the game design document (GDD) and may change before launch. The worked example and the final project are described in Portuguese, in the GDD. Meanwhile, the games that are already live are on the <a href="/code-fauna/">Code Fauna page</a>.</p>
    </div>

    <h2>What you will learn</h2>
    <ol class="e-mundos">
{mundos_en}
    </ol>

    <p class="e-fonte">Source: <a href="{GH}{slug}.md">{e(nome)} GDD</a> (Portuguese) in the Code Fauna repository.</p>
  </article>
</main>

<footer class="wrap l-rodape"><a href="/code-fauna/" data-pt="← Voltar para a Code Fauna" data-en="← Back to Code Fauna">← Voltar para a Code Fauna</a><a href="../" data-pt="Todas as ementas" data-en="All syllabi">Todas as ementas</a><a href="../../privacidade/" data-pt="Privacidade" data-en="Privacy">Privacidade</a><a href="../../termos/" data-pt="Termos de uso" data-en="Terms of use">Termos de uso</a></footer>
<script src="../../js/legal.js?v=2"></script>
</body>
</html>
'''


def redireciona(f):
    """Página que leva ao site da ementa no repositório do jogo (yucavalcante.com/<slug>/)."""
    slug, nome = f[0], f[1]
    alvo = f"https://yucavalcante.com/{slug}/"
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ementa do {e(nome)} · Code Fauna</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{alvo}">
<meta http-equiv="refresh" content="0; url=/{slug}/">
</head>
<body>
<p>A ementa do {e(nome)} mudou de endereço: <a href="/{slug}/">{alvo}</a>.<br><span lang="en">The {e(nome)} syllabus has moved: <a href="/{slug}/">{alvo}</a>.</span></p>
</body>
</html>
'''


def indice(futuros):
    """ementa/index.html: lista das ementas dos jogos que vêm aí: os do portfólio ainda sem jogo (FUTUROS)
    e a próxima leva (PROXIMOS, decisões 0041, 0043 e 0057), que tem só a ementa em yucavalcante.com/<slug>/, sem número."""
    itens = []
    for f in sorted(futuros, key=lambda f: NUM[f[0]]):
        slug, nome, bg, acc, ink, apt, aen, slogan = f[:8]
        itens.append(f'''      <li style="--bg:{bg};--acc:{acc};--ink:{ink}"><a href="{'/' + slug + '/' if slug in SITE else slug + '/'}"><img src="../img/jogos/futuros/{slug}.svg" alt="" width="44" height="44"><span><small>Nº {NUM[slug]:02d}</small><b>{e(nome)}</b>{T(apt, aen, "span", "i-area")}</span></a></li>''')
    proximos = D.get("PROXIMOS", [])
    for f in proximos:
        trilha, slug, nome, bg, acc, ink, apt, aen = f[:8]
        itens.append(f'''      <li style="--bg:{bg};--acc:{acc};--ink:{ink}"><a href="/{slug}/"><img src="../img/jogos/futuros/{slug}.svg" alt="" width="44" height="44"><span>{T(f"Trilha {trilha}", f"Track {trilha}", "small")}<b>{e(nome)}</b>{T(apt, aen, "span", "i-area")}</span></a></li>''')
    t_pt, t_en = "Ementas dos cursos que vêm aí · Code Fauna", "Syllabi of the upcoming courses · Code Fauna"
    n = len(futuros) + len(proximos)
    # no singular quando sobra um curso só
    desc_pt = (f"Ementas dos {n} próximos cursos grátis da Code Fauna, que ainda não têm jogo: Java, NoSQL, séries temporais, NLP, recomendação, aprendizado por reforço, visão computacional, acessibilidade, C#, Go, Kotlin, gêmeos digitais e mais." if n != 1 else
               f"Ementa do próximo curso grátis da Code Fauna, que ainda não tem jogo.")
    lead_pt = (f"Estes {n} cursos ainda não têm jogo. Cada um tem o próprio site de ementa" if n != 1 else
               "Este curso ainda não tem jogo. Ele tem o próprio site de ementa")
    lead_en = (f"These {n} courses don't have a game yet. Each one has its own syllabus site" if n != 1 else
               "This course doesn't have a game yet. It has its own syllabus site")
    corpo_pt = f"{lead_pt}, feito a partir do documento de design do jogo: os mundos, o que se aprende em cada um e o projeto final. Os {len(D["PORTFOLIO"]) - len(futuros)} cursos que já estão no ar ficam na página da Code Fauna."
    corpo_en = f"{lead_en}, built from the game design document: the worlds, what you learn in each one and the final project. The {len(D["PORTFOLIO"]) - len(futuros)} courses that are already live are on the Code Fauna page."
    lista = f'''  <ul class="e-lista">
{chr(10).join(itens)}
  </ul>
'''
    if n == 0:
        # nenhum curso por vir: a página fica, sem lista, apontando para a coleção
        desc_pt = "Todos os cursos da Code Fauna já estão no ar, com jogo, ementa e aulas."
        corpo_pt = "Nenhum curso novo está em desenho agora: todos já estão no ar, com jogo, ementa e aulas. Eles ficam na página da Code Fauna."
        corpo_en = "No new course is being designed right now: they are all live, with game, syllabus and lessons. You will find them on the Code Fauna page."
        lista = ""
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src https://*.goatcounter.com; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{t_pt}</title>
<meta name="description" content="{desc_pt}">
<meta name="theme-color" content="#0d1611">
<link rel="canonical" href="{BASE}ementa/">
<link rel="icon" href="../img/logo-marca.svg" type="image/svg+xml">
<link rel="stylesheet" href="../css/code-fauna.css?v=11">
<link rel="stylesheet" href="../css/validar.css?v=2">
<link rel="stylesheet" href="../css/legal.css?v=1">
<link rel="stylesheet" href="../css/ementa.css?v=1">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body class="legal" data-titulo-pt="{t_pt}" data-titulo-en="{t_en}">
<a class="skip" href="#conteudo" data-pt="Pular para o conteúdo" data-en="Skip to content">Pular para o conteúdo</a>
<header class="v-topo wrap e-topo">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna" data-pt-aria="Voltar para a Code Fauna" data-en-aria="Back to Code Fauna"><span aria-hidden="true">&lt;</span><span class="voltar-txt"> Code Fauna</span></a>
  <div class="lang" role="group" aria-label="Idioma / Language">
    <button type="button" data-set-lang="pt" aria-pressed="true">PT</button>
    <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
  </div>
</header>
<main id="conteudo" class="wrap l-main e-main e-indice">
  {T("Ementas", "Syllabi", "p", "l-sobre")}
  {T("Os cursos que vêm aí", "The courses on the way", "h1", "l-titulo")}
  {T(corpo_pt, corpo_en, "p", "e-lead")}
{lista}</main>
<footer class="wrap l-rodape"><a href="/code-fauna/" data-pt="← Voltar para a Code Fauna" data-en="← Back to Code Fauna">← Voltar para a Code Fauna</a><a href="../privacidade/" data-pt="Privacidade" data-en="Privacy">Privacidade</a><a href="../termos/" data-pt="Termos de uso" data-en="Terms of use">Termos de uso</a></footer>
<script src="../js/legal.js?v=2"></script>
</body>
</html>
'''


def main():
    conferir = "--conferir" in sys.argv
    futuros = [f for f in D["FUTUROS"] if f[0] not in EM_DESENVOLVIMENTO and (RAIZ / "docs" / "gdd" / f"{f[0]}.md").exists() and gdd_ementa.ler(f[0])["mundos"]]
    alvos = {RAIZ / "ementa" / f[0] / "index.html": (redireciona(f) if f[0] in SITE else pagina(f)) for f in futuros}
    alvos[RAIZ / "ementa" / "index.html"] = indice(futuros)
    ruins = []
    for p, txt in alvos.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    if ruins:
        sys.exit("Desatualizadas (rode python3 ferramentas/gerar_ementas_futuras.py): " + ", ".join(ruins))
    print(f"{len(alvos)} páginas {'conferidas' if conferir else 'escritas'}.")


if __name__ == "__main__":
    main()
