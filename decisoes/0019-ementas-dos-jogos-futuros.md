# 0019 · Ementa pública para os jogos que ainda só têm GDD

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, que os cursos da coleção ganhassem páginas de ementa)
- **Produtos afetados:** página da coleção (`/code-fauna/ementa/`), os 16 jogos só com GDD (Ant.api, Gecko.test, Heron.arch, Koala.app, Raccoon.ml, Axolotl.dl, Orca.ml, Elephant.gov, Falcon.cloud, Firefly.ino, Owl.bi, Chameleon.product, Lynx.ai, Honeybee.auto, Capybara.digital, Otter.ops)

## Situação anterior

A decisão 0012 guardou os jogos que só têm GDD "sem página própria nem ementa": na página da coleção, eles aparecem só como cartões pequenos, sem link, em "O que vem aí". Os repositórios deles são privados e não têm site.

## Decisão

1. **Todo curso da coleção tem uma ementa pública.** Os jogos que ainda só têm GDD ganham a ementa aqui no hub, em `/code-fauna/ementa/<slug>/`, com o selo **Em breve** e o aviso de que o curso ainda não está no ar e de que a ementa pode mudar até o lançamento.
2. **A ementa sai do GDD, sem inventar conteúdo.** `ferramentas/gerar_ementas_futuras.py` lê `docs/gdd/<slug>.md` (por `ferramentas/gdd_ementa.py`, que entende os dois formatos de GDD) e escreve as páginas: resumo, sobre o curso, para quem é, os mundos com a competência (e a missão prática, quando o GDD traz), como funciona, a missão de exemplo, o projeto final e o primeiro lote. Cores, ícone, área e resumo vêm dos mesmos dados dos cartões de "O que vem aí" (`FUTUROS` em `ferramentas/gerar_pagina.py`).
3. **Bilíngue.** A versão em inglês traz o resumo, os mundos e as competências (tradução em `ferramentas/ementa_en.txt`); a missão de exemplo e o projeto final ficam no GDD em português, e a página diz isso.
4. **Índice.** `/code-fauna/ementa/` lista todas as ementas dos jogos que vêm aí.
5. **Padrões da coleção:** botão "< Code Fauna" no topo, antes da marca; troca PT/EN; CSP sem script inline; dados estruturados `Course`; teste de acessibilidade (axe, WCAG 2.2 AA) em computador, celular e 320 px no CI (`testes/acessibilidade-ementas.mjs`), que também confere se as páginas estão atualizadas com os GDDs.
6. **GDD atualizado = ementa atualizada.** Quem trocar um GDD em `docs/gdd/` roda o gerador no mesmo PR (o CI falha se esquecer). Se a quantidade de mundos mudar, a lista em inglês precisa acompanhar.

## Consequências

- O que a decisão 0012 dizia sobre "sem página própria nem ementa" deixa de valer para a ementa; os jogos continuam **sem desenvolvimento** e sem repositório público.
- Quando um desses jogos começar a ser desenvolvido, ele entra em `EM_DESENVOLVIMENTO` no gerador, a ementa passa para o repositório do próprio jogo (`/<slug>/ementa/`) e a página daqui é trocada por um redirecionamento, para não quebrar links.
- Os cartões de "O que vem aí" podem ganhar o link "Ver ementa" num PR separado, depois que os PRs de lançamento em aberto entrarem (evita conflito no `index.html` gerado).
- As URLs novas devem entrar no sitemap do site pessoal.

## Revisão de 13/12/2026: cada jogo ganha o próprio site de ementa

- **Situação:** aprovada por Yury Cavalcante, que achou a ementa do hub simples demais e pediu sites bonitos, no nível da página do Mantis.sec.
- **O que muda:** cada um dos 16 jogos só com GDD tem agora um site de ementa no próprio repositório, em `yucavalcante.com/<slug>/`, com a identidade do jogo (paleta e fontes do GDD, mascote animado em SVG, fundo, personagens e missão de exemplo), em português e inglês, botão "< Code Fauna" no topo, botão para pausar animações e auditoria de acessibilidade (axe, WCAG 2.2 AA) no CI de cada repositório.
- **Motor comum:** `conteudo/site.json` (textos), `conteudo/arte/*.svg` (arte), `css/tema.css` (identidade) e `scripts/gerar.py`, que gera o `index.html` (o CI confere com `--conferir`). A primeira versão de cada site está no PR 1 do repositório do jogo.
- **No hub:** `SITE_PROPRIO` em `ferramentas/gerar_pagina.py` lista os jogos com site próprio. Os cartões de "O que vem aí" ganham o link "Ver ementa" para o site do jogo (substitui o PR 58), e o índice `/code-fauna/ementa/` aponta direto para cada site. As páginas antigas `/code-fauna/ementa/<slug>/` viram redirecionamentos (com `canonical` para o site novo e `noindex`), para não quebrar links.
- **Para ir ao ar:** os repositórios são privados; cada um precisa ficar público e ter o Pages ligado em main / raiz. Este PR só deve entrar depois disso, senão os links levam a uma página 404.
- **Quando o jogo começar:** o site de ementa vai para `/<slug>/ementa/` no mesmo repositório e a raiz passa a ser o jogo (modelo Coral/Silk). As URLs novas devem entrar no sitemap do site pessoal.
