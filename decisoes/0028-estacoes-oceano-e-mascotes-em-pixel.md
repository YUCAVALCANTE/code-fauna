# 0028 · Estações, oceano e mascotes no cenário em pixel

- **Data:** 22/12/2026
- **Situação:** aprovada (pedida e aprovada por Yury Cavalcante em 22/12/2026)
- **Produtos afetados:** página da coleção (/code-fauna/), gerada por ferramentas/gerar_pagina.py

## Decisão

1. **Escolha do cenário na capa**, em três grupos: floresta ou oceano, dia ou noite, e as quatro estações. O botão Dia/Noite saiu do topo e foi para esse grupo.
2. **Padrão:** floresta à noite (decisão 0025), na estação em que o Brasil está no dia da visita. A escolha fica guardada no navegador da pessoa.
3. **Mascotes em pixel art**, desenhados à mão em js/bichos-pixel.js. Entram só os que ficam reconhecíveis em 8 bits; louva-a-deus, formiga, axolote e sépia ficaram de fora depois do teste.
4. Os bichos de terra e de ar ficam na floresta; os do mar, no oceano. O pinguim também aparece no inverno da floresta.

## Consequências

- Não há imagens novas: tudo é desenhado por código.
- Com "reduzir movimento" ligado, o cenário escolhido aparece parado.
- Atrás do texto da capa, bichos e nuvens ficam mais transparentes, para não atrapalhar a leitura.
