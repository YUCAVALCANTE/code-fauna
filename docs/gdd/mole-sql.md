**CODE FAUNA / GAME DESIGN DOCUMENT**

**Mole.sql**

Dig deeper. Find answers.

**Bancos de dados e linguagem SQL**

Uma comunidade subterrânea conserva registros em câmaras conectadas. Ao lado de Mole, o jogador recupera informações perdidas, estrutura acervos e estabelece relações confiáveis entre registros. Cada pergunta bem formulada revela uma parte do conhecimento da comunidade.

Mascote: Toupeira \| Direção artística: Ilustração lateral 2D

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Ensinar a representar, consultar e preservar informações estruturadas, desenvolvendo raciocínio sobre cardinalidade, integridade e desempenho antes de introduzir modelos de armazenamento especializados.

## Público e fronteiras

Iniciantes em SQL, estudantes de sistemas de informação e pessoas que trabalham com planilhas ou análise de dados. Não é necessário ter programado; a familiaridade com linhas e colunas ajuda, mas não é requisito.

O foco é persistência e consulta. Coral.py ensina implementação em Python, Sepia.lab investigação de dados e Beaver.flow transporte e transformação. Mole.sql não pretende substituir esses três jogos.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                                       |
|---------|-----------------------------------------------------------------------------------|
| **01**  | Redescoberta: reabrir as câmaras e reconhecer a estrutura dos registros.          |
| **02**  | Reconexão: recuperar relações e responder a perguntas envolvendo vários acervos.  |
| **03**  | Preservação: reconstruir regras de integridade, transações e desempenho.          |
| **04**  | Expansão: entregar um acervo confiável e comparar outras formas de armazenamento. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                                             |
|----------------|-----------------------------------------------------------------------------------------------|
| **Mole**       | Guia explorador; faz perguntas sobre chaves e relações.                                       |
| **Luma**       | Arquivista; apresenta pedidos de informação e valida seus significados.                       |
| **Flint**      | Guardião das câmaras; alerta sobre registros órfãos, duplicidades e operações inconsistentes. |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Mapas em corte lateral, corredores de terra, depósitos iluminados por âmbar, detalhes de madeira e musgo. As tabelas aparecem como estantes organizadas em registros; as relações surgem como linhas entre identificadores. A tipografia da oficina permanece limpa e contemporânea, sem textura sobre o texto.

## Paisagem sonora

Percussão leve, sons de escavação discretos e pequenas notas de confirmação. Erros recebem sinais neutros, acompanhados de texto.

## Metáfora pedagógica e seus limites

Câmaras → tabelas; túneis → relações entre chaves; pedidos ao arquivo → consultas. Uma consulta não é uma escavação literal, e um JOIN não precisa produzir uma linha por entidade. A oficina deve mostrar as tabelas e o resultado real.

## Paleta de referência

| \#514333 | \#A07B54 | \#C79B58 | \#71856A | \#F4EDE0 |

## Composição da tela de missão

| **Área**        | **Função**                                           |
|-----------------|------------------------------------------------------|
| **Contexto**    | Objetivo e cenário; personagem apresenta o problema. |
| **Laboratório** | Representação manipulável e alternativa textual.     |
| **Evidências**  | Entradas, resultados, estados e verificações.        |
| **Feedback**    | Explicação, pistas graduais e nova tentativa.        |

A arte apoia a compreensão; o laboratório deve permanecer legível e permitir a execução da tarefa sem depender da estética.

**03 / GAME DESIGN DOCUMENT**

Mecânicas e ciclo de jogo

## Ciclo central de uma missão

| **Etapa** | **Ação do jogador**                      |
|-----------|------------------------------------------|
| **01**    | Receber uma pergunta do arquivo          |
| **02**    | Inspecionar tabelas e chaves             |
| **03**    | Prever o conjunto de resultados          |
| **04**    | Construir e executar a consulta          |
| **05**    | Comparar resultado e explicar diferenças |

## Formatos de atividades

Montagem de consultas com blocos; leitura de tabelas; previsão de resultados; seleção de chaves; modelagem visual; execução de SQL em acervos didáticos; interpretação de planos simplificados.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Archive

**Competência** Dados, registros, tipos e valores ausentes

**Missão** Catalogar amostras do acervo; distinguir texto, número, data e NULL.

**Evidência de domínio** Classificar tipos e explicar por que NULL não equivale a zero.

## 02 — Chambers

**Competência** Tabelas, chaves primárias e estrangeiras

**Missão** Criar duas câmaras de habitantes e pedidos; escolher identificadores.

**Evidência de domínio** Encontrar registros órfãos e preservar a unicidade da chave.

## 03 — Search

**Competência** SELECT, WHERE, ORDER BY e projeção

**Missão** Recuperar pedidos de um período e ordenar por valor.

**Evidência de domínio** Retornar somente as colunas e linhas solicitadas, incluindo limites de datas.

## 04 — Relations

**Competência** JOINs, cardinalidade e correspondências

**Missão** Conectar habitantes e pedidos; prever a quantidade de linhas.

**Evidência de domínio** Escolher INNER ou LEFT JOIN conforme a pergunta e explicar duplicações.

## 05 — Aggregate

**Competência** GROUP BY, agregações e HAVING

**Missão** Construir um resumo do acervo por setor.

**Evidência de domínio** Separar filtro de linhas de filtro de grupos e reconciliar totais.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Deep Query

**Competência** Subqueries, CTEs e funções de janela

**Missão** Identificar os três pedidos de maior valor por setor, com regra de empate.

**Evidência de domínio** Explicar o particionamento e preservar a granularidade original.

## 07 — Blueprint

**Competência** Modelagem e normalização

**Missão** Reorganizar um arquivo que repete endereço e nome em cada pedido.

**Evidência de domínio** Separar entidades, definir relacionamentos e justificar restrições.

## 08 — Integrity

**Competência** Transações, ACID e concorrência

**Missão** Transferir itens entre depósitos, simulando uma interrupção.

**Evidência de domínio** Demonstrar que a operação completa ou é revertida sem saldo incoerente.

## 09 — Index

**Competência** Índices e planos de consulta

**Missão** Comparar caminhos de busca em um acervo de tamanho variável.

**Evidência de domínio** Justificar um índice a partir do filtro e reconhecer custo de escrita.

## 10 — Beyond SQL

**Competência** Modelos não relacionais e busca vetorial

**Missão** Comparar registros flexíveis, tabelas e busca de documentos semelhantes.

**Evidência de domínio** Explicar a escolha do modelo e distinguir similaridade de igualdade.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## O mapa perdido

**Cenário** Clientes e pedidos foram catalogados separadamente; a assembleia precisa saber quais clientes fizeram compras e quanto gastaram. O acervo didático tem clientes sem pedidos e clientes com vários pedidos.

**Sequência de ação** Inspecionar as chaves; prever a cardinalidade; combinar as tabelas; agrupar por cliente; confrontar a soma dos pedidos com o resultado; decidir se clientes sem compras devem aparecer.

**Critério de sucesso** O resultado conserva a soma de pedidos válidos e explica por que uma junção pode multiplicar linhas. Se houver divergência, o jogador identifica a relação que a produziu.

**Transferência** Uma nova tabela de itens é adicionada. O jogador precisa recalcular o total por pedido antes de agregar por cliente, sem copiar a consulta anterior.

## Operação interrompida

Uma transferência de dez unidades entre dois depósitos falha após a primeira atualização. O jogador escolhe entre confirmar ou reverter o conjunto, testa a recuperação e verifica o saldo total. A evidência é o estado consistente das duas tabelas.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Projetar o acervo de uma comunidade: modelo relacional, dicionário de dados, consultas para três perguntas, verificações de integridade e comparação justificada com um modelo não relacional. A entrega deve incluir resultados verificáveis e uma explicação de cardinalidade.

## MVP e critérios de expansão

Três laboratórios: tabelas e chaves, filtros e ordenação, JOINs com cardinalidade. Usar pequenos acervos controlados, com resultados previsíveis. O primeiro protótipo não precisa de banco vetorial nem de simulação complexa de desempenho.

## Indicadores de aprendizagem

Precisão das previsões de cardinalidade; reconciliação de totais; capacidade de responder a uma pergunta nova; frequência de erros com NULL, filtros e JOINs.

## Acessibilidade

Oferecer modo tabular equivalente ao mapa subterrâneo, leitura linear de relações e chaves, navegação por teclado e indicadores textuais de correspondência. Nenhuma missão pode depender de localizar elementos apenas pela cor.

## Riscos de design e limites

O mapa pode sugerir que cada tabela se relaciona a apenas uma outra. Exibir relações N:N, chaves compostas e estados sem correspondência. Não confundir velocidade simulada com desempenho de um banco real.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
