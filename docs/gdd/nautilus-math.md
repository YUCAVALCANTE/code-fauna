**CODE FAUNA / GAME DESIGN DOCUMENT**

**Nautilus.math**

Discover the patterns of nature.

**Matemática computacional**

Um mundo abstrato muda de forma à medida que relações matemáticas são descobertas. Nautilus acompanha o jogador por espaços, padrões, grafos e transformações que respondem às escolhas feitas no laboratório.

Mascote: Náutilo \| Direção artística: Arte generativa

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Construir intuição matemática e conectá-la a definições, cálculos e justificativas. Ensinar ferramentas úteis à computação e à inteligência artificial sem reduzir matemática a uma coleção de fórmulas memorizadas.

## Público e fronteiras

Pessoas com aritmética escolar básica, estudantes de programação e profissionais que desejam compreender os fundamentos matemáticos de dados e algoritmos. Cada mundo oferece revisão de pré-requisitos.

Nautilus.math trata formalização matemática; Sepia.lab aplica conceitos à investigação científica; Coral.py ensina implementação. A visualização apoia o raciocínio, mas não constitui demonstração por si só.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                         |
|---------|---------------------------------------------------------------------|
| **01**  | Relações: descobrir conjuntos, lógica e combinações.                |
| **02**  | Transformações: manipular vetores, matrizes e espaços.              |
| **03**  | Estruturas: explorar geometria, grafos e variação.                  |
| **04**  | Otimização: aproximar soluções, avaliar erros e justificar métodos. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                         |
|----------------|---------------------------------------------------------------------------|
| **Nautilus**   | Explorador; convida a prever relações e comparar resultados.              |
| **Axiom**      | Guardião das definições; exige que a intuição seja formalizada.           |
| **Delta**      | Observador; propõe casos-limite, contraexemplos e verificações numéricas. |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Espirais, formas vetoriais, grafos, padrões generativos, azul profundo e dourado. Grade cartesiana e rótulos legíveis sobre fundo neutro. A concha inspira padrões naturais, sem pressupor que siga exatamente a proporção áurea.

## Paisagem sonora

Texturas harmônicas discretas e sonificação opcional de mudanças. A interpretação matemática sempre dispõe de alternativa visual ou textual.

## Metáfora pedagógica e seus limites

Formas → objetos matemáticos; movimentos → transformações; conexões → relações e grafos. Toda metáfora deve vir acompanhada de parâmetros, unidades e definições; gráficos não substituem prova formal.

## Paleta de referência

| \#233C61 | \#C19C55 | \#7089A3 | \#7AA9A2 | \#F5F0DE |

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

| **Etapa** | **Ação do jogador**                   |
|-----------|---------------------------------------|
| **01**    | Observar problema ou padrão           |
| **02**    | Prever resultado ou formular hipótese |
| **03**    | Manipular parâmetros e calcular       |
| **04**    | Comparar representação e definição    |
| **05**    | Justificar e testar um caso novo      |

## Formatos de atividades

Manipulação de vetores e matrizes; construção de conjuntos; classificação de proposições; leitura de grafos; comparação de métricas; exploração de gradientes; estimativa e análise de erros.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Sets

**Competência** Conjuntos, relações e operações

**Missão** Construir interseções e uniões de grupos de objetos.

**Evidência de domínio** Calcular cardinalidade sem contar elementos repetidos.

## 02 — Logic

**Competência** Proposições, lógica e combinatória

**Missão** Construir tabelas-verdade e contar arranjos com restrições.

**Evidência de domínio** Justificar a validade de proposições e distinguir ordem de escolha.

## 03 — Vectors

**Competência** Vetores, norma e produtos

**Missão** Modificar direção e magnitude de dois vetores.

**Evidência de domínio** Calcular norma e produto escalar e interpretar o resultado.

## 04 — Matrices

**Competência** Matrizes e transformações

**Missão** Aplicar transformações a uma forma em duas dimensões.

**Evidência de domínio** Prever efeitos e explicar por que a ordem da composição pode importar.

## 05 — Spaces

**Competência** Bases, dimensão e métricas

**Missão** Comparar pontos e direções em espaços de duas ou mais dimensões.

**Evidência de domínio** Distinguir distância, similaridade, dimensão e representação.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Geometry

**Competência** Geometria computacional

**Missão** Determinar interseções, posições e distâncias de objetos.

**Evidência de domínio** Validar o resultado em casos típicos e casos de fronteira.

## 07 — Graphs

**Competência** Teoria dos grafos

**Missão** Construir rotas entre vértices com pesos.

**Evidência de domínio** Justificar um caminho de menor custo segundo pesos definidos.

## 08 — Change

**Competência** Derivadas e gradientes

**Missão** Observar a variação de uma função e sua inclinação local.

**Evidência de domínio** Relacionar derivada ou gradiente à mudança, distinguindo valor e taxa.

## 09 — Optimize

**Competência** Funções objetivo e restrições

**Missão** Explorar candidatos em um problema com região viável.

**Evidência de domínio** Escolher solução admissível e justificar o valor da função objetivo.

## 10 — Approximate

**Competência** Métodos numéricos e erros

**Missão** Comparar aproximações sob diferentes tolerâncias.

**Evidência de domínio** Explicar erro, critério de parada e limites da solução aproximada.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## O mapa de similaridades

**Cenário** Três vetores aparecem no plano. O observatório precisa localizar vizinhos, mas a ordem dos vizinhos muda conforme a medida escolhida.

**Sequência de ação** Comparar distâncias euclidianas; calcular similaridade de cosseno para vetores não nulos; variar magnitudes e direções; comparar ordenações; explicar qual medida atende à pergunta.

**Critério de sucesso** O jogador calcula corretamente os valores, identifica que cosseno compara orientação e que distância euclidiana mede separação no espaço, e justifica a escolha sem tratar medidas como equivalentes.

**Transferência** Introduzir um vetor nulo. Reconhecer que a similaridade de cosseno usual é indefinida nesse caso e explicar como o laboratório deve sinalizar a condição.

## A rota de menor custo

Dois caminhos ligam os mesmos pontos de um grafo: o de menos arestas tem custo total maior. O jogador soma os pesos, compara alternativas e demonstra que menor número de etapas não implica menor custo.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Escolher um problema computacional de geometria, grafos ou otimização. Apresentar representação formal, cálculo, visualização, hipótese, validação por casos-limite e discussão de erros ou limitações. Conectar a um uso em Sepia.lab, Tern.net ou Mole.sql.

## MVP e critérios de expansão

Conjuntos, vetores e transformações em 2D, com controle direto de parâmetros, valores exatos quando aplicáveis e explicação textual. Adiar espaços de alta dimensão e métodos numéricos avançados até validar compreensão.

## Indicadores de aprendizagem

Precisão de cálculos; capacidade de prever transformações; distinção entre aproximação e prova; reconhecimento de casos-limite e escolha justificada de medidas.

## Acessibilidade

Exibir coordenadas, expressões e descrições em texto; oferecer controles numéricos além de arrastar objetos; gráficos com rótulos e padrões; animação pausável; alternativas estáticas e navegação por teclado.

## Riscos de design e limites

Arte generativa pode induzir generalizações a partir de poucos exemplos. Exigir justificativa, contraexemplo e condições de validade. Não apresentar padrões naturais como prova da proporção áurea.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
