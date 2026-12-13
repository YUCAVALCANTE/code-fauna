# 0016 · Penguin.money sai da fila de GDD e entra em desenvolvimento

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, o início do desenvolvimento do curso de educação financeira seguindo o roteiro de `docs/prompt-novo-jogo.md`)
- **Produtos afetados:** Penguin.money (repositório YUCAVALCANTE/penguin-money), certificados, esquema unificado do Supabase; página da coleção, site pessoal e README do perfil só no lançamento

## Situação anterior

A decisão 0012 guardou 21 jogos só com o GDD conceitual, sem página nem ementa, até cada um ganhar decisão própria. O Penguin.money (Nº 33 no portfólio da decisão 0013, Studio Experiences) estava nesse grupo, com repositório privado e um cartão pequeno em "O que vem aí".

## Decisão

1. **O Penguin.money passa a jogo em desenvolvimento.** A primeira versão cobre os mundos 01 a 04 (Budget, Goals, Interest e Credit), com 8 missões (duas por mundo). Continua em "O que vem aí" até o MVP estar no ar e verificado; aí ganha pôster com Jogar.
2. **Ordem dos mundos ajustada: 04 Credit e 05 Inflation.** A lista de mundos do GDD traz Inflation antes de Credit, mas o próprio GDD define o MVP com Budget, Goals, Interest e Credit. Trocar as posições faz a primeira versão fechar um arco contíguo (orçar → planejar → entender juros → usar crédito com juros), e a inflação abre o Ato II, onde o poder de compra conversa com dívidas, proteção e poupança. Os mundos 06 a 14 seguem a sequência do GDD.
3. **Experiência no modelo do Coral.py e do Silk.web:** o endereço raiz abre o jogo (ementa em /penguin-money/ementa/), cena viva com o Penguin, jornada com nível, XP e sequência, mapa com os 14 mundos (05 a 14 travados como "em breve"), lição em tela focada, teste "Já sei um pouco", caderno, revisão espaçada, insígnias, sons desligáveis e auditoria de acessibilidade no CI (axe WCAG 2.2 AA, computador, celular e 320 px, zero problemas).
4. **Técnicas de ensino escolhidas por pesquisa:** prever antes de ver, com grau de certeza (combate o viés de crescimento exponencial, que faz as pessoas subestimarem juros compostos), laboratórios em que a pessoa mexe nos números (orçamento, meta, juros, crédito e dívida), histórias com personagens e um caso novo de outra pessoa no fim de cada missão.
5. **Cuidados do tema:** moeda (austral, ₳) e empresas fictícias em Porto Austral; nenhuma recomendação de produto, fornecedor real ou aconselhamento pessoal; regras de país (Brasil e outros) entram nos mundos 10 a 12 sempre com fonte oficial e data de vigência.
6. **Identidade:** ilustração editorial desenhada em SVG, paleta azul glacial #2F6690, marinho #14324A e âmbar #E8A33D (texto em #8C5A0B); fontes Fraunces, Atkinson Hyperlegible e IBM Plex Mono. Personagens: Penguin (pinguim, mascote), Nara (Cooperativa do Porto) e Téo (vizinho autônomo).
7. **Conta e certificado:** tabela progresso_money no projeto Supabase comum; certificado PMN com as 8 missões e carga horária de 4 h; métricas anônimas com jogo = 'money'.

## Consequências

- `js/certificado.js` ganha `money: 4` no mapa CARGA; `supabase/certificados.sql` e o esquema unificado aceitam progresso_money e jogo = 'money'.
- Ao lançar, o cartão de "O que vem aí" sai, o jogo vira pôster Nº 33 e entram o site pessoal, o sitemap e o README do perfil.
- Ao acrescentar missões, o mínimo do certificado (certificado_cursos.minimo) e a carga horária sobem juntos.
- Os demais jogos da decisão 0012 continuam só com o GDD até ganharem decisão própria.
