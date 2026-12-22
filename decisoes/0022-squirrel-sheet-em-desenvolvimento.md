# 0022 · Squirrel.sheet sai da fila de GDD e entra no ar

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, para iniciar o desenvolvimento do curso de Excel seguindo o prompt oficial de jogo novo, `docs/prompt-novo-jogo.md`)
- **Produtos afetados:** Squirrel.sheet (repositório YUCAVALCANTE/squirrel-sheet), página da coleção, README, certificados, bloco Code Fauna do site pessoal

## Situação anterior

A decisão 0012 guardou 21 jogos só com o GDD conceitual, sem página nem ementa, até cada um ganhar decisão própria. O Squirrel.sheet (Nº 29 no portfólio da decisão 0013, Studio Experiences) estava nesse grupo, com repositório privado e um cartão pequeno em "O que vem aí".

## Decisão

1. **O Squirrel.sheet passa a jogo em desenvolvimento, já jogável.** A primeira versão cobre os mundos 01 a 04 (Cells, References, Math e Logic), com 16 lições e 4 desafios. Sai de "O que vem aí" e ganha pôster grande com Jogar no Studio.
2. **MVP contíguo em vez da lista do GDD.** O GDD sugere como MVP Cells, References, Logic, Criteria e Lookup. A primeira versão usa os quatro primeiros mundos em sequência (Cells → References → Math → Logic), porque Math (SOMA, MÉDIA, contagens, porcentagem) é pré-requisito de Criteria (SOMASE, CONT.SE) e de Lookup, e porque assim o mapa libera os mundos em ordem, sem buracos. Criteria e Lookup são os próximos (mundos 06 e 07, depois de Text).
3. **Planilha de verdade dentro do jogo.** O jogo tem um motor de fórmulas próprio (subconjunto do Excel e do Google Planilhas) que aceita os nomes em português e em inglês (SOMA e SUM, SE e IF), os separadores de cada idioma, referências relativas, absolutas e mistas e os erros #DIV/0!, #NOME?, #VALOR!, #REF! e #N/D. A conferência troca os números de entrada por baixo dos panos para perceber resultado digitado no lugar da fórmula e cifrão esquecido antes de copiar, os dois erros de planilha mais comuns na pesquisa de Raymond Panko.
4. **Experiência no modelo do Coral.py e do Silk.web:** o endereço raiz abre o jogo (ementa em /squirrel-sheet/ementa/), mapa do armazém em papel quadriculado com os 14 mundos (05 a 14 travados como "em breve"), lição em tela focada, um passo por vez, "Já sei um pouco", revisão espaçada, caderno de conceitos, conquistas, sons desligáveis e auditoria de acessibilidade no CI (axe WCAG 2.2 AA em computador, celular e 320 px, zero problemas).
5. **Identidade:** papel quadriculado editorial, paleta verde-floresta #23412F, verde #2F6B4B, ruivo #C8693A, âmbar #C98B2B e areia #F6F0E1; fontes Fraunces, Atkinson Hyperlegible e JetBrains Mono. Personagens: Hazel (esquilo, dona do armazém e guia) e Tâmia (tâmia aprendiz).
6. **Conta e certificado:** tabela progresso_sheet no projeto Supabase comum; certificado SQS com as 20 lições e desafios e carga horária de 4 h; métricas anônimas com jogo = 'sheet'.
7. **Fronteiras com outros jogos:** estatística fica no Finch.stat, bancos de dados e SQL no Mole.sql e matemática no Nautilus.math; a ementa aponta para eles.

## Consequências

- O Studio passa a ter dois jogos no ar (Morpho.ux e Squirrel.sheet); o cartão do Squirrel.sheet sai de "O que vem aí".
- Ao acrescentar lições, o mínimo do certificado (certificado_cursos.minimo) e a carga horária sobem juntos.
- Os demais jogos da decisão 0012 continuam só com o GDD até ganharem decisão própria.

## Atualização de 22/12/2026

Os 14 mundos da ementa ficaram jogáveis (56 lições e 14 desafios), e o projeto final do GDD virou o desafio do mundo 14: orçamento com fórmulas auditáveis, resumo de vendas, teste de sanidade, gráfico e uma limitação explicada. O mínimo do certificado subiu para 70 e a carga horária para 16 h.
