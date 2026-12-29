# 0046 · Platypus.bio: 47º jogo, na trilha Dados

- **Data:** 29/12/2026
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 29/12/2026; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

A coleção ensina Python, estatística e bancos de dados, mas nenhum jogo mostrava esses três trabalhando num problema de ciência. A bioinformática faz isso: o dado é um texto de quatro letras, com erro de medida, e atrás dele há uma pessoa ou um bicho.

Quatro jogos foram pedidos no mesmo dia e feitos em paralelo: Cat.q (45), Sloth.invest (46), Platypus.bio (47) e Hedgehog.risk (48).

## Decisão

O Platypus.bio entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 47 | Platypus.bio | Core | 04 · Dados | Bioinformática e DNA | Ornitorrinco (Platypus) | Lâmina de microscópio corada |

- **Posição na trilha 04:** depois do Starling.vec e antes dos jogos que ainda são só ementa. Quem chega já viu Python, SQL e busca por semelhança, mas nada disso é exigido.
- **Limite:** o jogo não dá diagnóstico nem interpreta exame de ninguém. As variantes de saúde são exemplos fechados, com a fonte citada.
- **Nove paradas numa trilha:** no computador, uma fileira só comporta oito. Com nove ou mais, a trilha dá a volta e segue numa segunda fileira. Vale para qualquer trilha, sem ajuste à mão.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, oficina livre, ementa, 12 aulas e certificado (código `bio`, sigla `PLT`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 04.
- **GDD:** cópia em [docs/gdd/platypus-bio.md](../docs/gdd/platypus-bio.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** passou por uma revisão técnica de genética, com 25 pontos aplicados; a leitura por uma pessoa da área ainda não foi feita.
