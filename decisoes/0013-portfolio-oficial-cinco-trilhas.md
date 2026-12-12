# 0013 · Portfólio oficial: 33 jogos numerados, cinco trilhas e dez Studio Experiences

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante (enviou o portfólio completo com a ordem, a numeração e as trilhas, e pediu para atualizar as trilhas, criando trilha nova com fundo próprio se preciso)
- **Substitui:** os pontos da decisão 0012 que diziam que os jogos futuros não recebem número, não entram nas trilhas e não aparecem no site pessoal
- **Produtos afetados:** página /code-fauna/ (trilhas, numeração, contagens), site pessoal, README do perfil

## Situação anterior

A página mostrava 11 jogos numerados na ordem em que entraram (Nº 01 Coral.py … Nº 11 Finch.stat), três trilhas com portas "comece por um" e o Morpho.ux como "Studio · 01". Os 21 jogos guardados pela decisão 0012 ficavam fora da numeração e das trilhas.

## Decisão

1. **A coleção é o portfólio oficial do autor: 33 jogos, numerados de 01 a 33.** São 23 Core Learning Games, de 01 a 23, em cinco trilhas, e 10 Studio Experiences, de 24 a 33, fora das trilhas.
2. **As cinco trilhas seguem a ordem do portfólio, uma parada por jogo:**

| Trilha | Jogos | Fundo na página |
|---|---|---|
| 01 · Fundamentos computacionais | 01 Octopus.alg, 02 Nautilus.math, 03 Finch.stat, 04 Bison.sys | Céu noturno |
| 02 · Engenharia de software | 05 Coral.py, 06 Silk.web, 07 Hermit.rs, 08 Ant.api, 09 Gecko.test, 10 Heron.arch, 11 Koala.app | Floresta |
| 03 · Dados e inteligência artificial | 12 Sepia.lab, 13 Mole.sql, 14 Beaver.flow, 15 Raccoon.ml, 16 Axolotl.dl, 17 Orca.ml, 18 Elephant.gov | Oceano |
| 04 · Infraestrutura e segurança | 19 Raven.sh, 20 Tern.net, 21 Mantis.sec, 22 Falcon.cloud | Campo ao entardecer |
| 05 · Eletrônica e sistemas embarcados | 23 Firefly.ino | Clareira de Lúmen (trilhas de circuito com pulsos de luz e vaga-lumes, novo) |

3. **Studio Experiences:** 24 Morpho.ux, 25 Owl.bi, 26 Chameleon.product, 27 Fox.fin, 28 Lynx.ai, 29 Squirrel.sheet, 30 Honeybee.auto, 31 Capybara.digital, 32 Otter.ops, 33 Penguin.money.
4. **Jogos que ainda não existem aparecem nas trilhas como "futuro"** (borda pontilhada, sem link para jogo). A parada leva ao cartão do jogo em "O que vem aí". Continuam valendo os outros pontos da 0012: sem página, sem ementa e sem desenvolvimento até uma decisão própria.
5. **Os pôsteres usam o número do portfólio** (por exemplo, Nº 05 Coral.py, Nº 13 Mole.sql, Nº 24 Morpho.ux) e aparecem nessa ordem.

## Alternativas consideradas

1. **Manter três trilhas e pôr os jogos novos como "para ampliar".** Descartada: o portfólio do autor define cinco trilhas e a ordem de cada uma.
2. **Criar uma trilha "Produto e negócios".** Descartada: no portfólio, Chameleon.product, Owl.bi e os demais desse grupo são Studio Experiences, fora das trilhas.

## Impactos

- **Página /code-fauna/:** cinco trilhas com 23 paradas, uma trilha nova (Eletrônica) com fundo próprio, numeração do portfólio nos pôsteres e no canto da capa (Nº 01 — 33), contagens "33 jogos: 23 em cinco trilhas e 10 Studio". Dados em `PORTFOLIO`, `NUM` e `TRACKS`, em `ferramentas/gerar_pagina.py`.
- **Site pessoal e README do perfil:** passam a dizer 33 jogos (23 + 10) e cinco trilhas.
- **Documento mestre:** o texto da v2.0 não muda agora. Quanto a trilhas e numeração, vale esta decisão até uma revisão do mestre.
- **Certificados e repositórios:** não mudam. A numeração é só de apresentação; os slugs continuam os mesmos.

## Validação

A seção Trilhas da página mostra as cinco trilhas na ordem acima, com os fundos indicados, os jogos no ar com borda cheia, os com ementa tracejados e os futuros pontilhados, em PT e EN. Os pôsteres mostram os números do portfólio.
