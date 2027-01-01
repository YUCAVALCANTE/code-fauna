#!/usr/bin/env python3
"""Testa o próprio verificador (ferramentas/seguranca.py) e a limpeza de texto da Saúde (ferramentas/saude.py).
Cada caso ruim tem de ser barrado e cada caso bom tem de passar. Uso: python3 testes/seguranca_teste.py"""
import os, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
FER = os.path.join(AQUI, "..", "ferramentas")
WF = "name: x\non: pull_request\npermissions:\n  contents: read\njobs:\n  a:\n    runs-on: ubuntu-latest\n    steps:\n"
CSP = '<html><head><meta http-equiv="Content-Security-Policy" content="%s"></head></html>'
W = ".github/workflows/x.yml"
CASOS = [  # (nome, arquivo, conteúdo, trecho esperado na mensagem ou None se tem de passar)
    ("workflow bom", W, WF + "      - uses: actions/checkout@v7\n", None),
    ("terceiro com commit", W, WF + "      - uses: alguem/acao@" + "a" * 40 + "\n", None),
    ("terceiro sem commit", W, WF + "      - uses: alguem/acao@v2\n", "ação de terceiros"),
    ("pull_request_target", W, WF.replace("pull_request", "pull_request_target"), "pull_request_target"),
    ("sem permissions", W, WF.replace("permissions:\n  contents: read\n", ""), "sem 'permissions:'"),
    ("write-all", W, WF.replace("permissions:\n  contents: read", "permissions: write-all"), "write-all"),
    ("título no comando", W, WF + "      - run: echo ${{ github.event.pull_request.title }}\n", "texto de fora"),
    ("título no bloco", W, WF + "      - run: |\n          echo ${{ github.head_ref }}\n", "texto de fora"),
    ("título por env", W, WF + "      - env:\n          T: ${{ github.event.issue.title }}\n        run: echo \"$T\"\n", None),
    ("CSP boa", "index.html", CSP % "default-src 'self'; script-src 'self'", None),
    ("unsafe-inline", "index.html", CSP % "default-src 'self'; script-src 'self' 'unsafe-inline'", "unsafe-inline"),
    ("prévia isolada", "previa.html", CSP % "default-src 'none'; script-src 'self' 'unsafe-inline'", None),
    ("CDN inteira", "index.html", CSP % "default-src 'self'; script-src 'self' https://cdn.jsdelivr.net; img-src 'self'", "CDN inteira"),
    ("CDN com caminho", "index.html", CSP % "default-src 'self'; script-src 'self' https://cdn.jsdelivr.net/pyodide/v0.27.2/", None),
]
falhas = 0
for nome, arq, texto, espera in CASOS:
    with tempfile.TemporaryDirectory() as d:
        alvo = os.path.join(d, arq)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8") as f:
            f.write(texto)
        amb = {k: v for k, v in os.environ.items() if k != "GITHUB_ACTIONS"}
        r = subprocess.run([sys.executable, os.path.join(FER, "seguranca.py"), d], capture_output=True, text=True, env=amb)
    ok = (r.returncode == 0) if espera is None else (r.returncode == 1 and espera in r.stdout)
    falhas += not ok
    print("OK   " if ok else "FALHA", nome, "" if ok else r.stdout + r.stderr)
sys.path.insert(0, FER)
from saude import neutro
ruim = "py: oi @alguem\n::error::x [clique](https://ruim.exemplo/a) <img src=x> www.ruim.exemplo ![a](b) #12"
s = neutro(ruim)
ok = not any(c in s for c in "@[]()<>#!\n`*") and "://" not in s and "::" not in s and "www." not in s and len(neutro("a" * 999)) <= 161
falhas += not ok
print("OK   " if ok else "FALHA", "texto neutro:", s)
sys.exit(1 if falhas else 0)
