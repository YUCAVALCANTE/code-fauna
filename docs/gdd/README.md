# GDDs da Code Fauna

Esta pasta guarda o Game Design Document (GDD) de cada jogo, em markdown, para ler direto no GitHub.

- `<jogo>.md`: o GDD convertido para markdown (por exemplo, `octopus-alg.md`).
- `originais/<jogo>.docx`: o arquivo Word original enviado pelo autor, quando existe.
- `img/<jogo>/`: imagens extraídas do GDD, quando ele tem figuras.

## Como atualizar um GDD

1. O autor envia a versão nova do `.docx`.
2. O `.docx` substitui o anterior em `originais/` (mesmo nome) e o markdown é gerado de novo no mesmo arquivo:

   ```sh
   pandoc -t gfm --wrap=none --extract-media=docs/gdd/img/<jogo> docs/gdd/originais/<jogo>.docx -o docs/gdd/<jogo>.md
   ```

3. A mudança entra por um PR próprio, com a versão nova no título (por exemplo, "GDD do Octopus.alg v1.1").

## Acréscimos depois do original

Quando um jogo ganha conteúdo novo, o acréscimo entra direto no markdown, com uma nota no topo e uma decisão. O `.docx` em `originais/` continua como o autor enviou. Antes de gerar o markdown de novo a partir de um `.docx`, confira se a versão nova já traz os acréscimos, para não perdê-los. Estão nesse caso: Meerkat.bot, Octopus.alg e Honeybee.auto.

## Versões

O histórico do Git é o registro das versões: cada atualização é um commit no mesmo arquivo, sem cópias como `v1`, `v2` na pasta. Para ver como um GDD era antes, abra o arquivo no GitHub e use **History**, ou rode `git log -p docs/gdd/<jogo>.md`. A versão escrita na capa do próprio GDD diz qual é a atual.

Mudanças de escopo, arquitetura ou identidade que uma versão nova trouxer também ganham uma decisão em [`decisoes/`](../../decisoes/README.md).

## Jogos com GDD e ainda sem desenvolvimento

Octopus.alg, Bison.sys, Falcon.cloud, Axolotl.dl, Raccoon.ml, Elephant.gov, Firefly.ino, Owl.bi, Fox.fin, Honeybee.auto, Penguin.money e Squirrel.sheet têm só o GDD conceitual e um repositório privado reservado. Ainda não têm página própria: na página da coleção aparecem só como cartões pequenos em "O que vem aí", sem link (veja a [decisão 0012](../../decisoes/0012-colecao-planejada-com-31-jogos.md)).

## Jogos que entraram na coleção em 22/12/2026

Weaver.hub, Armadillo.ts, Turtle.geo e Meerkat.bot (Core Learning Games) e Bowerbird.viz e Centipede.chain (Studio Experiences) entraram no portfólio oficial com a [decisão 0031](../../decisoes/0031-colecao-com-39-jogos.md), com os números 34 a 39. Cada um tem repositório e site da ementa; os que já têm o jogo no ar aparecem na página da coleção com "Jogar agora".

Termite.cicd (Core Learning Game, nº 40) entrou com a [decisão 0032](../../decisoes/0032-colecao-com-40-jogos.md). Já tem repositório e site da ementa; o GDD também fica em `docs/gdd/` do [repositório do jogo](https://github.com/YUCAVALCANTE/termite-cicd), e as duas cópias mudam juntas.

Bear.price (Studio Experience, nº 41) entrou em 29/12/2026 com a [decisão 0038](../../decisoes/0038-bear-price-41o-jogo.md) e já nasceu com o jogo completo.

Collie.dev (Core Learning Game, nº 42) entrou em 29/12/2026 com a [decisão 0039](../../decisoes/0039-collie-dev-42o-jogo.md) e já nasceu com o jogo completo.

Eel.grid (Core Learning Game, nº 43) entrou em 29/12/2026 com a [decisão 0040](../../decisoes/0040-eel-grid-43o-jogo.md) e já nasceu com o jogo completo.

Starling.vec (Core Learning Game, nº 44) entrou em 29/12/2026 com a [decisão 0042](../../decisoes/0042-starling-vec-44o-jogo.md) e já nasceu com o jogo completo.

Sloth.invest (Studio Experience, nº 46) entrou em 29/12/2026 com a [decisão 0044](../../decisoes/0044-sloth-invest-46o-jogo.md) e já nasceu com o jogo completo.

Hedgehog.risk (Studio Experience, nº 48) entrou em 29/12/2026 com a [decisão 0045](../../decisoes/0045-hedgehog-risk-48o-jogo.md) e já nasceu com o jogo completo.

Platypus.bio (Core Learning Game, nº 47) entrou em 29/12/2026 com a [decisão 0046](../../decisoes/0046-platypus-bio-47o-jogo.md) e já nasceu com o jogo completo.

Cat.q (Core Learning Game, nº 45) entrou em 29/12/2026 com a [decisão 0047](../../decisoes/0047-cat-q-45o-jogo.md) e já nasceu com o jogo completo.

Peacock.r (Core Learning Game, nº 49) entrou em 30/12/2026 com a [decisão 0050](../../decisoes/0050-peacock-r-49o-jogo.md) e já nasceu com o jogo completo.

Pangolin.db (Core Learning Game, nº 50) entrou em 02/01/2027 com a [decisão 0058](../../decisoes/0058-pangolin-db-50o-jogo.md) e já nasceu com o jogo completo.

Groundhog.cast (Core Learning Game, nº 51) entrou em 02/01/2027 com a [decisão 0059](../../decisoes/0059-groundhog-cast-51o-jogo.md) e já nasceu com o jogo completo.

Lyrebird.nlp (Core Learning Game, nº 52) entrou em 02/01/2027 com a [decisão 0060](../../decisoes/0060-lyrebird-nlp-52o-jogo.md) e já nasceu com o jogo completo.

Parrot.copy (Studio Experience, nº 53) entrou em 02/01/2027 com a [decisão 0061](../../decisoes/0061-parrot-copy-53o-jogo.md) e já nasceu com o jogo completo.

Magpie.rec (Core Learning Game, nº 54) entrou em 02/01/2027 com a [decisão 0062](../../decisoes/0062-magpie-rec-54o-jogo.md) e já nasceu com o jogo completo.

Rat.rl (Core Learning Game, nº 55) entrou em 02/01/2027 com a [decisão 0063](../../decisoes/0063-rat-rl-55o-jogo.md) e já nasceu com o jogo completo.

Bat.a11y (Studio Experience, nº 56) entrou em 02/01/2027 com a [decisão 0064](../../decisoes/0064-bat-a11y-56o-jogo.md) e já nasceu com o jogo completo.
