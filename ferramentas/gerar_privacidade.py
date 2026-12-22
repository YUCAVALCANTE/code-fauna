"""Gera a lista de jogos da política de privacidade e dos termos de uso.

Privacidade (privacidade/index.html): tabela "O que cada jogo usa".
Termos (termos/index.html): parágrafo com os jogos no ar.

A lista de jogos vem do gerador do hub (ferramentas/gerar_pagina.py): todo jogo
com link de jogar entra sozinho na tabela, em português e em inglês. Quando um
jogo não usa algum recurso, registre a exceção em EXCECOES.

Uso:
  python3 ferramentas/gerar_privacidade.py             # reescreve as duas páginas
  python3 ferramentas/gerar_privacidade.py --conferir  # só confere (para o CI)
"""
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGINAS = [os.path.join(RAIZ, "privacidade", "index.html"), os.path.join(RAIZ, "termos", "index.html")]

# Colunas: conta opcional, contagem de visitas, métricas anônimas, certificado com código.
COLUNAS = ("conta", "visitas", "metricas", "certificado")
# Recursos que um jogo NÃO usa (o padrão é usar todos).
EXCECOES = {
    "morpho-ux": {"metricas"},
}


def jogos_no_ar():
    """Lê do gerador do hub os jogos com link de jogar, na ordem do portfólio."""
    src = open(os.path.join(RAIZ, "ferramentas", "gerar_pagina.py"), encoding="utf-8").read()
    corte = src.index("\n", src.index("LIVE_STUDIO = "))
    ns = {"__name__": "dados"}
    exec(compile(src[:corte], "gerar_pagina.py", "exec"), ns)
    jogos = ns["LIVE"] + ns["LIVE_STUDIO"]
    jogos.sort(key=lambda g: ns["NUM"][g[0]])
    return [(g[0], g[1]) for g in jogos]


def linhas(sim, nao):
    out = []
    for slug, nome in jogos_no_ar():
        sem = EXCECOES.get(slug, set())
        cels = "".join(f"<td>{nao if c in sem else sim}</td>" for c in COLUNAS)
        out.append(f'      <tr><th scope="row">{nome}</th>{cels}</tr>')
    return "\n".join(out)


def lista(nomes, e):
    return ", ".join(nomes[:-1]) + f" {e} " + nomes[-1] if len(nomes) > 1 else "".join(nomes)


def paragrafo(lang):
    nomes = [nome for _, nome in jogos_no_ar()]
    if lang == "pt":
        return (f"  <p>Hoje estão no ar {len(nomes)} jogos: {lista(nomes, 'e')}. Estes termos valem para todos eles, "
                "para os sites de ementa dos próximos jogos e para os que forem lançados depois.</p>")
    return (f"  <p>{len(nomes)} games are live today: {lista(nomes, 'and')}. These terms apply to all of them, "
            "to the syllabus sites of upcoming games and to any game released later.</p>")


def trocar(html, ini, fim, miolo, nome):
    padrao = re.compile(re.escape(ini) + r".*?" + re.escape(fim), re.S)
    if not padrao.search(html):
        sys.exit(f"Marcadores {ini} / {fim} não encontrados em {nome}")
    return padrao.sub(lambda _: miolo, html)


def gerar(html, nome):
    if "termos" in nome:
        for lang in ("pt", "en"):
            ini, fim = f"<!-- jogos-termos-{lang}:inicio -->", f"<!-- jogos-termos-{lang}:fim -->"
            html = trocar(html, ini, fim, f"{ini}\n{paragrafo(lang)}\n  {fim}", nome)
        return html
    for lang, (sim, nao) in {"pt": ("Sim", "Não"), "en": ("Yes", "No")}.items():
        ini, fim = f"<!-- jogos-{lang}:inicio -->", f"<!-- jogos-{lang}:fim -->"
        html = trocar(html, ini, fim, f"{ini}\n{linhas(sim, nao)}\n      {fim}", nome)
    return html


def main():
    conferir = "--conferir" in sys.argv
    for pagina in PAGINAS:
        nome = os.path.relpath(pagina, RAIZ)
        atual = open(pagina, encoding="utf-8").read()
        novo = gerar(atual, nome)
        if conferir:
            if novo != atual:
                sys.exit(f"{nome} está com a lista de jogos desatualizada: rode python3 ferramentas/gerar_privacidade.py")
        else:
            open(pagina, "w", encoding="utf-8").write(novo)
    print(f"Privacidade e termos com os {len(jogos_no_ar())} jogos no ar.")


if __name__ == "__main__":
    main()
