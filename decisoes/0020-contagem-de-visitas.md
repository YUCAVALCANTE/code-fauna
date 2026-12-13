# 0020 · Contagem anônima de visitas com GoatCounter

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, para saber quantas pessoas usam os jogos e os sites mesmo sem login, e aprovou o GoatCounter)
- **Produtos afetados:** site yucavalcante.com, hub Code Fauna e todos os jogos com página no ar

## Situação anterior

Só alguns jogos mediam alguma coisa: eventos anônimos na tabela `eventos` do Supabase (lição aberta/concluída, acerto, erro), sem contar visitas. O hub, o site pessoal, as ementas e as aulas não mediam nada, e não havia um número único de "quantas pessoas usaram".

## Decisão

1. **Uma contagem comum a tudo**, em `js/medicao.js` do hub, carregada por toda página de `yucavalcante.com` com `<script src="/code-fauna/js/medicao.js" defer></script>`.
2. **GoatCounter, plano grátis, uma conta só** (`codefaunagames.goatcounter.com`). Escolhido por ser open source, sem cookies, sem guardar IP e sem precisar de banner (LGPD). Cada jogo aparece separado pelo caminho.
3. **Eventos de jornada nos jogos** (`licao_inicio`, `licao_fim`, `desafio_ok`), repassados pela função de métricas que cada jogo já tem, com o id da missão e nada do que a pessoa digitou. Os eventos detalhados (acertos, erros) continuam só no Supabase.
4. **Respeito à escolha da pessoa:** nada sai com Do Not Track/Global Privacy Control; botão na página de privacidade desliga a contagem no navegador para todos os jogos de uma vez.
5. **CSP:** `script-src 'self'` em todas as páginas (as aulas tinham `'none'`) e `https://*.goatcounter.com` em `connect-src` e `img-src`.
6. **Todo jogo novo nasce com a contagem** (prompt de jogo novo, item 5.7). Guia: `docs/medicao.md`.

## Consequências

- A política de privacidade ganhou a seção "Contagem de visitas", o GoatCounter na lista de quem processa dados e a coluna nova na tabela.
- As páginas de aula passam a rodar um script (só o da própria origem).
- Se a conta do GoatCounter mudar de código, troca-se uma linha (`ENDERECO` em `js/medicao.js`).
