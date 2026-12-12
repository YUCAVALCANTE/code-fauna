# 0005 · Motor compartilhado entre os jogos

- **Data:** 12/12/2026
- **Situação:** aberta, aguardando aprovação
- **Produtos afetados:** Coral.py, Silk.web e os próximos jogos

## Situação atual

O Silk.web nasceu de uma cópia do motor do Coral.py, e as duas cópias já seguiram caminhos diferentes:

| | Coral.py | Silk.web |
|---|---|---|
| `js/jogo.js` | 69 KB, 108 funções | 103 KB, 142 funções |
| Funções com o mesmo nome | 72 | 72 |
| Roda o código de quem joga | Python no navegador (Pyodide) | JavaScript num Web Worker e páginas num iframe |
| Login | Google e GitHub | Google, Microsoft e GitHub |
| Tabela de progresso | `progresso` | `progresso_web` |

As duas cópias falam com o **mesmo projeto do Supabase**: a mesma conta, a mesma função `apagar_minha_conta` e a mesma tabela `eventos`. O esquema do banco também está duplicado, em `supabase/esquema.sql` de cada repositório. Hoje os dois arquivos estão iguais nessas partes, mas nada garante que continuem.

**Consequências que já aparecem:**

- Uma correção no login, no progresso, na revisão espaçada ou no certificado precisa ser feita duas vezes. Uma mudança no Coral.py não chega ao Silk.web.
- O login com Microsoft existe só no Silk.web. Quem cria a conta com Microsoft no Silk.web não consegue entrar no Coral.py, apesar de a conta ser "a mesma".
- Cada jogo novo do roadmap (Sepia.lab, Mole.sql...) começaria de uma terceira cópia.

## Proposta

Extrair aos poucos um **núcleo comum** só com o que é igual em todos os jogos, sem etapa de build, mantendo HTML e JS puros como hoje:

1. **Conta e nuvem:** Supabase, login, sincronizar progresso, baixar meus dados, apagar conta, métricas anônimas. É a parte mais arriscada de divergir, porque o banco é um só.
2. **Esquema do banco:** um único `esquema.sql`, no hub ou no núcleo, com as tabelas de todos os jogos.
3. **Progresso e revisão:** salvar no aparelho, juntar com a nuvem, dias de estudo, revisão espaçada, diagnóstico.
4. **Utilidades:** textos PT/EN, som, avisos, realce de código, certificado.

Fica em cada jogo o que é a identidade dele: o mapa e o mundo, os guias, a arte, os tipos de desafio e o executor de código (Pyodide no Coral.py, Web Worker e iframe no Silk.web).

**Como distribuir:** um repositório `code-fauna-nucleo` com arquivos JS versionados, que cada jogo copia para `js/nucleo/` numa versão fixa (sem depender de CDN, para continuar funcionando offline). Um teste em cada jogo confere que a cópia é idêntica à versão declarada.

## Alternativas consideradas

- **Juntar os dois jogos num só motor configurável.** Descartada por agora: os mundos, os desafios e a arte são muito diferentes, e um erro derrubaria os dois jogos de uma vez.
- **Deixar como está.** Funciona com dois jogos, mas o custo cresce a cada jogo novo e o risco no banco compartilhado continua.

## Ordem sugerida

1. Esperar as mudanças em andamento no Coral.py se assentarem.
2. Unificar primeiro o esquema do banco (um só arquivo) e a lista de provedores de login.
3. Extrair o módulo de conta e nuvem e usar nos dois jogos.
4. Repetir com progresso e revisão.
5. Começar o Sepia.lab já sobre o núcleo.

## Validação

Cada etapa só entra quando os testes dos dois jogos passam e o progresso salvo de quem já joga continua igual (mesmas chaves no aparelho e na nuvem).
