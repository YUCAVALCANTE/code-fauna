# 0033 · Seis trilhas e coleção fechada em 40 jogos

- **Data:** 23/12/2026
- **Situação:** aprovada por Yury Cavalcante em 23/12/2026
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, site pessoal e README do perfil

## Contexto

Com a entrada dos jogos 34 a 40 ([decisões 0031](0031-colecao-com-39-jogos.md) e [0032](0032-colecao-com-40-jogos.md)), as cinco trilhas da [decisão 0013](0013-portfolio-oficial-cinco-trilhas.md) ficaram desequilibradas:

- a trilha 02 (Engenharia de software) tinha 10 jogos, e no computador as paradas se encostavam e os nomes eram cortados;
- a trilha 03 (Dados e IA) tinha 9 jogos;
- a trilha 05 (Eletrônica) tinha um jogo só.

O autor decidiu também fazer uma pausa: **a coleção fica em 40 jogos, sem novos jogos por enquanto**, e pediu o redesenho das trilhas.

## Decisão

1. **A coleção fica fechada em 40 jogos (28 Core e 12 Studio).** Os números não mudam: cada jogo continua com o seu número do portfólio.
2. **Os 28 Core passam a ficar em seis trilhas, com no máximo seis jogos cada.** A ordem dentro de cada trilha é a ordem sugerida:

| Trilha | Nome | Fundo | Jogos |
|---|---|---|---|
| 01 | Fundamentos computacionais | Céu noturno | 01 Octopus.alg, 02 Nautilus.math, 03 Finch.stat, 04 Bison.sys |
| 02 | Programação | Floresta | 05 Coral.py, 06 Silk.web, 35 Armadillo.ts, 07 Hermit.rs, 08 Ant.api, 11 Koala.app |
| 03 | Engenharia de software (nova) | Savana dourada (nova) | 34 Weaver.hub, 09 Gecko.test, 10 Heron.arch, 40 Termite.cicd |
| 04 | Dados | Oceano | 12 Sepia.lab, 13 Mole.sql, 14 Beaver.flow, 36 Turtle.geo, 18 Elephant.gov |
| 05 | Inteligência artificial | Clareira de Lúmen | 15 Raccoon.ml, 16 Axolotl.dl, 17 Orca.ml, 37 Meerkat.bot · combina com 28 Lynx.ai |
| 06 | Infraestrutura, segurança e dispositivos | Campo ao entardecer | 19 Raven.sh, 20 Tern.net, 21 Mantis.sec, 22 Falcon.cloud, 23 Firefly.ino |

3. **Por que assim:**
   - **Programação** junta as linguagens e o que se constrói com elas (web, tipos, Rust, APIs e app no celular).
   - **Engenharia de software** junta o trabalho em equipe e a qualidade: colaboração no GitHub, testes, arquitetura e entrega contínua. O Termite.cicd fecha a trilha como projeto integrador, como na decisão 0032.
   - **Dados** e **Inteligência artificial** se separam, porque juntas passavam de nove jogos. O Lynx.ai (Studio) aparece como "Combina com" na trilha de IA, sem sair do Studio.
   - **Infraestrutura** ganha o Firefly.ino: o circuito e a IoT são o último elo, do terminal à nuvem e ao objeto conectado. Assim, nenhuma trilha fica com um jogo só.
4. **Nova cena:** a trilha 03 ganha a "Savana dourada", com acácias-guarda-chuva, cupinzeiros-catedral, sol alto e capim em tufos. Antes de publicar, a seção passou pela revisão de um crítico de arte que olhou só as capturas no computador e no celular. Por causa dessa revisão também mudaram outras cenas:
   - a clareira da trilha 05 perdeu as linhas de circuito soltas;
   - o gráfico da trilha temática ganhou eixos e saiu de trás dos textos;
   - o capim do entardecer virou tufos;
   - as estrelas saíram de perto dos nomes.
5. **Trilha temática Matemática e Finanças ([decisão 0021](0021-trilha-tematica-matematica-e-financas.md)):** não muda.

## Alternativas consideradas

- **Manter cinco trilhas e só apertar a trilha 02.** Descartada: com 10 paradas os nomes não cabem no computador, e a trilha 05 continuaria com um jogo só.
- **Sete trilhas, mantendo Eletrônica separada.** Descartada: Eletrônica continuaria com um único jogo.

## Como voltar atrás

Tudo está nos dados `TRACKS`, `RESUMO`, `THEME` e `_ICON` de `ferramentas/gerar_pagina.py` e em `css/code-fauna.css`. Reverter o PR desta decisão volta às cinco trilhas da decisão 0013 (com os jogos 34 a 40 como nas decisões 0031 e 0032). Depois de reverter, é só rodar `python3 ferramentas/gerar_pagina.py`. Os números dos jogos não mudam em nenhum dos dois casos.
