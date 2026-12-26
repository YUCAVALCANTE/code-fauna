# 0037 · Otter.ops: lontra-neotropical e a arte em diorama de papelão sobre carta náutica

- **Data:** 26/12/2026
- **Situação:** aprovada com o lançamento do jogo (otter-ops PR 8, branch `jogo-completo`)
- **Produtos afetados:** Otter.ops (repositório YUCAVALCANTE/otter-ops), a página da coleção (pôster e gravura) e os materiais de divulgação que citem a mascote ou a técnica da arte

## Situação anterior

O GDD do Otter.ops (docs/gdd/otter-ops.md) diz só "Lontra — Dioramas de operações, mapas; azul e amarelo". Não diz qual lontra é nem de que material são os dioramas. Na página da coleção, o pôster usava "Dioramas de operações" no campo Arte, e a gravura do pôster mostrava uma **lontra-marinha** (*Enhydra lutris*) boiando de costas entre algas, um bicho do Pacífico Norte que não combina com um porto de rio.

O GDD também não nomeia os outros personagens: fala só do porto de Luma, que precisa entregar projetos e melhorar o atendimento.

## Proposta

1. **A mascote é uma lontra-neotropical** (*Lontra longicaudis*), a Otter, coordenadora do porto de Luma, que fica numa baía de rio. É a lontra dos rios brasileiros: corpo comprido e baixo, pernas curtas, cabeça achatada, garganta clara, pés com membrana e cauda longa e grossa na base.
2. **A técnica da arte é um diorama de papelão, papel recortado e feltro sobre carta náutica**, em azul-marinho e amarelo: os prédios, os barcos e as peças da interface são papel recortado e papelão ondulado em camadas, os bichos são de feltro, e fita crepe, alfinete e barbante aparecem, sobre uma carta náutica com grade, sondagens e rosa dos ventos. No pôster da coleção o campo Arte fica abreviado como "Diorama de papel sobre carta náutica" (*Paper diorama on a nautical chart*).
3. **Os personagens que o GDD não nomeia** são o Davi, filhote de marreca-ananaí que escreve os planos otimistas de onde cada missão parte, e a Mestra Iara, pelicano-pardo e capitã do porto, que questiona os resultados e avalia o projeto final "O atendimento do porto, antes e depois".
4. A gravura do pôster passa a mostrar a lontra-neotropical andando sobre uma pedra de rio, com o cronograma e o caminho crítico ao fundo, sobre as linhas de uma carta náutica (`ferramentas/gerar_gravura_otter.py`).

## Alternativas consideradas

- **Manter a lontra-marinha.** É a lontra mais conhecida em ilustração, mas vive no mar frio do Pacífico Norte, não num porto de rio, e não é a mascote do jogo publicado.
- **Ariranha** (*Pteronura brasiliensis*). Também é brasileira, mas é bem maior e vive em grupos; a lontra-neotropical, solitária e comum em rios e baías de todo o país, combina melhor com uma coordenadora de porto.
- **Dioramas em maquete 3D ou isometria digital.** Cumprem "dioramas de operações", mas não têm a textura de material à mão que os outros Studio têm (colagem no Chameleon.product, guache no Capybara.digital, prensa no Lynx.ai) e repetiriam a isometria de outros jogos da coleção.

## Justificativa

- A carta náutica é o "mapa" que o GDD pede e o lugar natural de um porto: as sondagens e as isóbatas viram o fundo de cada mundo, e o caminho entre os cais vira o mapa da jornada.
- O papel recortado em camadas mostra o que o curso ensina: um plano se monta peça por peça, e dá para ver o que está por cima e o que depende do quê.
- O azul-marinho e o amarelo do GDD saem dos próprios materiais: papel marinho, guache amarelo e o creme da carta.
- Uma espécie brasileira, num porto de rio, combina com o cenário e com o resto da coleção, que prefere a fauna local quando o GDD deixa a escolha aberta.

## Impactos

- **Jogo:** a mascote, as telas e a ementa já usam a lontra-neotropical e o diorama de papel; nada muda no jogo.
- **GDD:** o texto do dono fica como está; uma nota no topo de docs/gdd/otter-ops.md aponta para esta decisão. Na próxima versão do GDD, a espécie e a técnica podem entrar no corpo.
- **Página da coleção:** o pôster vira pôster de jogo, com a gravura nova, o campo Arte atualizado e o resumo que cita o porto de Luma, o Davi e a Mestra Iara. Na tabela do README, a mascote passa a "Lontra-neotropical".
- **Outros jogos:** nada muda.

## Validação

- A gravura nova (`img/jogos/arte/otter-ops-gravura.svg`) mostra as marcas da espécie: corpo comprido, pernas curtas, cabeça achatada com orelhas pequenas, almofada nua do nariz, garganta clara, pés com membrana e cauda longa que afina.
- O jogo completo (branch `jogo-completo` do otter-ops) usa "lontra-neotropical" (PT) e "neotropical otter" (EN), e o README e o plano de lá (`ferramentas/PLANO.md`) descrevem a arte como diorama de papelão e papel recortado sobre carta náutica; o feltro dos bichos está em `ferramentas/arte/material.py`.
