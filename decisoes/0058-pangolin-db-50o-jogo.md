# 0058 · Pangolin.db: 50º jogo, na trilha Dados

- **Data:** 02/01/2027
- **Situação:** desenvolvimento pedido por Yury Cavalcante em 02/01/2027, junto com o Groundhog.cast e o Lyrebird.nlp; posição na trilha proposta na entrega
- **Produtos afetados:** portfólio oficial, página da coleção (/code-fauna/), README, `docs/gdd/`, certificados

## Contexto

O Mole.sql ensina a consultar um banco relacional, e o Starling.vec abre a busca por vetores. Faltava o que fica entre os dois: escolher como guardar, quando a tabela não é a resposta óbvia. É uma dúvida comum em entrevistas e em projetos, e quase sempre aparece como torcida por uma ferramenta.

O Pangolin.db entrou na página como ementa ([decisão 0041](0041-proxima-leva-nas-trilhas.md)). Dos três jogos pedidos em 02/01/2027, tem o número 50, combinado antes; o Lyrebird.nlp (52) ficou pronto primeiro ([decisão 0060](0060-lyrebird-nlp-52o-jogo.md)).

## Decisão

O Pangolin.db sai da próxima leva e entra no portfólio oficial como Core Learning Game.

| Nº | Jogo | Grupo | Trilha | Assunto | Mascote | Arte |
|---|---|---|---|---|---|---|
| 50 | Pangolin.db | Core | 04 · Dados | Bancos NoSQL e modelagem | Pangolim (Pangolin) | Mosaico de pedras |

- **Posição na trilha 04:** terceiro, logo depois do Mole.sql. Ajuda saber um pouco de SQL, e o primeiro mundo compara tabela e documento.
- **Fronteira:** o Mole.sql ensina SQL; o Starling.vec ensina o índice vetorial por dentro; o Beaver.flow, a mover dados. O Pangolin.db ensina a modelar por pergunta, medir leituras, repetir e dividir dados e escolher o banco, inclusive quando a escolha certa é um relacional.
- **Quatro bancos no navegador:** os motores de documentos, chave-valor, colunas e grafos foram escritos para o jogo e aceitam os comandos do MongoDB, do Redis, do Cassandra e do Cypher. O conteúdo foi comparado com os bancos de verdade. As bancadas de réplicas e de partições são simulações, e o jogo diz isso.
- **Sem torcida:** nenhuma missão trata um tipo de banco como melhor que os outros, e o projeto final aceita a defesa de um relacional.

## Processo

Passou pelas três aprovações: crítico de arte, QA e um jogador que foi do começo ao fim. O jogador barrou a primeira versão, porque o projeto pedia um comando que nenhuma missão ensinava; o comando passou a ser ensinado, e quem não passa no projeto agora corrige só os passos errados.

## Impactos

- **Jogo:** nasce completo, com 12 mundos, 37 missões, projeto final, oficina do mosaico, ementa, aulas e certificado (código `nosql`, sigla `PNG`, 38 itens, 16 horas).
- **Página da coleção:** pôster com gravura e entrada na trilha 04.
- **Próxima leva:** passa de doze para onze jogos.
- **GDD:** cópia em [docs/gdd/pangolin-db.md](../docs/gdd/pangolin-db.md), com uma nota no topo.
- **Certificados:** `supabase/certificados.sql` ganha a linha do jogo.
- **Conteúdo:** a leitura por uma pessoa da área ainda não foi feita.
