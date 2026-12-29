# 0043 · Próxima leva: mais cinco jogos com ementa nas trilhas 04 e 05

- **Data:** 29/12/2026
- **Situação:** ementas pedidas por Yury Cavalcante em 29/12/2026; ordem dentro da trilha proposta na entrega
- **Produtos afetados:** página da coleção (/code-fauna/), README, checagem diária

## Contexto

Groundhog.cast, Lyrebird.nlp, Magpie.rec, Rat.rl e Dragonfly.cv têm a ementa publicada, em português e inglês. Os jogos ainda não foram desenvolvidos.

## Decisão

Os cinco seguem a regra da [decisão 0041](0041-proxima-leva-nas-trilhas.md): fim da trilha do assunto, selo "em breve" e link direto para a ementa.

| Trilha | Jogo | Assunto | Mascote | Ementa |
|---|---|---|---|---|
| 04 · Dados | Groundhog.cast | Séries temporais: Holt-Winters, ARIMA e Prophet | Marmota | [abrir](https://yucavalcante.com/groundhog-cast/) |
| 05 · Inteligência artificial | Lyrebird.nlp | NLP e text mining: TF-IDF, sentimento, Word2Vec e BERT | Ave-lira | [abrir](https://yucavalcante.com/lyrebird-nlp/) |
| 05 · Inteligência artificial | Magpie.rec | Recomendação: Apriori, filtragem colaborativa, SVD e ALS | Pega | [abrir](https://yucavalcante.com/magpie-rec/) |
| 05 · Inteligência artificial | Rat.rl | Aprendizado por reforço: Q-learning, SARSA, DQN e PPO | Rato | [abrir](https://yucavalcante.com/rat-rl/) |
| 05 · Inteligência artificial | Dragonfly.cv | Visão computacional e robótica: OpenCV, YOLO, PID e SLAM | Libélula | [abrir](https://yucavalcante.com/dragonfly-cv/) |

- **Nome do algoritmo no assunto:** quem pesquisa costuma procurar pelo nome da técnica, por isso ele aparece no texto do jogo.
- **Sem número:** a coleção continua com 44 jogos (31 Core e 13 Studio). A próxima leva passa de quatro para nove jogos.

## Impactos

- **Gerador:** cinco linhas novas na lista `PROXIMOS` de `ferramentas/gerar_pagina.py`.
- **Checagem diária:** passa a conferir também as cinco ementas novas.
