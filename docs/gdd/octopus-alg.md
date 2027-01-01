> **Nota (31/12/2026):** o jogo está no ar com os 12 mundos. A versão 1.1 acrescenta a missão "Quatro rotas pela mesma grade", sobre percorrer matrizes, ao mundo Arrays (decisão 0053). A missão está no jogo desde 01/01/2027, como missão extra: conta no progresso, mas não é exigida para o certificado. O restante do texto é o conceito original.

CONCEPÇÃO DE PRODUTO • VERSÃO 1.1 • DEZEMBRO DE 2026

Octopus.alg

## Fundamentos de algoritmos e estruturas de dados

Many paths. Better solutions.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Polvo · Labirinto de Oito Braços                         |
| Status                                       | Conceitual — não implementado                            |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

Um arquivo submerso perdeu as rotas de acesso. O polvo Octo precisa organizar os registros e encontrar caminhos eficientes, sob restrições de tempo e memória.

Sepia.lab ensina lógica elementar; Octopus.alg aprofunda escolha, correção e complexidade de algoritmos. Coral.py pode ser usado como oficina opcional.

## Público e entrada

Estudantes que já entendem variáveis, condições e laços; introdução visual sem código obrigatório.

## Direção artística e sonora

Arte geométrica, puzzles topológicos e linhas que se ramificam. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Polvo é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Labirinto de Oito Braços.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**       | **Competência**                            | **Missão prática**                                  |
|-----------------|--------------------------------------------|-----------------------------------------------------|
| 01 · Steps      | Decomposição, invariantes, pseudocódigo    | Ordenar instruções e prever estados                 |
| 02 · Cost       | Big O, tempo e espaço, melhor/pior caso    | Comparar contagem de operações para vários tamanhos |
| 03 · Arrays     | Vetores, matrizes, índices, listas encadeadas | Inserir, acessar e remover registros; percorrer uma grade em quatro ordens |
| 04 · Stacks     | Pilhas, filas e deque                      | Organizar pedidos de passagem                       |
| 05 · Lookup     | Hashing, colisões, conjuntos e mapas       | Escolher estratégia de consulta                     |
| 06 · Search     | Busca linear e binária, pré-condições      | Localizar chaves em acervos                         |
| 07 · Sort       | Ordenação, estabilidade, merge e quicksort | Comparar estratégias em listas distintas            |
| 08 · Recursion  | Caso base, pilha de chamadas e divisão     | Resolver câmaras recursivas                         |
| 09 · Trees      | Árvores, BST, heaps                        | Manter fila de prioridade e pesquisar               |
| 10 · Graphs     | BFS, DFS, caminhos mínimos                 | Mapear rotas e custos não negativos                 |
| 11 · Strategies | Guloso, programação dinâmica, backtracking | Escolher solução sob restrições                     |
| 12 · Proof      | Correção, testes e trade-offs              | Defender uma solução com evidências                 |

## Progressão

Ato I — reconhecer e interpretar; Ato II — aplicar e construir; Ato III — comparar e diagnosticar; Ato IV — integrar e defender. As dificuldades crescem pela complexidade do problema, não pela velocidade exigida.

# 03 Mecânicas e experiência do jogador

## Ciclo de jogo

| **Etapa**       | **Experiência**                                |
|-----------------|------------------------------------------------|
| 01 · Observar   | Receber contexto e identificar o problema.     |
| 02 · Prever     | Registrar hipótese ou resultado esperado.      |
| 03 · Construir  | Manipular o ambiente, parâmetros ou artefatos. |
| 04 · Testar     | Comparar resultado observado com critérios.    |
| 05 · Refletir   | Explicar erro, alternativa e limite.           |
| 06 · Transferir | Resolver situação nova com menor apoio.        |

## Missão demonstrativa — A rota mais curta

Um mapa com cinco vértices A, B, C, D, E tem arestas A–B=2, B–E=5, A–C=3, C–D=1, D–E=1. A missão pede a rota de menor custo de A até E.

O jogador seleciona uma estratégia, avança passo a passo, observa a fila e compara o caminho por número de arestas com o caminho ponderado.

Critério verificável: A–C–D–E custa 5; A–B–E custa 7. BFS sem pesos não garante menor custo ponderado. Dijkstra é aplicável com pesos não negativos.

Transferência: Alterar o custo C–D para 4 e reconstruir a rota, justificando o critério.

## Missão — Quatro rotas pela mesma grade

Uma parede do arquivo tem gavetas em linhas e colunas, e Octo precisa abrir todas, cada uma uma única vez. A ordem muda conforme o pedido. O jogador prevê a próxima gaveta, e a grade acende na ordem visitada, com a linha do pseudocódigo destacada ao lado.

A grade de exemplo tem 3 linhas e 4 colunas, numeradas de 1 a 12 da esquerda para a direita e de cima para baixo:

| **Percurso**     | **Regra**                                                                                   | **Ordem esperada**                   |
|------------------|---------------------------------------------------------------------------------------------|--------------------------------------|
| Linha a linha    | Cada linha da esquerda para a direita                                                       | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| Em cobra         | Uma linha para a direita, a seguinte para a esquerda                                        | 1, 2, 3, 4, 8, 7, 6, 5, 9, 10, 11, 12 |
| Na diagonal      | Gavetas em que linha + coluna dá o mesmo valor, de cima para baixo                          | 1, 2, 5, 3, 6, 9, 4, 7, 10, 8, 11, 12 |
| Em espiral       | Contorna a borda no sentido horário e encolhe os quatro limites a cada lado percorrido       | 1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7 |

O jogador começa em linha a linha e em cobra, com apoio, e chega à diagonal e à espiral com menos pistas.

Critério verificável: cada gaveta é visitada exatamente uma vez, nenhum índice sai da grade e a grade original não é alterada. Os quatro percursos fazem linhas × colunas visitas; o que muda é a ordem, não o custo em Big O.

Erros a provocar: trocar linha por coluna, supor que a grade é sempre quadrada e, na espiral, repetir gavetas quando sobra uma única linha ou coluna.

Transferência: refazer a espiral em uma grade de 1 linha e em outra de 4 linhas e 5 colunas, e dizer qual percurso serve para ler um texto e qual serve para um robô que não pode voltar ao início da linha. Citar que o tema é comum em entrevistas técnicas, sem prometer aprovação.

Acessibilidade: a ordem também aparece em números e em texto, não só na luz; o jogador avança passo a passo pelo teclado, e com movimento reduzido a sequência é mostrada sem animação.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Projetar um indexador e planejador de rotas para um acervo; apresentar testes, complexidade e comparação de alternativas.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

A missão acrescentada na versão 1.1 não muda o mínimo do certificado, que continua em 60 unidades. Quem já concluiu mantém o certificado.

## MVP e evolução

Primeiro recorte: Steps, Cost, Arrays, Search. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Medir operações, não velocidade do dispositivo; não premiar uma estratégia que viole pré-condições. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://csed.acm.org/knowledge-areas/
