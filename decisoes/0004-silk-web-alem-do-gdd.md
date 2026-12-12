# 0004 · Silk.web: o que o jogo publicado fez além do GDD

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante em 12/12/2026
- **Produto afetado:** Silk.web

## Situação anterior

O GDD do Silk.web (versão conceitual 1.0) propõe começar pequeno: protótipo conceitual (uma missão de HTML e uma de CSS), depois uma fatia vertical (um mundo curto) e só então a primeira versão pública com os mundos 01 a 05. O repositório `silk-web`, porém, já publicou os dez mundos.

## O que o jogo publicado tem e o GDD não previa

1. **Escopo completo antes da validação.** Os dez mundos estão no ar: 35 bairros, 70 lições, 350 exercícios, 35 desafios e o projeto final (biblioteca, mercado, jardim ou centro cultural). O GDD previa validar uma fatia antes de produzir todos os mundos.
2. **Objetivo prático de leitura de relatórios.** O README define como meta final "abrir, ler e entender um relatório em HTML", como os gerados por pandas, Jupyter, Plotly e Excel. Isso liga o Silk.web à trilha de dados e não está no GDD.
3. **Bairros fora do currículo do GDD.** Gráficos em SVG (mundo 09), ler um relatório HTML e o JavaScript dele, ferramentas do navegador e imprimir, compartilhar e proteger (mundo 10).
4. **Respostas a decisões que o GDD deixava em aberto.** A cidade é persistente entre missões, com decorações que o jogador liga e desliga. Há conta opcional, a mesma do Coral.py, com login Google, Microsoft ou GitHub; o núcleo continua jogável sem conta. Licenças: MIT para o código e CC BY 4.0 para o conteúdo.

## Decisão

Manter o que foi publicado e tratar o GDD como direção, não como teto. Os acréscimos acima passam a fazer parte do escopo oficial do Silk.web. O mundo 10 continua terminando no projeto autoral, como pede o GDD; os bairros de relatório e ferramentas preparam esse projeto.

## Alternativas consideradas

- **Recortar o jogo de volta ao protótipo do GDD.** Descartada: apagaria conteúdo testado, que já funciona e tem progresso de jogadores salvo.
- **Reescrever o GDD para descrever o jogo atual.** Adiada: o GDD continua sendo o documento de direção criativa; o estado publicado fica registrado aqui e no README do repositório.

## Justificativa

O jogo já roda, passa nos testes automáticos (estrutura, traduções e cada trecho de JavaScript) e cumpre os pilares do GDD: sem vidas, sem relógio, pistas em três níveis, prever antes de testar, XP sem bônus de velocidade, revisão espaçada e acessibilidade por teclado. A leitura de relatórios dá ao jogador um uso real e imediato do que aprendeu.

## O que ainda falta para cumprir o GDD

Estes pontos continuam sendo o compromisso do jogo e serão feitos no repositório `silk-web`:

1. **Selos por transferência.** Hoje o selo vem de concluir os desafios do mundo sem abrir a solução. O GDD pede aplicar o conceito em uma situação nova. Cada mundo ganha um desafio de transferência, sem solução pronta, que libera o selo.
2. **Missões exemplares A a D** (a biblioteca, a praça dos encontros, o farol que responde, a estação sem notícias) dentro dos mundos 01, 04, 07 e 09.
3. **Auditoria de acessibilidade** com meta WCAG 2.2 AA, sem alegar conformidade antes da auditoria, e teste em celular.
4. **Validação com jogadores**, seguindo os critérios da seção 12 do GDD.

## Impactos

- O roadmap da fase I muda para o Silk.web: em vez de "validar protótipo", o jogo passa a "validar com jogadores a versão completa".
- O motor (`js/jogo.js`) é uma cópia que já diverge do Coral.py. Mudanças no Coral.py não chegam ao Silk.web sozinhas. A decisão sobre um motor compartilhado continua em aberto (seção 18 do mestre: "decidir se haverá conta e componentes compartilhados").

## Validação

A lista "O que ainda falta" é conferida no repositório `silk-web`. Quando os quatro itens estiverem feitos, esta decisão ganha uma nota de encerramento.
