# 0059 · Groundhog.cast: 51º jogo, na trilha Dados

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Pangolin.db e o Lyrebird.nlp; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

A coleção ensinava a analisar o que já aconteceu, mas não a prever o que vem. Previsão de demanda é pedida em comércio, logística, energia e finanças, e costuma ser ensinada pelo modelo, sem dizer se ele ganha de um palpite simples.

O Groundhog.cast entrou na página como ementa ([decisão 0043](0043-proxima-leva-ia-e-dados.md)). Dos três jogos pedidos em 02/01/2027, tem o número 51, combinado antes do [Pangolin.db (50)](0058-pangolin-db-50o-jogo.md) e do [Lyrebird.nlp (52)](0060-lyrebird-nlp-52o-jogo.md) ficarem prontos.

## Decisão

O Groundhog.cast sai da próxima leva e entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 51 | Groundhog.cast | Core | 04 · Dados | Previsão de séries temporais | Marmota (Groundhog) | Livro pop-up |

- **Posição na trilha 04:** quinto, logo depois do Peacock.r. Quem já analisa dados passa a prever; ajuda saber um pouco de Python.
- **Fronteira:** o Finch.stat ensina estatística; o Raccoon.ml, aprendizado de máquina para tabelas. O Groundhog.cast ensina o que muda quando a ordem do tempo importa: testar em várias datas, escolher pela referência certa e dizer o tamanho do erro.
- **Palpite simples primeiro:** todo modelo do jogo é comparado com repetir o último valor ou a última estação, inclusive quando o modelo perde.
- **O que roda na hora:** suavização exponencial, Holt-Winters e as validações rodam no navegador. ARIMA, Prophet e LightGBM foram calculados antes, e o jogo diz isso ao mostrar os números.
- **Dados:** parte das séries é real e parte foi gerada para a aula; cada missão informa qual é o caso.

## Processo

Passou por um especialista de conteúdo e pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. Os apontamentos foram corrigidos e conferidos de novo. Por sugestão do jogador, entraram três exercícios a mais nos mundos 06, 09 e 10.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, Oficina livre para a série da própria pessoa, ementa, aulas e certificado (código `cast`, sigla `GRH`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 04.
- **Próxima leva:** passa de onze para dez jogos.
- **GDD:** cópia em [docs/gdd/groundhog-cast.md](../docs/gdd/groundhog-cast.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** a leitura por uma pessoa da área ainda não foi feita. O modelo pronto do último mundo (Chronos) tem caderno para rodar fora do jogo, e a execução dele ainda não foi testada.
