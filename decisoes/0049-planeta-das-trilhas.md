# 0049 · As trilhas viram um planeta 3D

- **Data:** 29/12/2026
- **Situação:** aprovada por Yury Cavalcante em 29/12/2026, depois de comparar três protótipos
- **Produtos afetados:** página da coleção (/code-fauna/), seção Trilhas

## Contexto

As trilhas eram dez cartões com cenário e um caminho de paradas. Com a coleção em 48 jogos e mais nove a caminho, os cartões ficaram cheios e a seção perdeu o encanto. O pedido foi por algo bonito, chamativo e interativo, em que dê para ver a trilha inteira de uma vez.

Foram feitos três protótipos: uma caminhada, um livro pop-up e um planeta. A caminhada mostrava um jogo por vez e saiu. O escolhido foi o planeta.

## Decisão

- Cada trilha é um **continente** de um globo que gira, com relevo e cenário próprios. Cada jogo é um **bicho** que mora nele, recortado do pôster.
- Escolher uma trilha aproxima o continente e mostra, ao lado (embaixo, no celular), a **lista completa** dos jogos, sem rolar.
- A lista é a fonte: `ferramentas/gerar_pagina.py` escreve a lista na página e `js/planeta.js` monta o globo a partir dela. Jogo novo entra no gerador e aparece sozinho no planeta.
- Quem não quer ou não pode usar 3D tem a mesma lista em cartões: pelo botão "Ver em lista", sem JavaScript, sem WebGL ou com economia de dados.

## Impactos

- **Biblioteca nova:** three.js r128 (MIT) em `js/vendor/three.min.js`, servida pelo próprio site e baixada só quando a pessoa chega perto da seção.
- **Figuras:** `ferramentas/gerar_recortes.py` recorta o bicho do pôster para `img/planeta/`. É opcional: sem recorte, o planeta usa o ícone do jogo.
- **Cenário:** `ferramentas/gerar_cenario.py` desenha nuvens, árvores e construções em gravura com borda de papel, no mesmo traço dos bichos (`img/planeta/cenario/`). A primeira versão usava formas 3D simples, e as nuvens pareciam bolas. Peça nova de cenário segue esta técnica, sem sólidos lisos, e nunca fica na frente de um bicho.
- **Acessibilidade:** globo escondido do leitor de tela, que recebe a lista; botões para cada trilha, Esc para voltar, botão de pausa e respeito a "reduzir movimento".
- **Testes:** `testes/planeta.mjs` confere, em oito tamanhos de tela, que todos os jogos de todas as trilhas estão à vista.
- Os cenários e o caminho das decisões anteriores saem da página. A ordem e o conteúdo das trilhas não mudam.
