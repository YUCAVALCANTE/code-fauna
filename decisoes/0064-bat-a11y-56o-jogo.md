# 0064 · Bat.a11y: 56º jogo, na trilha Produto e design

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

A coleção ensina a desenhar telas (Morpho.ux), a programar para a web (Silk.web) e a testar software (Gecko.test), mas acessibilidade aparecia só de passagem em cada um. É exigência legal no Brasil e costuma ser ensinada como lista de regras, sem mostrar quem fica do lado de fora.

O Bat.a11y entrou na página como ementa ([decisão 0041](0041-proxima-leva-nas-trilhas.md)). O número 56 foi combinado antes, porque o Parrot.copy (53), o Magpie.rec (54) e o Rat.rl (55) estavam em desenvolvimento ao mesmo tempo; por isso pode haver um intervalo na numeração até eles chegarem.

## Decisão

O Bat.a11y sai da próxima leva e entra no portfólio oficial como Studio Experience.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 56 | Bat.a11y | Studio | 09 · Produto e design | Acessibilidade digital | Morcega frugívora | Papel com relevo |

- **Posição na trilha 09:** segundo, logo depois do Morpho.ux. Quem aprendeu a desenhar uma tela descobre quem ainda não consegue usá-la.
- **Fronteira:** o Morpho.ux ensina a desenhar interfaces; o Silk.web, HTML, CSS e JavaScript. O Bat.a11y ensina a achar e tirar barreiras.
- **HTML de verdade:** a página do exercício é montada numa prévia isolada, e a correção mede foco, nome, contraste e largura na própria página. Quem não programa responde sem código.
- **A passagem de leitura é uma aproximação** calculada pelo jogo, e a tela diz isso. Ela não substitui um leitor de tela.
- **Libras:** o jogo ensina quando a tradução é necessária e como contratar, sem vídeos próprios em Libras.

## Processo

Passou por uma revisão de conteúdo de acessibilidade e pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. Os apontamentos foram corrigidos e conferidos de novo. O próprio jogo passa na auditoria do axe-core (WCAG 2.2, A e AA) em 78 telas, no computador, no celular e em 320 px.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, Oficina livre, ementa, aulas e certificado (código `a11y`, sigla `BAT`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 09.
- **Próxima leva:** perde um jogo.
- **GDD:** cópia em [docs/gdd/bat-a11y.md](../docs/gdd/bat-a11y.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Em aberto:** o teste com pessoas com deficiência e a conferência com leitores de tela reais ainda não foram feitos.
