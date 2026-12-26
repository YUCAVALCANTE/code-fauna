# 0036 · Lynx.ai: o cenário passa de "Instituto Prisma" para "Redação Boreal"

- **Data:** 26/12/2026
- **Situação:** aprovada com o lançamento do jogo (lynx-ai, branch `jogo-completo`)
- **Produtos afetados:** Lynx.ai (repositório YUCAVALCANTE/lynx-ai), a página da coleção e os materiais de divulgação que citem o cenário

## Situação anterior

O GDD do Lynx.ai (docs/gdd/lynx-ai.md) põe o jogo no **Instituto Prisma**: um lugar que recebe tarefas de profissionais de várias áreas, onde o lince orienta o uso crítico de IA da formulação do pedido até a verificação da resposta. A primeira versão do site da ementa (lynx-ai, na `main`) também usava esse nome.

O **Gecko.test** já se passa no **Instituto Prisma**, com GDD e jogo no ar. A [decisão 0035](0035-chameleon-product-estudio-furta-cor.md) tirou o "Prisma" do Chameleon.product pelo mesmo motivo e deixou o Lynx.ai para quando o jogo fosse feito. Com dois jogos no mesmo lugar, quem joga os dois fica sem saber se é o mesmo instituto, e a busca por "Prisma" na coleção mistura testes de software com uso de IA.

## Proposta

O cenário do Lynx.ai passa a se chamar **Redação Boreal** (em inglês, **Boreal Newsroom**). É a redação de um jornal, de madrugada, perto do fechamento: a Lynx é a editora-chefe, o pica-pau Caio é o aprendiz que traz as respostas da IA para a pauta e a Dra. Marta, alce, é a diretora jurídica. Cada mundo é uma prova no **espelho da edição**, e nada vai para a página sem passar pela prova. O projeto final, "Um fluxo de trabalho com IA que se defende", é um caso inédito da redação.

## Alternativas consideradas

- **Manter "Instituto Prisma".** É o que o GDD diz, mas repete o cenário de um jogo publicado.
- **Renomear o Instituto Prisma do Gecko.test.** O Gecko.test já está no ar com esse nome; mudar mexe num jogo publicado para resolver um problema de outro (mesmo argumento da 0035).
- **Um escritório genérico ("Agência", "Consultoria").** Mantém a ideia de tarefas de várias áreas, mas não dá ao jogo uma rotina própria nem um motivo concreto para conferir antes de entregar.

## Justificativa

- Uma redação é o lugar onde conferir faz parte do trabalho: apuração, fonte, revisão, aprovação jurídica e fechamento. É exatamente o ciclo do curso (pedir, dar contexto, conferir, proteger dados, decidir) e o slogan "Think with AI. Decide for yourself.".
- A prova de redação vira o objeto do jogo inteiro: cada mundo é uma prova no espelho, o erro da IA é marcado como um revisor marca a prova, e a arte (prensa tipográfica com hot-stamping) sai daí.
- "Boreal" combina com o lince-euroasiático, bicho das florestas do norte, e com a madrugada do fechamento (a luz da aurora liga as provas no mapa).
- É um nome único na coleção e fácil de achar na busca.

## Impactos

- **Jogo:** textos, telas, aulas, ementa, projeto final e certificado usam "Redação Boreal" (PT) e "Boreal Newsroom" (EN).
- **GDD:** o texto do dono fica como está; uma nota no topo de docs/gdd/lynx-ai.md aponta para esta decisão. Na próxima versão do GDD, o nome pode ser trocado no corpo.
- **Página da coleção:** o resumo do Lynx.ai cita a Redação Boreal.
- **Outros jogos:** nada muda no Gecko.test.

## Validação

- Busca por "Prisma" na branch `jogo-completo` do lynx-ai só encontra o título de um desenho antigo do mascote (`conteudo/arte/mascote.svg`), que nenhuma página nem o jogo usam; deve sair ou ser renomeado antes do merge. Textos, telas, aulas, ementa e projeto final já não têm o nome.
- O jogo completo usa o nome novo em PT e EN.
