# 0053 · Missões novas no Meerkat.bot e no Octopus.alg

- **Data:** 31/12/2026
- **Situação:** aprovada por Yury Cavalcante em 30/12/2026
- **Produtos afetados:** `docs/gdd/meerkat-bot.md` e `docs/gdd/octopus-alg.md`; depois, os dois jogos

## Contexto

Três publicações que o dono do projeto trouxe foram comparadas com os cursos. A maior parte dos assuntos já era ensinada. Faltavam o GraphRAG, o mapa das etapas de um agente (graph engineering) e os quatro percursos de uma matriz. Guardrails e evals eram ensinados, mas quase sem esses nomes, que são os que as pessoas pesquisam.

## Decisão

- **Meerkat.bot, mundo 06:** missão de GraphRAG, "O mapa de quem liga com quem".
- **Meerkat.bot, mundo 08:** missão de graph engineering, "O mapa das etapas".
- **Meerkat.bot, mundos 07, 08 e 09:** usar o nome guardrails onde as travas são ensinadas e, no mundo 09, o nome evals.
- **Octopus.alg, mundo 03:** missão "Quatro rotas pela mesma grade": linha a linha, em cobra, na diagonal e em espiral.
- O mínimo do certificado não muda: 60 unidades nos dois jogos.

## Consequências

- Os GDDs trazem a especificação de cada missão. O desenvolvimento nos jogos vem depois, em PRs próprios.
- Os títulos das missões são provisórios.
- Com as missões novas, o Meerkat.bot passa de 60 para 62 unidades e o Octopus.alg de 60 para 61. Será possível tirar o certificado sem fazer todas.

## Atualização · 01/01/2027: a missão do Octopus.alg no ar

A missão "Quatro rotas pela mesma grade" entrou no mundo 03 do Octopus.alg (octopus-alg PR 22), aprovada pelo crítico, pelo QA e pelo gamer. Ela entrou como **missão extra**: conta no progresso e aparece depois de "Listas encadeadas", mas não tranca o desafio do mundo nem desfaz mundos concluídos. O certificado exige as 60 unidades originais, e o mínimo no banco continua 60. Quem já tinha o curso completo vê um aviso de missão nova na tela inicial. A aula aberta `/octopus-alg/aulas/percorrer-matriz/` entrou no sitemap do site.
