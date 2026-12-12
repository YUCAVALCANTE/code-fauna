# 0012 · Coleção planejada com 31 jogos e oito GDDs guardados sem desenvolvimento

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante (enviou os oito GDDs conceituais v1.0 e definiu que, por enquanto, os jogos ganham só o repositório)
- **Produtos afetados:** Octopus.alg, Ant.api, Gecko.test, Orca.ml, Bison.sys, Falcon.cloud, Chameleon.product e Owl.bi (novos); planejamento da coleção

## Situação anterior

A coleção tinha onze jogos principais (documento mestre v2.0 e decisão 0011) e uma Studio Experience, o Morpho.ux (decisão 0008). Não havia um número total planejado para a coleção.

## Decisão

1. **A coleção está planejada com 31 jogos no total.** Os que ainda não têm GDD virão aos poucos; cada um entra com o GDD em `docs/gdd/`.
2. **Oito GDDs conceituais (v1.0, dezembro de 2026) ficam guardados no hub**, em markdown em `docs/gdd/` e com o `.docx` original em `docs/gdd/originais/`. O histórico do Git é o registro das versões (veja `docs/gdd/README.md`).
3. **Esses oito jogos não serão desenvolvidos agora.** Cada um ganha só um repositório privado com README e as licenças da decisão 0009 (AGPL-3.0 no código, CC BY-NC-SA 4.0 no conteúdo e na arte).
4. **Sem página por enquanto.** Eles não entram na página /code-fauna/, no site pessoal, nas trilhas nem no roadmap até que o desenvolvimento comece; aí cada um ganha sua própria decisão, como as 0010 e 0011.

| Jogo | Tema | Mascote e cenário | Categoria no GDD | Repositório |
|---|---|---|---|---|
| Octopus.alg | Algoritmos e estruturas de dados | Polvo · Labirinto de Oito Braços | Core Learning Games | octopus-alg |
| Ant.api | Back-end, APIs e integração de serviços | Formiga · Colônia Atlas | Core Learning Games | ant-api |
| Gecko.test | Qualidade e testes de software | Lagartixa · Instituto Prisma | Core Learning Games | gecko-test |
| Orca.ml | Engenharia de IA, MLOps e LLMOps | Orca · Estação Pelágica | Core Learning Games | orca-ml |
| Bison.sys | Arquitetura de computadores e sistemas digitais | Bisão · Oficina Sílex | Core Learning Games | bison-sys |
| Falcon.cloud | Cloud computing e sistemas distribuídos | Falcão · Arquipélago Cirrus | Core Learning Games | falcon-cloud |
| Chameleon.product | Gestão de produtos digitais e experimentação | Camaleão · Estúdio Prisma | Studio Experiences | chameleon-product |
| Owl.bi | Business Intelligence e visualização | Coruja · Observatório Mercúrio | Studio Experiences | owl-bi |

## Alternativas consideradas

1. **Criar a página da ementa de cada um agora**, como Mole.sql e Tern.net. Adiada pelo autor: dá trabalho e os jogos não serão desenvolvidos tão cedo.
2. **Guardar só os GDDs, sem repositório.** Descartada: o repositório reserva o nome e já nasce com as licenças certas.

## Impactos

- **Documento mestre:** não muda. A contagem da coleção continua 11 + Morpho.ux até algum destes jogos começar a ser desenvolvido.
- **Página /code-fauna/ e site pessoal:** não mudam.
- **Pontos em aberto para quando cada jogo começar:** revisar a categoria (dois GDDs se declaram Studio Experiences), conferir nomes repetidos de cenários (Instituto Prisma no Gecko.test e Estúdio Prisma no Chameleon.product) e definir a posição nas trilhas.

## Validação

Os oito GDDs aparecem em `docs/gdd/` com o `.docx` em `docs/gdd/originais/`, e os oito repositórios existem, privados, com README, `LICENSE` e `LICENSE-CONTEUDO`.
