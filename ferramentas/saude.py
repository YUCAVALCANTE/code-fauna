#!/usr/bin/env python3
"""Checagem diária da coleção Code Fauna.

Confere, para cada jogo no ar e cada site de ementa listado em ferramentas/gerar_pagina.py:
  - a página abre (HTTP 200, com HTML);
  - os scripts locais que a página carrega também abrem (o jogo consegue carregar);
  - nos jogos, o login: segue os módulos e os scripts carregados só na hora de entrar (como js/vendor/supabase.js),
    que não aparecem no HTML, e exige que todos abram e que a biblioteca do Supabase esteja entre eles;
e ainda: a página da coleção, o validador de certificados, o site pessoal, o sitemap
(e se cada jogo no ar está nele), o banco (função saude) e a lista de cursos com certificado.

Cada endereço tem até 3 tentativas, com 15 s entre elas. A página ou o login que ainda falhar é conferido de novo
no fim da rodada, e só conta como falha se falhar outra vez.
Uso: python3 ferramentas/saude.py   (só biblioteca padrão; variáveis SUPABASE_URL e SUPABASE_CHAVE opcionais)
Jogo novo entra sozinho: basta estar em GAMES/STUDIO (com link) ou em EMENTA no gerador.
"""
import base64, hashlib, json, os, re, runpy, sys, tempfile, time, urllib.error, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlparse

BASE = "https://yucavalcante.com"
TENTATIVAS, ESPERA = 3, 15
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def dados_da_colecao():
    """Lê as listas do gerador da página sem tocar no index.html do repositório."""
    with tempfile.TemporaryDirectory() as tmp:
        argv, cwd = sys.argv, os.getcwd()
        sys.argv = ["gerar_pagina.py", os.path.join(tmp, "index.html")]
        os.chdir(RAIZ)
        try:
            d = runpy.run_path(os.path.join(RAIZ, "ferramentas", "gerar_pagina.py"))
        finally:
            sys.argv = argv
            os.chdir(cwd)
    return d


def baixar(url, metodo="GET", corpo=None, cabecalhos=None):
    """Devolve (status, texto). Repete em erro de rede ou status 5xx/429."""
    ultimo = None
    for n in range(TENTATIVAS):
        try:
            req = urllib.request.Request(url, data=corpo, method=metodo,
                                         headers={"User-Agent": "code-fauna-saude", **(cabecalhos or {})})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            ultimo = (e.code, e.read().decode("utf-8", "replace"))
            if e.code < 500 and e.code != 429:
                return ultimo
        except Exception as e:  # DNS, tempo esgotado, conexão recusada
            ultimo = (0, str(e))
        if n < TENTATIVAS - 1:
            time.sleep(ESPERA)
    return ultimo


# Erros que vêm do navegador, do app ou de extensões, e não do código dos jogos.
RUIDO = [
    r"Java object is gone",              # WebView do Android (apps que abrem links por dentro)
    r"navigation_performance_logger",    # idem, script injetado pelo app
    r"Error invoking postMessage",
    r"^\s*\w+:\s*Script error\.?\s*(@|$)",  # erro de script de outra origem, sem detalhe
    r"(chrome|moz|safari|safari-web)-extension://",
    r"ResizeObserver loop",
    r"webkit\.messageHandlers",
    r"__gCrWeb|instantSearchSDKJSBridge|zaloJSV2|ucbrowser",
    # A rede do visitante não alcançou o jsDelivr (o Python do Coral vem de lá): o jogo já mostra
    # "tentar de novo". Uma queda real do jsDelivr é pega pela conferência "Pyodide (jsDelivr)" abaixo.
    r"Failed to execute 'importScripts'.*failed to load",
]
# Bibliotecas de fora que os jogos baixam na hora e que não aparecem no HTML.
EXTERNOS = [
    ("Pyodide (jsDelivr)", "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/pyodide.js"),
]
LIMITE_EVENTOS = 15000  # por dia; o banco para de aceitar em 20000 (supabase/protecao-eventos.sql)


def ruido(erro):
    return any(re.search(p, erro, re.I) for p in RUIDO)


def neutro(texto, limite=160):
    """Texto que veio de fora (qualquer visitante grava um evento de erro): vira texto puro, numa linha só,
    sem link, menção, imagem ou HTML, antes de ir para o log e para a issue de status."""
    s = re.sub(r"[^\w\s.,:;'\"=+/-]", " ", str(texto)).replace("://", ": ").replace("_", " ")
    s = re.sub(r"\bwww\.", "www ", s, flags=re.I)
    s = re.sub(r":{2,}", ":", re.sub(r"\s+", " ", s)).strip()
    return s[:limite] + ("…" if len(s) > limite else "")


resultados = []  # (grupo, nome, ok, detalhe)


def anotar(grupo, nome, ok, detalhe=""):
    resultados.append((grupo, nome, ok, detalhe))
    print(("OK   " if ok else "FALHA"), grupo, "·", nome, ("· " + detalhe if detalhe else ""), flush=True)


def conferir_pagina(grupo, nome, url, scripts=True):
    # O Pages às vezes responde 200 com a página vazia ou cortada (cache no meio de um deploy);
    # nesse caso tenta de novo antes de marcar falha.
    for n in range(TENTATIVAS):
        st, txt = baixar(url)
        if st != 200 or "<html" in txt.lower():
            break
        if n < TENTATIVAS - 1:
            time.sleep(ESPERA)
    if st != 200:
        anotar(grupo, nome, False, f"{url} respondeu {st or 'erro de rede'}")
        return
    if "<html" not in txt.lower():
        anotar(grupo, nome, False, f"{url} respondeu 200, mas sem HTML ({len(txt)} caracteres)")
        return
    if scripts:
        host = urlparse(url).netloc
        faltando = []
        for src in re.findall(r'<script[^>]+src="([^"]+)"', txt):
            alvo = urljoin(url, src)
            if urlparse(alvo).netloc != host:
                continue  # só os arquivos do próprio site
            s, _ = baixar_script(alvo)
            if s != 200:
                faltando.append(f"{src} ({s or 'erro de rede'})")
        if faltando:
            anotar(grupo, nome, False, "não carregou " + ", ".join(faltando))
            return
    anotar(grupo, nome, True, url)


# Como o código dos jogos aponta para outro script. Os dois primeiros são relativos ao próprio arquivo;
# os demais, à página (script criado na hora, com src).
IMPORTS = [
    r"""(?:^|[;\s}])(?:import|export)\b[^'";]*?\bfrom\s*['"]([^'"\s]+\.m?js)['"]""",
    r"""(?:^|[;\s}])import\s*\(?\s*['"]([^'"\s]+\.m?js)['"]""",
    r"""new URL\(\s*['"]([^'"\s]+\.m?js)['"]\s*,\s*import\.meta\.url""",
]
SRC = [
    r"""\bsrc\s*[:=]\s*['"]([^'"\s]+\.m?js)['"]""",
    r"""\bLIB\s*=\s*['"]([^'"\s]+\.m?js)['"]""",  # o Hermit guarda o endereço numa constante
    r"""['"](/code-fauna/js/[^'"\s]+\.js)['"]""",
]
INTEGRIDADE = r"""integrity\s*[:=]\s*['"]sha384-([A-Za-z0-9+/=]+)['"]"""
baixados = {}


def baixar_script(url):
    if url not in baixados:
        baixados[url] = baixar(url)
    return baixados[url]


def conferir_login(nome, url):
    """A biblioteca de login só é pedida quando a pessoa vai entrar, então não aparece no HTML.
    Percorre os scripts da página, os módulos que eles importam e os que eles carregam depois."""
    st, txt = baixar(url)
    if st != 200:
        return nome, False, f"{url} respondeu {st or 'erro de rede'}"
    fila = [(urljoin(url, s), "a página", None) for s in re.findall(r'<script[^>]+src="([^"]+)"', txt)]
    vistos, problemas, biblioteca = set(), [], None
    while fila:
        alvo, origem, hash_esperado = fila.pop()
        if alvo in vistos:
            continue
        vistos.add(alvo)
        st, js = baixar_script(alvo)
        eh_login = "supabase" in urlparse(alvo).path
        if st != 200:
            problemas.append(f"{alvo} ({st or 'erro de rede'}, pedido por {origem})")
        elif eh_login and "createClient" not in js:
            problemas.append(f"{alvo} não é a biblioteca do Supabase")
        elif hash_esperado and base64.b64encode(hashlib.sha384(js.encode()).digest()).decode() != hash_esperado:
            problemas.append(f"{alvo} mudou: o navegador recusa, porque a integridade não bate")
        if eh_login:
            biblioteca = alvo
        # bibliotecas prontas e arquivos de fora não têm módulos dos jogos para seguir
        if st != 200 or "/vendor/" in alvo or urlparse(alvo).netloc != urlparse(url).netloc:
            continue
        arquivo = urlparse(alvo).path.rsplit("/", 1)[-1]
        achados = [urljoin(alvo, m) for p in IMPORTS for m in re.findall(p, js)]
        achados += [urljoin(url, m) for p in SRC for m in re.findall(p, js)]
        integridade = re.search(INTEGRIDADE, js)
        for a in achados:
            fila.append((a, arquivo, integridade.group(1) if integridade and "supabase" in a else None))
    if not biblioteca:
        problemas.append("não achei a biblioteca de login em nenhum script")
    return nome, not problemas, "; ".join(problemas) if problemas else biblioteca


def conferir_rls(sb, cab):
    """Segurança: um visitante anônimo (só a chave pública) não pode ler nem gravar dados de ninguém.
    As tabelas de progresso vêm de certificado_cursos.tabela; certificados e eventos são fixas."""
    st, txt = baixar(sb + "/rest/v1/certificado_cursos?select=tabela", "GET", None, cab)
    tabelas = {"progresso", "certificados", "eventos"}
    if st == 200 and txt.strip().startswith("["):
        tabelas |= {c["tabela"] for c in json.loads(txt) if c.get("tabela")}
    expostas = []
    for t in sorted(tabelas):
        st, txt = baixar(f"{sb}/rest/v1/{t}?select=*&limit=1", "GET", None, cab)
        if st == 0:
            anotar("Segurança", "Regras do banco (RLS)", False, f"sem resposta ao ler {t}")
            return
        # 200 com lista vazia = RLS escondeu as linhas; 401/403/404 = sem permissão ou sem tabela
        if st == 200 and txt.strip() not in ("", "[]"):
            expostas.append(f"{t} (leitura)")
    # gravar como anônimo também tem de falhar
    st, txt = baixar(sb + "/rest/v1/certificados", "POST",
                     json.dumps({"codigo": "CF-TESTE-0000-0000", "user_id": "00000000-0000-0000-0000-000000000000",
                                 "jogo": "py", "nome": "teste"}).encode(), {**cab, "Prefer": "return=minimal"})
    if 200 <= st < 300:
        expostas.append("certificados (gravação)")
    st, txt = baixar(sb + "/rest/v1/rpc/emitir_certificado", "POST",
                     json.dumps({"p_jogo": "py", "p_nome": "teste"}).encode(), cab)
    if st == 200:
        expostas.append("emitir_certificado sem login")
    anotar("Segurança", "Regras do banco (RLS)", not expostas,
           ("ABERTO para anônimo: " + ", ".join(expostas)) if expostas else f"{len(tabelas)} tabelas fechadas para anônimo")


def rever_falhas(conferencias, espera=60):
    """Confere de novo o que falhou: uma oscilação curta da rede não deve virar alerta."""
    falhas = [i for i, r in enumerate(resultados) if not r[2] and r[:2] in conferencias]
    if not falhas:
        return
    print(f"Revendo {len(falhas)} falha(s) depois de {espera} s", flush=True)
    time.sleep(espera)
    for url in [u for u, (st, _) in baixados.items() if st != 200]:
        del baixados[url]
    for i in falhas:
        conferencias[resultados[i][:2]]()
        resultados[i] = resultados.pop()


def main():
    d = dados_da_colecao()
    jogos = [g for g in d["GAMES"] + d["STUDIO"] if g[12]]
    ementas = [(g[0], g[1]) for g in d["GAMES"] + d["STUDIO"] if not g[12] and g[0] in d["EMENTA"]]
    # jogos futuros que já têm site próprio com a ementa
    ementas += sorted(((f[0], f[1]) for f in d.get("FUTUROS", []) if f[0] in d.get("SITE_PROPRIO", set())), key=lambda e: d["NUM"][e[0]])
    # próxima leva: só a ementa, sem número (decisão 0041)
    ementas += [(f[1], f[2]) for f in d.get("PROXIMOS", [])]

    paginas = [("Jogo no ar", g[1], BASE + g[12]) for g in jogos]
    paginas_finais = [("Ementa no ar", nome, f"{BASE}/{slug}/", False) for slug, nome in ementas]
    paginas_finais += [("Páginas", "Coleção (/code-fauna/)", BASE + "/code-fauna/"),
                       ("Páginas", "Validador de certificados", BASE + "/code-fauna/validar/"),
                       ("Páginas", "Site pessoal", BASE + "/", False)]
    conferencias = {p[:2]: (lambda p=p: conferir_pagina(*p)) for p in paginas + paginas_finais}
    conferencias.update({("Login", g[1]): (lambda g=g: anotar("Login", *conferir_login(g[1], BASE + g[12]))) for g in jogos})

    for p in paginas:
        conferir_pagina(*p)
    # são centenas de arquivos pequenos: alguns jogos por vez, com o resultado na ordem da coleção
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda g: conferir_login(g[1], BASE + g[12]), jogos):
            anotar("Login", *r)
    for p in paginas_finais:
        conferir_pagina(*p)

    st, txt = baixar(BASE + "/sitemap.xml")
    try:
        locs = {e.text.strip() for e in ET.fromstring(txt).iter() if e.tag.endswith("loc") and e.text} if st == 200 else set()
        if st != 200:
            raise ValueError(f"respondeu {st or 'erro de rede'}")
        fora = [g[1] for g in jogos if not any(l.startswith(f"{BASE}/{g[0]}/") for l in locs)]
        anotar("Páginas", "Sitemap", not fora, ("jogos fora do sitemap: " + ", ".join(fora)) if fora else f"{len(locs)} endereços")
    except Exception as e:
        anotar("Páginas", "Sitemap", False, str(e))

    for nome, url in EXTERNOS:
        st, _ = baixar_script(url)
        anotar("Páginas", nome, st == 200, url if st == 200 else f"{url} respondeu {st or 'erro de rede'}")

    sb, chave = os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_CHAVE")
    if sb and chave:
        cab = {"apikey": chave, "Content-Type": "application/json"}
        st, txt = baixar(sb + "/rest/v1/rpc/saude", "POST", b"{}", cab)
        if st != 200:
            anotar("Banco", "Função saude", False, f"respondeu {st or 'erro de rede'}")
        else:
            r = json.loads(txt)
            erros = r.get("erros_24h", 0)
            recentes = r.get("erros_recentes", [])
            # o filtro usa o texto original; daqui para a frente só circula o texto neutro
            reais = [neutro(e) for e in recentes if not ruido(e)]
            recentes = [neutro(e) for e in recentes]
            ignorados = len(recentes) - len(reais)
            # a função lista no máximo 5 erros diferentes; com 5 listados pode haver outros não vistos
            ok = erros == 0 or (not reais and len(recentes) < 5)
            if erros == 0:
                det = f"{r.get('eventos_24h', 0)} eventos, nenhum erro"
            elif ok:
                det = f"nenhum erro dos jogos ({ignorados} aviso(s) do navegador ignorado(s): " + "; ".join(recentes) + ")"
            else:
                det = f"{erros} erro(s): " + "; ".join(reais or recentes) + (f" (+{ignorados} do navegador, ignorado(s))" if reais and ignorados else "")
            anotar("Banco", "Erros dos jogos nas últimas 24 h", ok, det)
            # volume fora do comum: alguém enchendo a tabela de métricas de propósito, ou um jogo gravando em laço
            n = r.get("eventos_24h", 0)
            anotar("Banco", "Volume de métricas nas últimas 24 h", n < LIMITE_EVENTOS, f"{n} eventos (aviso a partir de {LIMITE_EVENTOS})")
        st, txt = baixar(sb + "/rest/v1/certificado_cursos?select=jogo&ativo=eq.true", "GET", None, cab)
        ok = st == 200 and txt.strip().startswith("[") and len(json.loads(txt)) > 0
        anotar("Banco", "Cursos com certificado", ok, (f"{len(json.loads(txt))} cursos" if ok else f"respondeu {st or 'erro de rede'}"))
        st, txt = baixar(sb + "/auth/v1/settings", "GET", None, cab)
        ext = json.loads(txt).get("external", {}) if st == 200 else {}
        ligados = [n for n, p in (("Google", "google"), ("GitHub", "github"), ("Microsoft", "azure")) if ext.get(p)]
        anotar("Login", "Provedores ligados", bool(ligados), ", ".join(ligados) if ligados else f"nenhum provedor ligado (resposta {st or 'erro de rede'})")
        conferir_rls(sb, cab)

    rever_falhas(conferencias)
    falhas = [r for r in resultados if not r[2]]
    linhas = ["## Saúde da coleção Code Fauna", "",
              f"{len(resultados) - len(falhas)} de {len(resultados)} conferências ok." + (" **Falhou:** " + ", ".join(r[1] for r in falhas) if falhas else ""),
              "", "| | Grupo | O quê | Detalhe |", "|---|---|---|---|"]
    linhas += [f"| {'✅' if ok else '❌'} | {gr} | {no} | {de.replace('|', '/')} |" for gr, no, ok, de in resultados]
    # resumo da execução no GitHub e, se pedido, num arquivo para o aviso na issue de status
    for destino in (os.environ.get("GITHUB_STEP_SUMMARY"), os.environ.get("SAUDE_RESUMO")):
        if destino:
            with open(destino, "a", encoding="utf-8") as f:
                f.write("\n".join(linhas) + "\n")
    for gr, no, ok, de in falhas:
        print(f"::error title={no}::{de}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
