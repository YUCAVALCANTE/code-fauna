"""Lê um GDD em Markdown (docs/gdd/<slug>.md) e devolve o que a página de ementa precisa.

Os GDDs dos jogos futuros vêm em dois formatos (ver jogos-futuros no hub):
  A) "# 01 Visão e posicionamento" ... tabela "| Mundo | Competência | Missão prática |";
  B) "## 01 / Identidade e propósito" ... tabela "| # | Mundo | Competência central |".
Este módulo entende os dois e devolve um dicionário com os mesmos campos.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _limpa(s):
    s = re.sub(r"\*\*|\\(?=[$#*_|])", "", s)
    s = re.sub(r"^\*(.*)\*$", r"\1", s.strip())
    return s.strip()


def _secoes(linhas):
    """Divide o texto por títulos (#, ##). Devolve lista de (titulo, [linhas])."""
    out, atual, buf = [], "", []
    for ln in linhas:
        m = re.match(r"^#{1,3}\s+(.*)", ln)
        if m:
            out.append((atual, buf))
            atual, buf = _limpa(m.group(1)), []
        else:
            buf.append(ln)
    out.append((atual, buf))
    return out


def _paragrafos(buf):
    ps, cur = [], []
    for ln in buf + [""]:
        if not ln.strip() or ln.startswith("|"):
            if cur:
                ps.append(" ".join(cur).strip())
                cur = []
            continue
        cur.append(ln.strip())
    # descarta rótulos soltos como "**Jornada curricular**" e "*04 / Mundos...*"
    return [_limpa(p) for p in ps if not re.fullmatch(r"\*{1,2}[^*]+\*{1,2}", p)]


def _tabelas(buf):
    tabs, cur = [], []
    for ln in buf + [""]:
        if ln.startswith("|"):
            cur.append(ln)
        elif cur:
            tabs.append(cur)
            cur = []
    out = []
    for t in tabs:
        rows = [[_limpa(c) for c in r.strip().strip("|").split("|")] for r in t if not re.match(r"^\|[-\s|:]+\|$", r)]
        out.append(rows)
    return out


def _achar(secs, *prefixos):
    for t, b in secs:
        for p in prefixos:
            if t.lower().startswith(p.lower()):
                return t, b
    return None, []


def ler(slug):
    texto = (RAIZ / "docs" / "gdd" / f"{slug}.md").read_text(encoding="utf-8")
    linhas = texto.splitlines()
    secs = _secoes(linhas)
    d = {"slug": slug, "mundos": [], "ciclo": [], "intro": [], "publico": "", "personagens": "",
         "promessa": "", "progressao": "", "missao_titulo": "", "missao": [], "projeto": "", "mvp": ""}
    tudo = [ln for _, b in secs for ln in b]
    # tabela de mundos: a que tem a coluna "Mundo"
    for _, b in secs:
        for t in _tabelas(b):
            cab = [c.lower() for c in t[0]]
            if "mundo" in cab and not d["mundos"]:
                im = cab.index("mundo")
                ic = next(i for i, c in enumerate(cab) if c.startswith("competência"))
                ix = next((i for i, c in enumerate(cab) if c.startswith("missão")), None)
                for r in t[1:]:
                    nome = r[im]
                    num = r[0] if im > 0 else ""
                    m = re.match(r"(\d+)\s*·\s*(.*)", nome)
                    if m:
                        num, nome = m.groups()
                    d["mundos"].append({"n": int(num), "nome": nome.strip(), "comp": r[ic],
                                        "missao": r[ix] if ix is not None else ""})
            if cab and cab[0] == "etapa":
                d["ciclo"] = [(re.sub(r"^\d+\s*·\s*", "", r[0]), r[1]) for r in t[1:]]
    formato_a = any(t.startswith("01 Visão") for t, _ in secs)
    if formato_a:
        _, b = _achar(secs, "01 Visão")
        d["intro"] = _paragrafos(b)
        d["publico"] = " ".join(_paragrafos(_achar(secs, "Público")[1]))
        d["personagens"] = " ".join(_paragrafos(_achar(secs, "Personagens")[1]))
        d["promessa"] = " ".join(_paragrafos(_achar(secs, "Promessa")[1]))
        d["progressao"] = " ".join(_paragrafos(_achar(secs, "Progressão")[1]))
        cab = next(t for t in _tabelas(secs[0][1] + [ln for t, b in secs[:3] for ln in b]) if t)
        d["mascote"] = cab[1][1] if len(cab) > 1 else ""
    else:
        _, b = _achar(secs, "01 / Identidade")
        d["intro"] = _paragrafos(b)
        tab = next((t for t in _tabelas(b) if t and t[0][0].lower().startswith("dimens")), [])
        info = {r[0]: r[1] for r in tab[1:]}
        d["publico"] = info.get("Público e entrada", "")
        d["mascote"] = info.get("Mascote e arte", "")
        ps = _paragrafos(_achar(secs, "02 / Experiência")[1])
        d["progressao"] = ps[0] if ps else ""
    t, b = _achar(secs, "Missão demonstrativa")
    if t:
        d["missao_titulo"] = re.sub(r"^Missão demonstrativa\s*[—–-]?\s*", "", t)
        d["missao"] = [p for p in _paragrafos(b) if not p.startswith("Feedback:")]
    t, b = _achar(secs, "Projeto final")
    ps = _paragrafos(b)
    d["projeto"] = ps[0] if ps else ""
    t, b = _achar(secs, "MVP")
    ps = _paragrafos(b)
    if ps:
        d["mvp"] = re.split(r"(?<=\.)\s", ps[0])[0]
    return d


if __name__ == "__main__":
    import sys
    for s in sys.argv[1:]:
        g = ler(s)
        print(s, len(g["mundos"]), "ciclo", len(g["ciclo"]), "|", g["mascote"][:50], "|", g["publico"][:60])
        print("   intro:", (g["intro"] or [""])[0][:90])
        print("   missão:", g["missao_titulo"], "|", (g["missao"] or [""])[0][:70])
        print("   projeto:", g["projeto"][:80], "| mvp:", g["mvp"][:80])
        print("   m1:", g["mundos"][0] if g["mundos"] else None)
