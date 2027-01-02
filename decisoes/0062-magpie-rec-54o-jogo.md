# 0062 · Magpie.rec: 54º jogo, na trilha Inteligência artificial

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Parrot.copy e o Rat.rl; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

Recomendação está em loja, música, vídeo, notícia e vaga de emprego, e a coleção só a citava de passagem. É um dos usos de IA que mais mexem com o dia a dia e um dos menos explicados.

O número 54 foi combinado antes, porque o Parrot.copy (53), o Rat.rl (55) e o Bat.a11y (56) estavam em desenvolvimento ao mesmo tempo. Cada um entra quando fica pronto (mesma regra da [decisão 0044](0044-sloth-invest-46o-jogo.md)). As decisões 0061 e 0063 ficam reservadas para o Parrot.copy e o Rat.rl.

## Decisão

O Magpie.rec sai da próxima leva ([decisão 0043](0043-proxima-leva-ia-e-dados.md)) e entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 54 | Magpie.rec | Core | 05 · Inteligência artificial | Sistemas de recomendação | Pega-rabuda (Magpie) | Capas de disco de vinil |

- **Posição na trilha 05:** terceiro, depois do Lyrebird.nlp e antes do Axolotl.dl. Usa a ideia de treino e teste do Raccoon.ml e a de texto virar número do Lyrebird.nlp. Não exige nenhum dos dois; pede Python básico.
- **Fronteira:** o Starling.vec ensina a guardar e buscar vetores; o Raccoon.ml, a prever e agrupar. O Magpie.rec ensina a escolher o que mostrar a cada pessoa e a medir se a escolha foi útil e justa. Não ensina a prender a atenção de ninguém.
- **Dados próprios:** 96 discos, 600 ouvintes e 26 semanas de escutas inventados por código, com semente fixa. O MovieLens aparece só como link, porque a licença não deixa redistribuir.
- **Python de verdade:** os exercícios rodam no navegador com Pyodide e numpy. Surprise, implicit e PyTorch ficam em três cadernos do Colab, que não contam para o certificado.

## Processo

Passou por uma revisão de conteúdo de sistemas de recomendação e pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. Os apontamentos foram corrigidos e conferidos de novo.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, Oficina livre, ementa, aulas, três cadernos do Colab e certificado (código `rec`, sigla `MGP`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 05.
- **Próxima leva:** perde um jogo.
- **GDD:** cópia em [docs/gdd/magpie-rec.md](../docs/gdd/magpie-rec.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Em aberto:** os cadernos foram executados fora do Colab, mas não dentro dele, e a leitura por uma pessoa da área ainda não foi feita.
