# 0044 · Sloth.invest: 46º jogo, na trilha Finanças

- **Data:** 29/12/2026
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 29/12/2026; número e posição na trilha propostos na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

O Penguin.money organiza o mês e apresenta investimento em poucas missões. O Fox.fin avalia empresas. Faltava o caminho do meio: comparar investimentos pessoais com calma, do primeiro objetivo à política de investimento de uma família.

Quatro jogos foram pedidos no mesmo dia e são feitos em paralelo: Cat.q (45), Sloth.invest (46), Platypus.bio (47) e Hedgehog.risk (48).

## Decisão

O Sloth.invest entra no portfólio oficial, que passa a ter **45 jogos: 31 Core Learning Games e 14 Studio Experiences**.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 46 | Sloth.invest | Studio | 10 · Finanças | Investimentos para iniciantes | Preguiça-de-coleira (Sloth) | Amigurumi e crochê |

- **Posição na trilha 10:** depois do Bear.price e antes do Fox.fin. A trilha passa a ter cinco jogos.
- **Sem recomendação:** o jogo ensina a comparar. Bancos, empresas e fundos são fictícios. Impostos, garantias e taxas têm fonte e data num arquivo próprio do jogo.
- **Numeração:** o número já estava combinado, então vale mesmo que o 45 entre depois. O gerador da página guarda esses casos em `NUM_FIXO`.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, oficina livre, ementa, aulas e certificado (código `invest`, sigla `SLT`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 10. As contagens dos textos passam a ser calculadas pelo gerador, sem número escrito à mão.
- **GDD:** cópia em [docs/gdd/sloth-invest.md](../docs/gdd/sloth-invest.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** contas refeitas e regras conferidas em fonte oficial; a leitura por um profissional registrado na CVM ainda não foi feita.
