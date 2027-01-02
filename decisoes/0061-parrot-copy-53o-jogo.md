# 0061 · Parrot.copy: 53º jogo, na trilha Produto e design

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Magpie.rec e o Rat.rl; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

O Morpho.ux ensina a desenhar a tela e o Bat.a11y, a abrir a porta para todo mundo, mas nenhum curso tratava das palavras que estão nela. O texto costuma ser escrito no fim, às pressas, e é ele que decide se a pessoa entende o botão, conserta o erro e termina o formulário.

O Parrot.copy entrou na página como ementa ([decisão 0041](0041-proxima-leva-nas-trilhas.md)). O número 53 foi combinado antes, porque o Magpie.rec (54), o Rat.rl (55) e o Bat.a11y (56) estavam em desenvolvimento ao mesmo tempo. Com ele, a numeração vai de 1 a 56 sem intervalo.

## Decisão

O Parrot.copy sai da próxima leva e entra no portfólio oficial como Studio Experience.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 53 | Parrot.copy | Studio | 09 · Produto e design | Textos de tela (UX writing) | Papagaio-verdadeiro | História em quadrinhos |

- **Posição na trilha 09:** segundo, depois do Morpho.ux e antes do Bat.a11y, como os dois documentos de design previam.
- **Fronteira:** o Morpho.ux ensina a desenhar; o Bat.a11y, a tirar barreiras. O Parrot.copy ensina a escolher a palavra e a testar se ela foi entendida.
- **O erro tem consequência:** cada texto roda numa tirinha, e a pessoa vê o que aconteceu com quem leu.
- **A conferência dos textos é feita por regras, no aparelho.** Ela reconhece muitas respostas, não todas. Quando não reconhece, a pessoa pode dizer que a ideia está lá e comparar com os exemplos.
- **Serviço próprio:** o documento previa um projeto final sobre um serviço escolhido pela pessoa. Como a nota precisa ser igual para todos, o projeto usa um serviço de empréstimo de ferramentas, e a Oficina livre recebe os textos do serviço dela.

## Processo

Passou por uma revisão de conteúdo em português e outra em inglês, e pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. Os apontamentos foram corrigidos e conferidos de novo.

## Impactos

- **Jogo:** nasce completo, com 10 mundos, 30 missões, projeto final, Oficina livre, ementa, aulas e certificado (código `copy`, sigla `PRT`, 31 itens, 14 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 09.
- **Próxima leva:** fica com seis jogos.
- **GDD:** cópia em [docs/gdd/parrot-copy.md](../docs/gdd/parrot-copy.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Em aberto:** o teste dos textos com leitores de verdade ainda não foi feito.
