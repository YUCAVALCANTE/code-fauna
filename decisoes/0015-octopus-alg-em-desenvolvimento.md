# 0015 · Octopus.alg sai da fila de GDD e entra no ar

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, o desenvolvimento do Octopus.alg com autonomia, começando fácil, com animações, sons, gamificação e mundos detalhados além do GDD)
- **Produtos afetados:** Octopus.alg (repositório YUCAVALCANTE/octopus-alg), página da coleção, README, certificados, bloco Code Fauna do site pessoal

## Situação anterior

A decisão 0012 guardou 21 jogos só com o GDD conceitual, sem página nem ementa, até cada um ganhar decisão própria. O Octopus.alg (Nº 01 no portfólio da decisão 0013, trilha 01 · Fundamentos computacionais) estava nesse grupo, com repositório privado e um cartão pequeno em "O que vem aí".

## Decisão

1. **O Octopus.alg passa a jogo em desenvolvimento, já jogável.** A primeira versão cobre os mundos 01 a 04 (Passos, Custo, Vetores e Busca), com 16 lições e 4 desafios. Sai de "O que vem aí" e ganha pôster grande com Jogar.
2. **Ordem dos mundos ajustada.** No GDD, a busca aparece depois de outros temas. Aqui ela vira o mundo 04, para que a primeira versão feche um arco completo e contíguo (passos → custo → vetores → busca binária, que usa tudo o que veio antes). Os mundos 05 a 12 seguem a sequência do GDD: pilhas e filas, consulta rápida, ordenação, recursão, árvores, grafos, estratégias e prova.
3. **Experiência no modelo do Coral.py e do Silk.web:** o endereço raiz abre o jogo (ementa em /octopus-alg/ementa/), cena viva com o Octo, jornada com nível, XP e sequência, mapa com os 12 mundos (05 a 12 travados como "em breve"), lição em tela focada, um passo por vez, teste "Já sei um pouco", revisão espaçada, caderno de conceitos, coleção de conquistas, sons desligáveis e auditoria de acessibilidade no CI (axe WCAG 2.2 AA, desktop e celular, zero problemas).
4. **Técnicas de ensino escolhidas por pesquisa:** prever antes de rodar (com grau de certeza), problemas de Parsons (pôr linhas em ordem), exemplos resolvidos que vão se apagando (pistas em três níveis), teste de mesa, a pergunta errada volta uma vez na mesma lição e revisão espaçada nos dias seguintes. O início é fácil de propósito: ninguém precisa saber programar.
5. **Mundos detalhados além do GDD.** O GDD define os mundos e o tema de cada um. O repositório do jogo acrescenta competências, missão, abertura narrativa, lições e desafio por mundo (conteudo/mundos.json, publicado na ementa). O GDD continua sendo a referência; esse detalhamento é a leitura do jogo sobre ele.
6. **Identidade:** arte geométrica topológica desenhada em código (SVG), paleta ameixa #3A1F4A, rosa #F08FB0, turquesa #3FB8AF e âmbar #F4B860; fontes Space Grotesk, Atkinson Hyperlegible e JetBrains Mono. Personagens: Octo (polvo, guia), Lia (lula) e Mora (moreia), no arquivo submerso.
7. **Conta e certificado:** tabela progresso_alg no projeto Supabase comum; certificado OAL com as 20 lições e desafios e carga horária de 5 h; métricas anônimas com jogo = 'alg'.

## Consequências

- A página da coleção conta mais um jogo no ar; o cartão de "O que vem aí" do Octopus.alg sai e a trilha 01 fica com os quatro jogos no ar.
- Ao acrescentar lições, o mínimo do certificado (certificado_cursos.minimo) e a carga horária sobem juntos.
- Os demais jogos da decisão 0012 continuam só com o GDD até ganharem decisão própria.

## Atualização · 22/12/2026: os 12 mundos jogáveis

A pedido de Yury Cavalcante ("pode finalizar esses"), os mundos 05 a 12 deixaram de ser "em breve" (octopus-alg PR 9). O curso passa a ter 48 lições e 12 desafios, na sequência do GDD: 05 Pilhas e filas, 06 Consulta (hash), 07 Ordenação, 08 Recursão, 09 Árvores, 10 Grafos, 11 Estratégias e 12 Prova. Cada mundo é uma zona mais funda do arquivo submerso (das Torres de coral à Fossa) e trouxe bancadas novas: pilha e fila, hash, barras, intercalar, percurso em árvores e grafos e mochila.

- **Certificado:** mínimo de certificado_cursos para 'alg' sobe de 20 para 60 (supabase/certificados.sql); carga horária de 5 h para 16 h (CARGA em js/certificado.js).
- **SEO:** 48 aulas abertas (antes 16); as 32 URLs novas entram no sitemap do site.
