# 0031 · Coleção com 39 jogos: seis jogos novos

- **Data:** 22/12/2026
- **Situação:** aprovada por Yury Cavalcante em 22/12/2026
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`

## Contexto

O portfólio oficial tinha 33 jogos: 23 Core Learning Games em cinco trilhas e 10 Studio Experiences ([decisão 0013](0013-portfolio-oficial-cinco-trilhas.md)). Em 22/12/2026 o autor enviou os GDDs conceituais de seis jogos novos, guardados em `docs/gdd/` (PR 102).

## Decisão

Os seis entram no portfólio oficial, que passa a ter **39 jogos: 27 Core Learning Games e 12 Studio Experiences**.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 34 | Weaver.hub | Core | 02 · Engenharia de software | GitHub, versionamento e colaboração | Pássaro tecelão | Stop motion de palha, fibras e barro |
| 35 | Armadillo.ts | Core | 02 · Engenharia de software | TypeScript e React | Tatu-bola | Vitral artesanal |
| 36 | Turtle.geo | Core | 03 · Dados e IA | Geoespacial com Python | Tartaruga marinha | Xilogravura de cordel |
| 37 | Meerkat.bot | Core | 03 · Dados e IA | Aplicações de IA, RAG, ferramentas e agentes | Suricato | Serigrafia |
| 38 | Bowerbird.viz | Studio | fora das trilhas | Visualização de dados | Bowerbird | Objetos reais fotografados de cima |
| 39 | Centipede.chain | Studio | fora das trilhas | Blockchain e registros distribuídos | Centopeia | Painel de azulejos azuis e brancos |

### Numeração

Os 33 jogos anteriores mantêm o número (01 a 23 Core, 24 a 33 Studio), porque ele já aparece em pôsteres, ementas, README e no site. Os novos continuam a contagem, de 34 a 39. Por isso, dentro das trilhas, os números não seguem mais a ordem do percurso: a posição na trilha é que indica a ordem sugerida.

### Posição nas trilhas

- **Trilha 02:** Armadillo.ts logo depois do Silk.web (TypeScript e React vêm depois de HTML, CSS e JavaScript); Weaver.hub no fim da trilha.
- **Trilha 03:** Turtle.geo depois do Beaver.flow; Meerkat.bot depois do Orca.ml, antes do Elephant.gov.

### Pré-requisitos

Meerkat.bot, Turtle.geo e Armadillo.ts têm um teste curto de entrada sem cadeado: quem não passar recebe a indicação do jogo que ajuda (Python básico do Coral.py, no caso do Meerkat e do Turtle), mas pode seguir. Nenhum jogo da coleção é travado por outro.

## O que fica para depois

- Os seis **não** começam a ser desenvolvidos agora: não têm repositório, página do jogo nem site de ementa. Cada um ganha decisão própria quando começar, como nas decisões 0014 a 0023.
- Na página da coleção aparecem como pôster "Em breve", sem link, com ícone provisório em `img/jogos/futuros/`. A gravura do pôster vem quando o jogo começar.
- A ementa pública do hub (decisão 0019) só sai quando o GDD tiver a tabela de mundos que o gerador lê; os seis GDDs listam os mundos em seções, então ainda não geram página.
