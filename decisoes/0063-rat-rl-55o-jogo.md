# 0063 · Rat.rl: 55º jogo, na trilha Inteligência artificial

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Parrot.copy e o Magpie.rec; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

A trilha de IA ensinava a aprender com exemplos prontos. Faltava o terceiro jeito de aprender: tentar, receber uma recompensa e mudar de ideia. É ele que está por trás de robôs que andam, de programas que jogam Go e do ajuste dos assistentes com a preferência das pessoas.

O número 55 já estava combinado. Cada jogo entra quando fica pronto, e por isso a contagem de jogos pode ficar menor que o último número (mesma regra da [decisão 0044](0044-sloth-invest-46o-jogo.md)). As decisões 0061 e 0062 são do Parrot.copy (53) e do Magpie.rec (54).

## Decisão

O Rat.rl sai da próxima leva ([decisão 0043](0043-proxima-leva-ia-e-dados.md)) e entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 55 | Rat.rl | Core | 05 · Inteligência artificial | Aprendizado por reforço | Rato (Rat) | Mesa de pinball |

- **Posição na trilha 05:** depois do Axolotl.dl e antes do Orca.ml. O DQN e o PPO usam redes neurais, que o Axolotl.dl explica. Não exige nenhum dos dois; pede Python básico.
- **Fronteira:** o Raccoon.ml aprende com tabelas de exemplos; o Axolotl.dl, com redes; o Magpie.rec recomenda. O Rat.rl ensina a decidir em sequência e a desenhar a recompensa.
- **O que roda na hora:** bandits, iteração de valor, Monte Carlo, SARSA, Q-learning, Dyna-Q, REINFORCE e MCTS rodam no aparelho da pessoa. As redes do DQN e do PPO foram treinadas antes, em cinco sementes por configuração, e o jogo avisa isso na tela.
- **Sem aposta:** o fliperama não tem dinheiro, ficha comprada nem prêmio por sorte.

## Processo

Passou pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. O conteúdo teve também uma revisão técnica de aprendizado por reforço.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, oficina livre, ementa, aulas, dois cadernos do Colab e certificado (código `rl`, sigla `RAT`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 05.
- **Próxima leva:** fica com sete jogos.
- **GDD:** cópia em [docs/gdd/rat-rl.md](../docs/gdd/rat-rl.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** a leitura por uma pessoa da área ainda não foi feita. As missões de DQN e PPO mostram só as curvas; mostrar a bola jogando com a rede boa e com a ruim fica para depois do lançamento.
