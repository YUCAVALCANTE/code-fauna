# 0041 · Próxima leva: cinco jogos com ementa aparecem nas trilhas, sem número

- **Data:** 29/12/2026
- **Situação:** presença nas trilhas pedida por Yury Cavalcante em 29/12/2026; trilha e posição de cada um propostas na entrega
- **Produtos afetados:** página da coleção (/code-fauna/), README, checagem diária

## Contexto

Rhino.class, Pangolin.db, Starling.vec, Bat.a11y e Parrot.copy têm a ementa publicada, em português e inglês, mas não apareciam em nenhum lugar da página da coleção. Os jogos ainda não foram desenvolvidos.

## Decisão

Os cinco entram no fim da trilha do assunto, com o selo "em breve" e link direto para a ementa.

| Trilha | Jogo | Assunto | Mascote | Ementa |
|---|---|---|---|---|
| 02 · Programação | Rhino.class | Java e orientação a objetos | Rinoceronte-de-java | [abrir](https://yucavalcante.com/rhino-class/) |
| 04 · Dados | Pangolin.db | Bancos NoSQL | Pangolim | [abrir](https://yucavalcante.com/pangolin-db/) |
| 04 · Dados | Starling.vec | Bancos vetoriais e busca por semelhança | Estorninho | [abrir](https://yucavalcante.com/starling-vec/) |
| 09 · Produto e design | Bat.a11y | Acessibilidade digital | Morcega frugívora | [abrir](https://yucavalcante.com/bat-a11y/) |
| 09 · Produto e design | Parrot.copy | Textos de tela (UX writing) | Papagaio-verdadeiro | [abrir](https://yucavalcante.com/parrot-copy/) |

- **Sem número:** a coleção continua com 43 jogos (30 Core e 13 Studio). O número vem quando o jogo entrar no portfólio oficial, em decisão própria.
- **Contagem da trilha:** os cinco aparecem à parte, como "+ 1 em breve" ou "+ 2 em breve".
- **Sem pôster:** a grade "A coleção" segue só com os jogos numerados.

## Impactos

- **Gerador:** lista `PROXIMOS` em `ferramentas/gerar_pagina.py`. Quando um deles entrar na coleção, sai dessa lista e passa para `GAMES` ou `STUDIO`.
- **Honeybee.auto e Bowerbird.viz:** ganham o mesmo selo "em breve" na trilha; número e pôster não mudam.
- **Legenda das trilhas:** passa a dizer "em breve: por enquanto só a ementa", no lugar de "por enquanto só o GDD".
- **Checagem diária:** passa a conferir também as cinco ementas.
