**CODE FAUNA / PROJETO EDUCACIONAL**

**Finch.stat**

*Observe. Question. Infer.*

| **OBSERVAR**        | **EXPERIMENTAR**          | **INFERIR**         |
|---------------------|---------------------------|---------------------|
| Amostras e variação | Probabilidade e simulação | Evidência e decisão |

# Game Design Document

Estatística descritiva • Probabilidade • Inferência • Estatística aplicada

Uma reserva científica em que cada investigação exige observar a variabilidade, formular uma pergunta, escolher um método e justificar uma conclusão. Finch, um pequeno tentilhão pesquisador, acompanha a descoberta de padrões e a compreensão da incerteza.

16 mundos propostos \| Português e inglês \| Progressão autônoma

Projeto de Yury Cavalcante

Versão 1.0 \| Dezembro de 2026 \| Proposta conceitual

Documento de visão criativa e pedagógica. Não contém código, arquitetura de software nem telas finais. A marca, o currículo e as mecânicas são propostas sujeitas a validação.

**01 / GAME DESIGN DOCUMENT**

# Visão e posicionamento

Finch.stat é um jogo de investigação estatística. O objetivo não é transformar exercícios de cálculo em perguntas de múltipla escolha, mas ensinar a reconhecer o que os dados permitem concluir, o que permanece incerto e como melhorar a qualidade das evidências.

## Identidade do produto

| **Dimensão**   | **Proposta**                                                                           |
|----------------|----------------------------------------------------------------------------------------|
| Categoria      | Core Learning Games — especialização em estatística, com acesso independente.          |
| Gênero         | Simulação de pesquisa de campo, puzzles e laboratório interativo.                      |
| Público        | Iniciantes, estudantes de dados, pesquisadores e profissionais de tecnologia.          |
| Pré-requisitos | Aritmética escolar; revisão de frações, porcentagem e gráficos. Não exige programação. |
| Objetivo       | Construir raciocínio estatístico, da descrição de dados à inferência e comunicação.    |

## Complementaridade dentro da coleção

| **Jogo**      | **Fronteira de aprendizagem**                                                                                        |
|---------------|----------------------------------------------------------------------------------------------------------------------|
| Sepia.lab     | Introdução à investigação com dados e IA; Finch aprofunda fundamentos, suposições e inferência.                      |
| Nautilus.math | Formalização matemática, álgebra e geometria; Finch concentra-se na variabilidade e na incerteza.                    |
| Coral.py      | Implementação em Python; Finch ensina a selecionar, interpretar e justificar métodos independentemente da linguagem. |

Posicionamento proposto: jogo autônomo, recomendado como aprofundamento de ciência de dados e IA, sem se tornar pré-requisito obrigatório para outros títulos.

**02 / GAME DESIGN DOCUMENT**

# Universo, narrativa e personagens

A Reserva Avelã reúne bosques, campos, lagos e estações de observação. Um conselho científico precisa tomar decisões de conservação, mas os levantamentos apresentam diferenças entre regiões, estações e instrumentos. O jogador chega como pesquisador aprendiz para reconstruir a confiança nas evidências.

## A jornada em quatro atos

| **Ato**         | **Conflito e transformação**                                                                                                                 |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| I · Observe     | Os registros são abundantes, porém desorganizados. O jogador aprende a descrever, comparar e reconhecer vieses.                              |
| II · Experiment | Eventos variáveis desafiam as primeiras explicações. O jogador simula fenômenos, amostra populações e observa a distribuição de estimadores. |
| III · Infer     | O conselho exige conclusões justificadas. O jogador estima efeitos, testa hipóteses e mede incerteza.                                        |
| IV · Advise     | Decisões precisam integrar evidências conflitantes. O jogador planeja estudos, ajusta modelos e apresenta um relatório final.                |

## Personagens

Finch — tentilhão pesquisador e mentor. A diversidade de características observáveis entre indivíduos inspira o tema da variabilidade; a metáfora não substitui explicações de evolução ou de estatística.

Bruma — guardiã dos registros, ensina proveniência, unidades e qualidade. Tília — naturalista de campo, apresenta estratégias de amostragem. Atlas — responsável pelo conselho, solicita justificativas e questiona afirmações excessivamente confiantes.

## Tom e conflito

Curioso, investigativo e acolhedor. Não há um vilão: os obstáculos são ruído, vieses, limitações de recursos e conclusões precipitadas. Errar é oportunidade de revisão; uma conclusão inconclusiva bem fundamentada é uma vitória legítima.

**03 / GAME DESIGN DOCUMENT**

# Identidade visual e experiência

Direção artística: caderno naturalista interativo, ilustração botânica editorial, mapas topográficos e gráficos animados. A reserva é representada por pranchas de campo, recortes de papel e texturas discretas. Diferentemente do retrofuturismo de Sepia.lab, Finch.stat privilegia observação, desenho científico e instrumentos analógicos estilizados.

## Paleta proposta

| **Cor**        | **Hex**  | **Função**                                     |
|----------------|----------|------------------------------------------------|
| Verde floresta | \#386C59 | Navegação, identidade e elementos estáveis.    |
| Marfim         | \#F7F4EA | Papel e superfícies de leitura.                |
| Grafite        | \#263B38 | Texto e eixos de gráficos.                     |
| Ocre           | \#B77A40 | Destaques, observações e instrumentos.         |
| Azul ardósia   | \#557D9B | Séries comparativas, estimativas e intervalos. |

## Interface e paisagem sonora

Mapa da reserva, diário de campo, bancada de experimentação, visualização de dados e painel de conclusão. Cada tela enfatiza uma decisão principal. Controles incluem seletores de amostra, comparadores de gráficos e sliders; o jogador também pode editar valores diretamente com teclado. Sons de ambiente natural e instrumentos leves são opcionais e nunca transmitem informação indispensável.

## Regras para visualização

Gráficos incluem título, unidades, eixos legíveis, legenda quando necessária e alternativa textual ou tabela. Não se usa cor como único indicador. Escalas são explicitadas; animações podem ser pausadas, e uma alternativa estática apresenta o mesmo resultado. A estética de caderno não deve reduzir contraste nem legibilidade.

**04 / GAME DESIGN DOCUMENT**

# Mecânicas e progressão

O ciclo central reproduz o processo de investigação estatística. Antes de receber uma técnica, o jogador entende a pergunta e decide quais evidências precisa obter. A simulação permite repetir experiências e distinguir um resultado particular de um comportamento de longo prazo.

| **Etapa**     | **Ação do jogador**                                   | **Retorno**                         |
|---------------|-------------------------------------------------------|-------------------------------------|
| 1\. Perguntar | Definir população, desfecho e hipótese.               | Mentoria sobre ambiguidades.        |
| 2\. Coletar   | Selecionar locais, indivíduos e método de amostragem. | Dados, custo e diagnóstico de viés. |
| 3\. Explorar  | Construir gráficos e resumos.                         | Padrões, dispersão e alertas.       |
| 4\. Inferir   | Escolher método, simular ou calcular.                 | Estimativa, incerteza e condições.  |
| 5\. Comunicar | Redigir ou selecionar justificativa.                  | Rubrica e consequências narrativas. |
| 6\. Revisar   | Comparar soluções e corrigir hipóteses.               | Desbloqueio por competência.        |

## Tipos de atividade

Puzzles de seleção de amostras; ordenação de etapas; manipulação de distribuições; previsão de resultados antes da simulação; comparação de métodos; interpretação de relatórios; missões abertas com diferentes soluções válidas.

## Progressão e recompensas

XP registra prática, mas não substitui domínio. Cada mundo termina com desafio de transferência. Insígnias reconhecem amostragem, leitura crítica, inferência e comunicação. A revisão espaçada recupera conceitos em contextos diferentes, sem penalizar ausências. O jogador pode repetir missões sem perder progresso.

**05 / GAME DESIGN DOCUMENT**

# Currículo I — Observe

Ato I: construir alfabetização estatística, identificar como uma informação foi produzida e entender a variabilidade antes de calcular probabilidades.

| **Mundo**        | **Conteúdo e competência**                                                                                              | **Missão de domínio**                                                                          |
|------------------|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| 01 · Field Notes | Pergunta estatística; população, unidade, variáveis quantitativas e qualitativas; escalas e dados ausentes.             | Organizar os registros de três habitats e declarar a população-alvo.                           |
| 02 · Survey      | Censo, amostra aleatória simples, estratificação, conveniência, não resposta, viés de seleção e medição.                | Planejar levantamento que represente habitats sem confundir quantidade com representatividade. |
| 03 · Shape       | Média, mediana, moda, quantis, amplitude, variância, desvio padrão, IQR, histogramas e boxplots.                        | Comparar distribuição de duas estações, justificando a medida de centro e dispersão.           |
| 04 · Relations   | Tabelas de contingência, frequências condicionais, dispersão, correlação de Pearson/Spearman, outliers e confundimento. | Investigar associação entre chuva e observações, sem afirmar causalidade.                      |

## Checkpoint do ato

O conselho recebe dois relatórios com médias semelhantes, mas dispersões e coberturas de amostragem distintas. O jogador escolhe gráficos, explica as diferenças e identifica se a comparação é defensável. O sucesso exige reconhecer pelo menos uma limitação relevante e não apenas acertar um número.

## Equívocos a combater

Amostra grande não é necessariamente representativa; média não descreve toda a distribuição; ausência de correlação linear não implica ausência de relação; dados ausentes não são automaticamente zeros.

**06 / GAME DESIGN DOCUMENT**

# Currículo II — Experiment

Ato II: reconhecer a aleatoriedade, construir modelos probabilísticos e compreender o comportamento de estatísticas em amostras repetidas.

| **Mundo**         | **Conteúdo e competência**                                                                                                      | **Missão de domínio**                                                                             |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| 05 · Chance       | Espaço amostral, eventos, união e interseção, complemento, probabilidade condicional, independência e árvore de probabilidades. | Avaliar chances de detecção em diferentes condições e distinguir independência de exclusão mútua. |
| 06 · Models       | Variáveis aleatórias, esperança e variância; Bernoulli, binomial, Poisson, normal e uniforme; condições de aplicação.           | Selecionar uma distribuição para contagens ou medições e justificar suas hipóteses.               |
| 07 · Repetition   | Simulação de Monte Carlo, frequência relativa, lei dos grandes números e diferença entre processo e observação.                 | Repetir um levantamento virtual e comparar frequências com probabilidades esperadas.              |
| 08 · Sampling Lab | Distribuições amostrais, erro padrão, teorema central do limite e efeitos de tamanho amostral.                                  | Comparar médias de amostras de tamanhos diferentes e interpretar sua variabilidade.               |

## Checkpoint do ato

O jogador observa uma população assimétrica, coleta repetidamente amostras independentes e compara as distribuições das médias. Deve prever que o erro padrão tende a diminuir com o tamanho da amostra sob condições adequadas e reconhecer que a distribuição original não precisa tornar-se normal.

## Equívocos a combater

Uma sequência de resultados não torna o próximo evento independente “devido”; a lei dos grandes números não garante convergência exata em uma amostra finita; o TCL depende de condições e não afirma que os dados brutos se tornam normais.

**07 / GAME DESIGN DOCUMENT**

# Currículo III — Infer

Ato III: estimar parâmetros, quantificar incerteza e avaliar hipóteses com critérios definidos antes de olhar os resultados.

| **Mundo**       | **Conteúdo e competência**                                                                                                                     | **Missão de domínio**                                                                         |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| 09 · Estimate   | Estimativas pontuais, viés, erro padrão, intervalos de confiança para médias e proporções; t de Student e condições.                           | Construir e interpretar um intervalo de confiança e comparar precisão entre planos amostrais. |
| 10 · Resample   | Bootstrap, distribuições de reamostragem, testes por permutação, intercambiabilidade e limites em amostras dependentes.                        | Reamostrar registros para estimar incerteza e justificar a unidade de reamostragem.           |
| 11 · Hypotheses | Hipóteses nula/alternativa, estatística de teste, p-valor, significância, erros I e II, poder e tamanho de efeito.                             | Avaliar evidência sem confundir p-valor com probabilidade de a hipótese nula ser verdadeira.  |
| 12 · Compare    | Comparações de médias e proporções; testes t pareado/independente, qui-quadrado, ANOVA, comparações múltiplas e alternativas não paramétricas. | Escolher teste conforme desenho, tipo de dado, dependência e hipóteses.                       |

## Checkpoint do ato

O conselho recebe estudos com tamanhos amostrais distintos e resultados aparentemente contraditórios. O jogador interpreta efeitos, intervalos, significância e qualidade do desenho, e propõe uma coleta adicional quando necessário.

## Equívocos a combater

Um intervalo frequencista de 95% não atribui probabilidade de 95% ao parâmetro fixo no intervalo observado; não rejeitar H0 não prova igualdade; significância estatística não implica importância prática.

**08 / GAME DESIGN DOCUMENT**

# Currículo IV — Advise

Ato IV: integrar modelos, desenho de pesquisa e comunicação. O jogador passa de investigador a responsável por uma recomendação auditável.

| **Mundo**              | **Conteúdo e competência**                                                                                                                    | **Missão de domínio**                                                                          |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| 13 · Regression        | Regressão linear simples/múltipla, coeficientes, resíduos, R², intervalos de confiança/predição, multicolinearidade e introdução à logística. | Explicar uma associação ajustada, diagnosticar resíduos e evitar extrapolação sem evidência.   |
| 14 · Experiment Design | Randomização, controle, bloqueio, replicação, fatorial introdutório, causalidade, confundimento e poder amostral.                             | Planejar uma intervenção controlada e distinguir unidades experimentais de medições repetidas. |
| 15 · Bayes             | Probabilidade condicional, teorema de Bayes, prior, verossimilhança, posterior e intervalos de credibilidade; sensibilidade ao prior.         | Atualizar estimativa com novas observações, comparando pressupostos iniciais.                  |
| 16 · Evidence          | Síntese de evidências, dados faltantes, multiplicidade, transparência, comunicação de incerteza e relatório final.                            | Apresentar uma decisão justificada, com limitações, métodos e próximos passos.                 |

## Extensões após a campanha

Desafios opcionais: séries temporais, autocorrelação, controle estatístico de processos, sobrevivência, modelos hierárquicos e inferência causal avançada. São expansões propostas; não são exigidas para conclusão dos 16 mundos.

## Checkpoint do ato

Defender uma recomendação perante o conselho, respondendo a uma objeção sobre validade, uma sobre interpretação e outra sobre aplicabilidade. A conclusão pode recomendar ação, nova coleta ou nenhuma mudança.

**09 / GAME DESIGN DOCUMENT**

# Missões exemplificativas

## Missão A — O levantamento desigual (mundo 02)

A reserva possui 100 locais, 80 no bosque e 20 no campo. Um observador visita somente os locais próximos da trilha. O jogador recebe um orçamento de 20 visitas e pode comparar estratégias. Uma amostra estratificada proporcional selecionaria aleatoriamente 16 locais do bosque e 4 do campo; outras alocações podem ser válidas com ponderação e justificativa. A interface revela o risco de subcobertura. Critério: explicitar população, seleção aleatória e limites de generalização.

## Missão B — O intervalo que se move (mundo 09)

Em uma população simulada com desvio padrão conhecido de 10 unidades, uma amostra aleatória independente de 25 observações apresenta média 50. Sob o modelo normal, o erro padrão é 2; o intervalo de confiança normal de 95% é aproximadamente \[46,08; 53,92\]. O jogador repete a coleta e observa quantos intervalos incluem o parâmetro verdadeiro. Critério: interpretar cobertura de longo prazo, sem atribuir probabilidade posterior ao parâmetro fixo.

## Missão C — Evidência ou ruído? (mundo 11)

Um estudo controlado fictício encontra diferença média de 0,4 unidade, com p = 0,03 e intervalo de 95% \[0,04; 0,76\], enquanto o efeito mínimo relevante definido previamente é 1 unidade. O jogador precisa explicar que o resultado é estatisticamente significativo ao nível de 5%, mas não alcança o limiar de relevância prática. Critério: não confundir significância com utilidade e discutir a precisão.

## Missão D — A decisão do conselho (mundo 14)

O conselho quer testar um novo manejo em 24 parcelas. O jogador define desfecho, alocação aleatória, controle e bloqueio por habitat. Várias medições na mesma parcela não contam como novas parcelas independentes. Critério: justificar a unidade experimental, evitar pseudorreplicação e planejar a análise antes de observar resultados.

Todos os números desta página são cenários didáticos simulados, não resultados científicos reais.

**10 / GAME DESIGN DOCUMENT**

# Projeto final e avaliação

## Projeto final — O estado da Reserva Avelã

O conselho pergunta se um novo manejo está associado à melhora de um indicador ecológico e se há evidência suficiente para ampliar a intervenção. O jogador recebe registros, metadados, limitações de coleta e orçamento para uma investigação complementar. Pode propor um estudo, explorar dados existentes e recomendar ação ou nova coleta. O relatório final deve separar associação de efeito causal.

| **Dimensão**           | **Peso proposto** | **Evidência de domínio**                                          |
|------------------------|-------------------|-------------------------------------------------------------------|
| Pergunta e desenho     | 20%               | População, variável, estimando e método de coleta definidos.      |
| Exploração e qualidade | 20%               | Resumos adequados, dados faltantes e vieses discutidos.           |
| Inferência e método    | 25%               | Método compatível, hipóteses verificadas, incerteza quantificada. |
| Interpretação          | 25%               | Efeito, relevância, limites e causalidade tratados corretamente.  |
| Comunicação            | 10%               | Conclusão clara, reproduzível e proporcional à evidência.         |

Conclusão proposta: pelo menos 80/100 na rubrica e correção de erros críticos, como declarar causalidade sem desenho defensável ou interpretar p-valor como probabilidade de H0. O jogador pode revisar e reenviar; o certificado registra conclusão do jogo, não acreditação profissional.

## Avaliação e retenção

Diagnóstico inicial opcional; feedback explicativo por tentativa; desafios com contextos inéditos; revisão após intervalos crescentes; avaliação de transferência e retenção. Os limiares devem ser testados com estudantes e especialistas antes de se tornarem regras definitivas.

**11 / GAME DESIGN DOCUMENT**

# Escopo, qualidade e referências

## MVP e expansão

Primeira entrega proposta: mundos 01–04, diário de campo, mapa, desafios de transferência e uma bancada de gráficos. Segunda entrega: mundos 05–08 com simulações. Terceira: inferência e reamostragem. Quarta: regressão, experimentos, Bayes e projeto final. Não há compromisso de datas.

## Qualidade, inclusão e governança

Revisão independente por especialista em estatística; respostas verificadas e casos-limite testados; fontes e licenças registradas; dados reais públicos utilizados quando adequados, com metadados e limitações. Simulações explicitamente rotuladas. Português e inglês revisados; navegação por teclado, alternativas textuais, contraste, redução de movimento e ausência de tempo obrigatório.

## Indicadores de validação

Comparar desempenho pré/pós em problemas inéditos, retenção após intervalo, frequência de equívocos críticos, abandono por mundo e barreiras de acessibilidade. Não confundir XP ou duração de sessão com aprendizagem. Dados de avaliação devem ser minimizados e tratados com privacidade.

## Referências pedagógicas e de conteúdo

American Statistical Association — GAISE College Report — Raciocínio estatístico, ensino conceitual e processo de investigação.

https://asacollegegaise.org/

OpenIntro — OpenIntro Statistics — Base para probabilidade, inferência e regressão.

https://www.openintro.org/book/os/

OpenIntro — Introduction to Modern Statistics — Exploração, reamostragem e inferência moderna.

https://www.openintro.org/book/ims/

NIST/SEMATECH — Engineering Statistics Handbook — Referência para experimentação, análise exploratória e aplicações.

https://www.nist.gov/programs-projects/nistsematech-engineering-statistics-handbook

Decisões em aberto: disponibilidade do nome Finch.stat, categoria definitiva, revisão curricular, licenciamento dos dados e viabilidade das mecânicas. O GDD não representa um produto lançado.
