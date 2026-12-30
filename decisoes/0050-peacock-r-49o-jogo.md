# 0050 · Peacock.r: 49º jogo, na trilha Dados

- **Data:** 30/12/2026
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 29/12/2026; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

R é uma das duas linguagens mais usadas para analisar dados, e a coleção só tinha Python. É também a língua de boa parte da estatística, da pesquisa em saúde e das universidades.

O número da decisão (0050) não é o do jogo: a coleção tinha 48 jogos, e o Peacock.r é o 49º.

## Decisão

O Peacock.r entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 49 | Peacock.r | Core | 04 · Dados | Linguagem R, análise de dados e gráficos | Pavão-azul (Peacock) | Papel marmorizado |

- **Posição na trilha 04:** terceiro, depois do Sepia.lab e do Mole.sql. Quem já sabe perguntar e consultar passa a arrumar, desenhar e relatar. Não exige nenhum dos dois.
- **Fronteira:** o Finch.stat ensina estatística, o Bowerbird.viz ensina a ler e escolher gráficos sem programar, e o Coral.py ensina Python. O Peacock.r ensina a fazer a análise inteira em R.
- **R de verdade:** o código roda no navegador com o webR (R 4.6). Os pacotes do tidyverse usados no curso têm uma versão reduzida, escrita para o jogo, e cada resposta foi comparada com a dos pacotes originais.

## Processo

Foi o primeiro jogo a passar pelo processo novo: um QA com poder de barrar, um designer que parte de referências reais e um crítico que vê só as imagens. A primeira passagem barrou o jogo, e a segunda liberou.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 36 missões, projeto final, oficina livre, ementa, 12 aulas e certificado (código `r`, sigla `PCK`, 37 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 04.
- **Planeta das trilhas:** a trilha Dados passou a ter dez paradas; `js/planeta.js` agora arruma até doze bichos por ilha.
- **GDD:** cópia em [docs/gdd/peacock-r.md](../docs/gdd/peacock-r.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** passou por uma revisão técnica; a leitura por uma pessoa da área ainda não foi feita.
