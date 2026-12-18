# 0025 · Cenário em pixel art na página da coleção

- **Data:** 18/12/2026
- **Situação:** aprovada (protótipo avaliado e aprovado por Yury Cavalcante em 18/12/2026)
- **Produtos afetados:** página da coleção (/code-fauna/), gerada por ferramentas/gerar_pagina.py

## Situação anterior

A capa da página da coleção era um fundo escuro com morros em vetor (SVG estático). As seções (manifesto, trilhas, coleção, "Feito às claras" e rodapé) se encontravam em cortes retos de cor.

## Decisão

1. **Capa viva em pixel art.** Atrás do título "Code Fauna" fica uma floresta desenhada em pixel por código (canvas, sem imagens pesadas): árvore balançando, nuvens, lua e vagalumes, passarinho no galho, borboleta, cobra-coral na grama e um notebook digitando código. Cartões de eventos ("Lição concluída", "Mundo liberado") surgem sobre o notebook.
2. **Bordas de pixel entre seções.** A capa se desfaz em pixels ao rolar para o manifesto; a grama sobe do manifesto para as trilhas; as trilhas viram pó de pixel ao entrar na coleção.
3. **Faixa de floresta** antes de "Feito às claras" e **grama com a cobra-coral** no fim do rodapé.
4. **Entrada em cascata** dos textos do manifesto, cartões e pôsteres ao rolar.
5. **Botão Dia/Noite** no topo. A noite é o padrão, porque combina com a identidade da coleção (floresta à noite, creme e dourado); o dia mostra o mesmo cenário com céu azul.
6. Nada do conteúdo muda: textos, trilhas, pôsteres, abas e idiomas continuam iguais. A camada nova fica em css/cara-pixel.css e js/cara-pixel.js.

## Alternativas consideradas

- Uma página nova e mais curta no estilo da referência: reprovada no protótipo, porque cortava manifesto, trilhas e parte da coleção.
- Ilustração em imagem (PNG) em vez de canvas: mais pesada e sem animação, além de não trocar entre dia e noite.

## Consequências

- Com "reduzir movimento" ligado no sistema, o cenário é desenhado uma vez e não anima; os textos aparecem sem transição.
- O cenário só anima enquanto está visível na tela, para poupar bateria.
- Os pôsteres dos jogos continuam na gravura naturalista (decisão anterior); o pixel art fica só na moldura da página.
