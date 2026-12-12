# 0012 · Coleção planejada com 33 jogos e GDDs guardados sem desenvolvimento

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante (enviou os GDDs conceituais v1.0 e definiu que, por enquanto, os jogos ganham só o repositório e um cartão pequeno)
- **Revisão de 12/12/2026:** o total passou de 31 para 33 jogos, conforme o portfólio completo do autor (23 Core Learning Games e 10 Studio Experiences), e chegaram mais 13 GDDs.
- **Substituída em parte pela [0013](0013-portfolio-oficial-cinco-trilhas.md):** os jogos futuros agora têm número do portfólio e aparecem nas trilhas como "futuro".
- **Produtos afetados:** os 21 jogos da tabela abaixo (novos); planejamento da coleção

## Situação anterior

A coleção tinha onze jogos principais (documento mestre v2.0 e decisão 0011) e uma Studio Experience, o Morpho.ux (decisão 0008). Não havia um número total planejado para a coleção.

## Decisão

1. **A coleção está planejada com 33 jogos: 23 Core Learning Games e 10 Studio Experiences.** A primeira versão desta decisão dizia 31; o portfólio completo do autor fixou 33. Todos os 33 já têm GDD.
2. **Os 21 GDDs conceituais (v1.0, dezembro de 2026) ficam guardados no hub**, em markdown em `docs/gdd/` e com o `.docx` original em `docs/gdd/originais/`. O histórico do Git é o registro das versões (veja `docs/gdd/README.md`).
3. **Esses 21 jogos não serão desenvolvidos agora.** Cada um ganha só um repositório privado com README e as licenças da decisão 0009 (AGPL-3.0 no código, CC BY-NC-SA 4.0 no conteúdo e na arte).
4. **Sem página própria por enquanto.** Na página /code-fauna/ eles aparecem só numa seção de cartões pequenos, "O que vem aí", abaixo das Studio Experiences, separada em jogos principais e Studio Experiences: nome, lema, ícone e uma linha sobre a ementa, sem link e sem página de ementa. Não recebem número, não entram na contagem dos jogos, nas trilhas, no roadmap nem no site pessoal. Quando o desenvolvimento de um deles começar, ele ganha sua própria decisão, como as 0010 e 0011, e passa a pôster.

| Jogo | Tema | Mascote e cenário | Categoria no portfólio | Repositório |
|---|---|---|---|---|
| Octopus.alg | Algoritmos e estruturas de dados | Polvo · Labirinto de Oito Braços | Core Learning Games | octopus-alg |
| Ant.api | Back-end, APIs e integração de serviços | Formiga · Colônia Atlas | Core Learning Games | ant-api |
| Gecko.test | Qualidade e testes de software | Lagartixa · Instituto Prisma | Core Learning Games | gecko-test |
| Orca.ml | Engenharia de IA, MLOps e LLMOps | Orca · Estação Pelágica | Core Learning Games | orca-ml |
| Bison.sys | Arquitetura de computadores e sistemas digitais | Bisão · Oficina Sílex | Core Learning Games | bison-sys |
| Falcon.cloud | Cloud computing e sistemas distribuídos | Falcão · Arquipélago Cirrus | Core Learning Games | falcon-cloud |
| Axolotl.dl | Deep learning | Axolote | Core Learning Games | axolotl-dl |
| Raccoon.ml | Machine learning clássico | Guaxinim | Core Learning Games | raccoon-ml |
| Elephant.gov | Governança de dados | Elefante | Core Learning Games | elephant-gov |
| Firefly.ino | Arduino, eletrônica e IoT | Vagalume | Core Learning Games | firefly-ino |
| Heron.arch | Arquitetura de software | Garça | Core Learning Games | heron-arch |
| Koala.app | Desenvolvimento mobile | Coala | Core Learning Games | koala-app |
| Chameleon.product | Gestão de produtos digitais e experimentação | Camaleão · Estúdio Prisma | Studio Experiences | chameleon-product |
| Owl.bi | Business Intelligence e visualização | Coruja · Observatório Mercúrio | Studio Experiences | owl-bi |
| Fox.fin | Modelagem financeira e valuation | Raposa · Instituto Meridian | Studio Experiences | fox-fin |
| Capybara.digital | Letramento digital | Capivara | Studio Experiences | capybara-digital |
| Honeybee.auto | Automação de processos | Abelha | Studio Experiences | honeybee-auto |
| Lynx.ai | Uso crítico de IA | Lince | Studio Experiences | lynx-ai |
| Otter.ops | Gestão de projetos e operações | Lontra | Studio Experiences | otter-ops |
| Penguin.money | Educação financeira | Pinguim | Studio Experiences | penguin-money |
| Squirrel.sheet | Planilhas | Esquilo | Studio Experiences | squirrel-sheet |

## Alternativas consideradas

1. **Criar a página da ementa de cada um agora**, como Mole.sql e Tern.net. Adiada pelo autor: dá trabalho e os jogos não serão desenvolvidos tão cedo. No lugar, cartões pequenos que só apresentam o que vem por aí.
2. **Guardar só os GDDs, sem repositório.** Descartada: o repositório reserva o nome e já nasce com as licenças certas.

## Impactos

- **Documento mestre:** não muda. A contagem da coleção continua 11 + Morpho.ux até algum destes jogos começar a ser desenvolvido.
- **Página /code-fauna/:** nova seção "O que vem aí" com 21 cartões pequenos, cada um com `id` igual ao slug para as trilhas apontarem (dados em `FUTUROS`, em `ferramentas/gerar_pagina.py`; ícones em `img/jogos/futuros/`). Trilhas, numeração e contagens da página ficam para a decisão seguinte.
- **Site pessoal:** não muda.
- **Pontos em aberto para quando cada jogo começar:** conferir nomes repetidos de cenários (Instituto Prisma no Gecko.test e no Lynx.ai, Estúdio Prisma no Chameleon.product; Arquivo Atlas no Elephant.gov e Colônia Atlas no Ant.api) e definir a posição nas trilhas.

## Validação

Os 21 GDDs aparecem em `docs/gdd/` com o `.docx` em `docs/gdd/originais/`, a seção "O que vem aí" mostra os 21 cartões sem link, em PT e EN, e os 21 repositórios existem, privados, com README, `LICENSE` e `LICENSE-CONTEUDO`.
