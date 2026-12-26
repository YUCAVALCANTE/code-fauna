# 0035 · Chameleon.product: o cenário passa de "Estúdio Prisma" para "Estúdio Furta-Cor"

- **Data:** 26/12/2026
- **Situação:** aprovada com o lançamento do jogo (chameleon-product PR 8)
- **Produtos afetados:** Chameleon.product (repositório YUCAVALCANTE/chameleon-product), a página da coleção e os materiais de divulgação que citem o cenário

## Situação anterior

O GDD do Chameleon.product (docs/gdd/chameleon-product.md, versão 1.0) põe o jogo no **Estúdio Prisma**: o camaleão guia o jogador por produtos fictícios do estúdio até a entrega final, que também acontece lá.

Na mesma coleção, o nome "Prisma" já está em uso:

- o **Gecko.test** se passa no **Instituto Prisma** (GDD e jogo no ar);
- o **Lynx.ai** também tem o Instituto Prisma como cenário no GDD.

Com três jogos dividindo o mesmo nome, quem joga mais de um curso fica sem saber se é o mesmo lugar, e a busca por "Prisma" na coleção mistura testes de software, uso de IA e gestão de produto.

## Proposta

O cenário do Chameleon.product passa a se chamar **Estúdio Furta-Cor** (em inglês, *Studio Furta-Cor*, mantendo o nome próprio). O papel do lugar não muda: um estúdio de produtos digitais com orçamento curto e pedidos que brigam entre si. O projeto final passa a se chamar "A decisão do Estúdio Furta-Cor".

## Alternativas consideradas

- **Manter "Estúdio Prisma".** É o que o GDD diz, mas repete o nome de dois outros jogos.
- **Renomear o Instituto Prisma do Gecko.test.** O Gecko.test já está no ar com esse nome; mudar mexe num jogo publicado para resolver um problema de outro.
- **Outros nomes ligados a cor ou luz** (Estúdio Espectro, Estúdio Íris). "Íris" já está no Atelier Iris do Morpho.ux, que é da mesma trilha (Produto e design); "Espectro" não diz nada sobre o mascote.

## Justificativa

- "Furta-cor" é o que muda de cor conforme o ângulo, que é exatamente o camaleão. No jogo, a pele do Chameleon segue a etapa do trabalho (explorar, testar, decidir), e o nome do estúdio conversa com isso.
- Também resume a ideia do curso: o produto muda de plano quando a evidência pede ("Discover. Build. Adapt.").
- É um nome único na coleção e fácil de achar na busca.

## Impactos

- **Jogo:** todos os textos, telas, aulas, ementa e o projeto final usam "Estúdio Furta-Cor" (PT) e "Studio Furta-Cor" (EN).
- **GDD:** o texto do dono fica como está; uma nota no topo de docs/gdd/chameleon-product.md aponta para esta decisão. Na próxima versão do GDD, o nome pode ser trocado no corpo.
- **Página da coleção:** o resumo do Chameleon.product cita o Estúdio Furta-Cor.
- **Outros jogos:** nada muda no Gecko.test nem no Lynx.ai.

## Validação

- Busca por "Prisma" no repositório do chameleon-product não encontra o nome no conteúdo do jogo.
- O jogo completo (chameleon-product PR 8) usa o nome novo em PT e EN.
