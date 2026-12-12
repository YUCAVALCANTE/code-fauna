# 0001 · Estrutura dos repositórios no GitHub

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante
- **Produtos afetados:** todos

## Situação anterior

Os jogos estavam em repositórios soltos na conta pessoal (`coral-py`, `silk-web` e `coral-web`, que só redireciona para o Silk.web), sem um lugar comum para o documento mestre, os GDDs e as decisões. O site pessoal apresentava cada jogo isoladamente.

## Decisão

1. Criar o repositório `code-fauna` na conta pessoal como centro da coleção: documentos oficiais, registro de decisões e a página `yucavalcante.com/code-fauna/`.
2. Manter os repositórios dos jogos onde estão.
3. Reservar uma organização `code-fauna` no GitHub só para proteger o nome, sem transferir nada por enquanto.
4. Hermit.rs e Sepia.lab ganham repositório quando o protótipo começar (marcos D e E).

## Alternativas consideradas

- **Transferir tudo para uma organização.** Dá identidade própria, mas os jogos são publicados pelo GitHub Pages em `yucavalcante.com/<repo>/`. Depois da transferência o endereço mudaria, quem joga sem conta perderia o progresso (salvo no navegador e preso ao domínio) e o login do Supabase precisaria ser reconfigurado.
- **Monorepo.** Facilitaria um motor compartilhado, mas mistura stacks diferentes (Rust no Hermit.rs), aumenta a barreira para contribuir e vai contra a autonomia de cada jogo prevista no documento mestre.

## Justificativa

O documento mestre (seção 11) já propõe a página da coleção em `/code-fauna/` e os jogos em `/coral-py/`, `/silk-web/`, `/hermit-rs/` e `/sepia-lab/`, no mesmo domínio. Esta estrutura cumpre isso sem quebrar links nem progresso.

## Impactos e próximos passos

- O site pessoal passa a apontar para `/code-fauna/` em vez de um card por jogo.
- O motor `js/jogo.js` está copiado e já divergiu entre Coral.py e Silk.web. Extrair um componente compartilhado fica para o marco F, como prevê o roadmap.
- Uma transferência futura para a organização exige decisão própria, com plano de migração do progresso.

## Execução

- 12/12/2026: repositório `code-fauna` criado, tornado público e publicado em https://yucavalcante.com/code-fauna/.
- 12/12/2026: site pessoal passa a apresentar a Code Fauna como coleção, num bloco único.
- 12/12/2026: organização [code-fauna](https://github.com/code-fauna) criada para reservar o nome. Ela continua vazia; nenhum repositório foi transferido.
