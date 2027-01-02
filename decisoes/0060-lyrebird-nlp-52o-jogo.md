# 0060 · Lyrebird.nlp: 52º jogo, na trilha Inteligência artificial

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Pangolin.db e o Groundhog.cast; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

Texto é o dado mais comum no trabalho e um dos menos aproveitados. O Axolotl.dl ensina redes neurais e o Meerkat.bot monta assistentes com modelos prontos, mas nenhum jogo ensinava o que vem antes: limpar, contar, classificar e medir textos.

Os três jogos pedidos no mesmo dia já têm número combinado: Pangolin.db (50), Groundhog.cast (51) e Lyrebird.nlp (52). Cada um entra quando fica pronto, e por isso a contagem de jogos pode ficar menor que o último número (mesma regra da [decisão 0044](0044-sloth-invest-46o-jogo.md)). As decisões 0058 e 0059 ficam reservadas para os outros dois.

## Decisão

O Lyrebird.nlp sai da próxima leva ([decisão 0043](0043-proxima-leva-ia-e-dados.md)) e entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 52 | Lyrebird.nlp | Core | 05 · Inteligência artificial | NLP e text mining | Ave-lira (Lyrebird) | Tipos móveis |

- **Posição na trilha 05:** segundo, depois do Raccoon.ml e antes do Axolotl.dl. Usa a ideia de treino e teste do primeiro e prepara para os transformers do segundo. Não exige nenhum dos dois; pede Python básico.
- **Fronteira:** o Starling.vec ensina a guardar e buscar vetores; o Axolotl.dl, a construir redes; o Meerkat.bot, a montar assistentes. O Lyrebird.nlp ensina a analisar textos e a medir o resultado.
- **Textos próprios:** as 325 cartas do curso foram escritas para o jogo, em português. Nenhuma é de pessoa real.
- **Python de verdade:** os exercícios rodam no navegador com Pyodide, scikit-learn e NLTK. Os resultados do BERTimbau foram medidos antes, e o jogo avisa isso na tela.

## Processo

Passou pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. O conteúdo teve também uma revisão técnica de NLP.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, oficina livre, ementa, aulas, três cadernos do Colab e certificado (código `nlp`, sigla `LYR`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 05.
- **Próxima leva:** passa de treze para doze jogos.
- **GDD:** cópia em [docs/gdd/lyrebird-nlp.md](../docs/gdd/lyrebird-nlp.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** a leitura por uma pessoa da área ainda não foi feita.
