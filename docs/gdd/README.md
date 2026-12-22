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

## Versões

O histórico do Git é o registro das versões: cada atualização é um commit no mesmo arquivo, sem cópias como `v1`, `v2` na pasta. Para ver como um GDD era antes, abra o arquivo no GitHub e use **History**, ou rode `git log -p docs/gdd/<jogo>.md`. A versão escrita na capa do próprio GDD diz qual é a atual.

Mudanças de escopo, arquitetura ou identidade que uma versão nova trouxer também ganham uma decisão em [`decisoes/`](../../decisoes/README.md).

## Jogos com GDD e ainda sem desenvolvimento

Octopus.alg, Ant.api, Gecko.test, Orca.ml, Bison.sys, Falcon.cloud, Axolotl.dl, Raccoon.ml, Elephant.gov, Firefly.ino, Heron.arch, Koala.app, Chameleon.product, Owl.bi, Fox.fin, Capybara.digital, Honeybee.auto, Lynx.ai, Otter.ops, Penguin.money e Squirrel.sheet têm só o GDD conceitual e um repositório privado reservado. Ainda não têm página própria: na página da coleção aparecem só como cartões pequenos em "O que vem aí", sem link (veja a [decisão 0012](../../decisoes/0012-colecao-planejada-com-31-jogos.md)).

## GDDs recebidos em 22/12/2026

Weaver.hub, Armadillo.ts, Turtle.geo e Meerkat.bot (propostos para a coleção principal) e Bowerbird.viz e Centipede.chain (propostos para o Studio) têm só o GDD conceitual guardado aqui. Ainda não fazem parte da coleção oficial de 33 jogos: a entrada deles depende de uma decisão própria em [`decisoes/`](../../decisoes/README.md). Não têm repositório, página nem ementa.
