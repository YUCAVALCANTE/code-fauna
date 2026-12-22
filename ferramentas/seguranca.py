#!/usr/bin/env python3
"""Teste de segurança comum a todos os repositórios da Code Fauna.

Roda no CI de cada jogo (workflow reutilizável .github/workflows/seguranca-comum.yml do hub)
e barra o PR quando encontra:

1. Chave secreta no código: service_role do Supabase, sb_secret_, token do GitHub, chave da AWS,
   chave privada, endereço de banco com senha. A chave publicável (sb_publishable_) é permitida.
2. Tabela sem proteção nos arquivos .sql: toda `create table public.X` precisa de
   `enable row level security` e de pelo menos uma `create policy ... on public.X`;
   nenhuma tabela pode dar update, delete ou all ao anon, nem ter política de update/delete com using (true).
3. Página HTML sem CSP (Content-Security-Policy), ou com CSP frouxa ('unsafe-eval', script-src *).
   Ficam de fora ferramentas/ e testes/, que não são publicadas como páginas do jogo.

Uso: python3 seguranca.py [pasta do repositório]   (padrão: pasta atual)
Guia: docs/seguranca.md no hub.
"""
import base64
import hashlib
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
PULAR_DIR = {".git", "node_modules", "vendor"}
PULAR_HTML = ("ferramentas/", "testes/", "tests/", "test/")

SEGREDOS = [
    (r"sb_secret_[A-Za-z0-9_-]{10,}", "chave secreta do Supabase (sb_secret_)"),
    (r"sbp_[a-f0-9]{30,}", "token de acesso do Supabase (sbp_)"),
    (r"gh[pousr]_[A-Za-z0-9]{30,}", "token do GitHub"),
    (r"github_pat_[A-Za-z0-9_]{30,}", "token do GitHub"),
    (r"AKIA[0-9A-Z]{16}", "chave da AWS"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "chave privada"),
    (r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}", "chave de API (sk-)"),
    (r"postgres(?:ql)?://[^\s:\"'@/]+:[^\s\"'@]{3,}@", "endereço de banco com senha"),
]
JWT = re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.(eyJ[A-Za-z0-9_-]{10,})\.[A-Za-z0-9_-]{10,}")

problemas = []


def rel(p):
    return os.path.relpath(p, RAIZ).replace(os.sep, "/")


def arquivos():
    """Arquivos versionados (git ls-files); fora de um repositório, todos os arquivos da pasta."""
    try:
        saida = subprocess.run(["git", "-C", RAIZ, "ls-files", "-z"], capture_output=True, check=True).stdout
        lista = [os.path.join(RAIZ, f) for f in saida.decode().split("\0") if f]
        if lista:
            return [f for f in lista if not set(rel(f).split("/")) & PULAR_DIR and os.path.isfile(f)]
    except Exception:
        pass
    lista = []
    for raiz, dirs, nomes in os.walk(RAIZ):
        dirs[:] = [d for d in dirs if d not in PULAR_DIR]
        lista += [os.path.join(raiz, n) for n in nomes]
    return lista


def linha_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def conferir_segredos(caminho, texto):
    for padrao, nome in SEGREDOS:
        for m in re.finditer(padrao, texto):
            problemas.append(f"{rel(caminho)}:{linha_de(texto, m.start())}: {nome} no código")
    for m in JWT.finditer(texto):
        p = m.group(1) + "=" * (-len(m.group(1)) % 4)
        try:
            papel = json.loads(base64.urlsafe_b64decode(p)).get("role")
        except Exception:
            continue
        if papel and papel not in ("anon", "authenticated"):
            problemas.append(f"{rel(caminho)}:{linha_de(texto, m.start())}: token JWT com papel '{papel}' no código")


def conferir_sql(textos):
    """textos: {caminho: conteúdo} de todos os .sql do repositório (as regras podem estar em arquivos diferentes)."""
    tudo = "\n".join(re.sub(r"--[^\n]*", "", t) for t in textos.values()).lower()
    for caminho, texto in textos.items():
        limpo = re.sub(r"--[^\n]*", "", texto).lower()
        for m in re.finditer(r"create\s+table\s+(?:if\s+not\s+exists\s+)?(?:public\.)?\"?([a-z0-9_]+)\"?", limpo):
            t = m.group(1)
            if not re.search(rf"alter\s+table\s+(?:if\s+exists\s+)?(?:only\s+)?(?:public\.)?\"?{t}\"?\s+enable\s+row\s+level\s+security", tudo):
                problemas.append(f"{rel(caminho)}:{linha_de(limpo, m.start())}: tabela {t} sem 'enable row level security'")
            if not re.search(rf"create\s+policy\s+(?:\"[^\"]*\"|\S+)\s+on\s+(?:public\.)?\"?{t}\"?\b", tudo):
                problemas.append(f"{rel(caminho)}:{linha_de(limpo, m.start())}: tabela {t} sem nenhuma 'create policy'")
        for m in re.finditer(r"grant\s+([a-z ,]+?)\s+on\s+(?:table\s+)?(?:public\.)?([a-z0-9_]+)\s+to\s+([a-z_, ]+)", limpo):
            privs, tabela, papeis = m.group(1), m.group(2), m.group(3)
            if "anon" in papeis and re.search(r"\b(update|delete|all|truncate)\b", privs):
                problemas.append(f"{rel(caminho)}:{linha_de(limpo, m.start())}: anon recebe '{privs.strip()}' em {tabela}")
        for m in re.finditer(r"create\s+policy[^;]*?\bfor\s+(update|delete|all)\b[^;]*?using\s*\(\s*true\s*\)", limpo):
            problemas.append(f"{rel(caminho)}:{linha_de(limpo, m.start())}: política de {m.group(1)} com using (true) libera tudo")


def conferir_csp(caminho, texto):
    r = rel(caminho)
    if any(r.startswith(p) or f"/{p}" in r for p in PULAR_HTML):
        return
    if re.search(r'http-equiv=["\']refresh["\']', texto, re.I) and not re.search(r"<script", texto, re.I):
        return  # página que só redireciona, sem script
    m = re.search(r'http-equiv=["\']Content-Security-Policy["\'][^>]*content=(?:"([^"]*)"|\'([^\']*)\')', texto, re.I)
    if not m:
        problemas.append(f"{r}: página sem CSP (<meta http-equiv=\"Content-Security-Policy\">)")
        return
    csp = m.group(1) or m.group(2) or ""
    if "'unsafe-eval'" in csp:
        problemas.append(f"{r}: CSP com 'unsafe-eval' (use 'wasm-unsafe-eval' se for WebAssembly)")
    sc = re.search(r"script-src([^;]*)", csp)
    if sc and re.search(r"(^|\s)(\*|https:|http:)(\s|$)", sc.group(1)):
        problemas.append(f"{r}: CSP com script-src aberto demais ({sc.group(1).strip()})")
    if not sc and not re.search(r"default-src", csp):
        problemas.append(f"{r}: CSP sem script-src nem default-src")
    # Script em linha só roda se o hash dele estiver na CSP: confere que nenhum ficou de fora
    # (acontece quando alguém muda o texto do script e esquece de atualizar o hash).
    fonte = (sc.group(1) if sc else (re.search(r"default-src([^;]*)", csp) or [None, ""])[1])
    if "'unsafe-inline'" not in fonte:
        for attrs, corpo in re.findall(r"<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>", texto, re.S | re.I):
            if re.search(r"type=[\"']?(application/ld\+json|application/json|text/template)", attrs, re.I):
                continue
            h = "'sha256-" + base64.b64encode(hashlib.sha256(corpo.encode()).digest()).decode() + "'"
            if h not in fonte:
                problemas.append(f"{r}: script em linha sem o hash na CSP (o navegador vai bloquear): {h}")


def main():
    sqls = {}
    n = 0
    for f in arquivos():
        if os.path.getsize(f) > 5_000_000:
            continue
        try:
            with open(f, encoding="utf-8") as fh:
                texto = fh.read()
        except (UnicodeDecodeError, OSError):
            continue
        n += 1
        conferir_segredos(f, texto)
        if f.endswith(".sql"):
            sqls[f] = texto
        if f.endswith(".html"):
            conferir_csp(f, texto)
    if sqls:
        conferir_sql(sqls)
    if problemas:
        print(f"Segurança: {len(problemas)} problema(s) em {n} arquivos conferidos.")
        for p in problemas:
            print("  -", p)
            if os.environ.get("GITHUB_ACTIONS"):
                arq = p.split(":", 1)[0]
                print(f"::error file={arq},title=Segurança::{p}")
        print("Como corrigir: docs/seguranca.md no repositório code-fauna.")
        return 1
    print(f"Segurança: tudo certo ({n} arquivos, {len(sqls)} .sql).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
