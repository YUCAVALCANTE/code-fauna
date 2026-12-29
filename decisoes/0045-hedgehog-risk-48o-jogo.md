# 0045 · Hedgehog.risk: 48º jogo, na trilha Finanças

- **Data:** 29/12/2026
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 29/12/2026; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

O Penguin.money organiza o mês e o Sloth.invest compara investimentos. Faltava o que fazer quando algo dá errado: medir um risco, ler uma apólice, reconhecer um golpe e agir nas primeiras horas.

Quatro jogos foram pedidos no mesmo dia e são feitos em paralelo: Cat.q (45), Sloth.invest (46), Platypus.bio (47) e Hedgehog.risk (48).

## Decisão

O Hedgehog.risk entra no portfólio oficial, que passa a ter **46 jogos: 31 Core Learning Games e 15 Studio Experiences**.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 48 | Hedgehog.risk | Studio | 10 · Finanças | Riscos, seguros e golpes | Ouriço-europeu (Hedgehog) | Fio e alfinete |

- **Posição na trilha 10:** depois do Sloth.invest e antes do Fox.fin. A trilha passa a ter seis jogos.
- **Golpes pelo lado de quem se defende:** as conversas simuladas não usam nome de banco, telefone nem endereço de verdade, avisam antes e podem ser puladas. Quem caiu num golpe nunca é tratado como culpado.
- **Sem recomendação:** o jogo ensina a ler e comparar apólices, sem indicar seguradora ou produto. Prazos, leis e canais têm fonte e data num arquivo próprio do jogo.

## Impactos

- **Jogo:** nasce completo, com 10 mundos, 30 missões, projeto final, plano de bolso, ementa, aulas e certificado (código `risk`, sigla `HDG`, 31 itens, 14 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 10.
- **GDD:** cópia em [docs/gdd/hedgehog-risk.md](../docs/gdd/hedgehog-risk.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** contas refeitas e regras conferidas em fonte oficial; a leitura por um especialista em seguros ou defesa do consumidor ainda não foi feita.
