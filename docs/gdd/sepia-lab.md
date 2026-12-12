**CODE FAUNA / PROJECT 04**

**Sepia.lab**

*Think. Discover. Learn.*

<img src="img/sepia-lab/media/image1.png" style="width:6.49606in;height:3.11811in" alt="Arte conceitual original — estudo de ambientação, não uma tela do jogo." />

Arte conceitual original — estudo de ambientação, não uma tela do jogo.

# Game Design Document

Lógica de programação • Ciência de dados • Inteligência artificial

Versão 1.0 \| Proposta conceitual \| Dezembro de 2026  
Projeto de Yury Cavalcante

Documento de visão criativa e pedagógica. Não define linguagem de implementação, arquitetura de software ou infraestrutura.

**CHAPTER 01 / SEPIA.LAB**

# Visão de produto

Sepia.lab é uma aventura de investigação em que o jogador aprende a transformar perguntas em experimentos, dados em evidências e modelos em decisões justificadas.

## Identidade e proposta de valor

O laboratório não apresenta programação como uma coleção de comandos. O jogador começa com instruções simples, observa o comportamento de sistemas e, gradualmente, aprende a formalizar regras, analisar fenômenos, estimar incerteza e avaliar inteligência artificial. A sépia é o símbolo da adaptação: muda de padrão diante do ambiente, mas a metáfora não deve sugerir que todo mecanismo biológico seja uma IA.

| **Dimensão**   | **Definição proposta**                                                            |
|----------------|-----------------------------------------------------------------------------------|
| **Gênero**     | Puzzle científico, investigação e simulação interativa.                           |
| **Público**    | Iniciantes absolutos; estudantes, profissionais em transição e curiosos sobre IA. |
| **Formato**    | Sessões de 5–15 minutos; investigações maiores opcionais.                         |
| **Idiomas**    | Português e inglês, com vocabulário técnico equivalente.                          |
| **Modelo**     | Gratuito e open source como intenção, sujeito a definição de licença.             |
| **Plataforma** | Experiência web, pensada para teclado, toque e diferentes telas.                  |

## Pilares de design

Experimentação antes da abstração: manipular, prever, observar e só então formalizar. Rigor sem barreiras: termos científicos aparecem com exemplos e explicações. Agência: há várias estratégias válidas, mas conclusões exigem evidência. Responsabilidade: a possibilidade de não usar IA é uma decisão legítima.

## Fronteira com Coral.py

Coral.py ensina a escrever e executar Python, inclusive aplicações em dados. Sepia.lab ensina a decidir o que investigar, por que escolher um método, como validar resultados e quando desconfiar de uma previsão. O código pode aparecer como representação opcional de uma ideia, não como pré-requisito para avançar.

**CHAPTER 02 / SEPIA.LAB**

# Universo e narrativa

O Observatório Nereida perdeu parte de sua capacidade de interpretar os sinais do oceano. Os sensores continuam enviando registros, mas há medições incompletas, classificações contraditórias e previsões pouco confiáveis.

## Premissa

O jogador é um pesquisador recém-chegado ao laboratório. Sepia, a pequena sépia exploradora, guia o percurso por módulos submersos. Cada missão recupera uma capacidade científica do observatório, e não apenas uma peça física. O antagonista é a incerteza mal interpretada: ruído, dados incompletos, suposições e modelos que parecem bons, mas falham.

| **Ato**            | **Transformação narrativa**                | **Competência**                 |
|--------------------|--------------------------------------------|---------------------------------|
| **I · Acordar**    | Reativar sondas e organizar instruções.    | Pensamento computacional.       |
| **II · Observar**  | Recuperar registros e investigar padrões.  | Ciência de dados e estatística. |
| **III · Aprender** | Construir e avaliar sistemas preditivos.   | Aprendizado de máquina.         |
| **IV · Decidir**   | Emitir recomendações e reconhecer limites. | IA responsável e síntese.       |

## Personagens

Sepia — guia curioso e expressivo, muda de padrões conforme a etapa da investigação. Não entrega respostas prontas; pergunta o que o jogador espera observar. Echo — sonda autônoma, apresenta registros e exige instruções precisas. Ada — arquivista do observatório, explica procedência, unidades e lacunas. Marea — pesquisadora, desafia conclusões apressadas. Lumen — assistente de IA experimental, útil, mas falível; seus erros são oportunidades de verificação.

## Tom narrativo

A linguagem é acolhedora e cientificamente precisa, com humor discreto. As descobertas são proporcionais ao que a evidência permite. Não há emergência artificial, vidas perdidas por erro ou punição por precisar de ajuda. Diálogo exemplar: “O gráfico parece convincente. Que outra explicação poderia produzir esse mesmo padrão?”

**CHAPTER 03 / SEPIA.LAB**

# Direção artística e sonora

A identidade escolhida é uma combinação de ilustração científica 2D, retrofuturismo submarino e gráficos animados. O jogo deve parecer um laboratório ilustrado, não um painel corporativo nem uma interface infantil.

<img src="img/sepia-lab/media/image1.png" style="width:6.49606in;height:3.11811in" alt="Figura 1. Estudo visual: módulos de Nereida, profundidade oceânica e Sepia." />

Figura 1. Estudo visual: módulos de Nereida, profundidade oceânica e Sepia.

| **Cor**            | **Hex**  | **Função visual**                       |
|--------------------|----------|-----------------------------------------|
| **Azul abissal**   | \#183A43 | Fundo, painéis e ambientação.           |
| **Verde petróleo** | \#207C79 | Ações, relações e fluxo científico.     |
| **Âmbar**          | \#D9AA60 | Mascote, descobertas e destaques.       |
| **Marfim**         | \#F6F0DF | Superfícies de leitura e gráficos.      |
| **Coral oxidado**  | \#B9654D | Atenção e anomalias, com ícone e texto. |

## Movimento, tipografia e som

Linhas de sonar, partículas suaves, instrumentos analógicos, mapas batimétricos e cartões com acabamento editorial. Animações mostram operações reais: filtragem, ordenação, agrupamento e mudança de parâmetros. A trilha sonora usa texturas aquáticas, sintetizadores suaves e sons curtos de confirmação. O jogador pode desligar música, efeitos, partículas e movimentos; nada essencial depende de som ou cor.

**CHAPTER 04 / SEPIA.LAB**

# Experiência e mecânicas

Cada investigação possui uma pergunta, um conjunto de evidências e uma decisão. O jogo privilegia manipulação de objetos e interpretação de resultados em vez de questionários longos.

<img src="img/sepia-lab/media/image2.png" style="width:6.49606in;height:1.47244in" alt="Figura 2. Ciclo central da aprendizagem: observar, formular, experimentar, interpretar e revisar." />

Figura 2. Ciclo central da aprendizagem: observar, formular, experimentar, interpretar e revisar.

| **Mecânica**           | **Interação**                                        | **Competência evidenciada**                  |
|------------------------|------------------------------------------------------|----------------------------------------------|
| **Circuito lógico**    | Ordenar blocos, ramificar regras e seguir estados.   | Prever e explicar o fluxo.                   |
| **Mesa de dados**      | Filtrar, corrigir, juntar e rotular registros.       | Justificar transformação e preservar origem. |
| **Sala de gráficos**   | Escolher representações e investigar escalas.        | Ler tendência, dispersão e exceções.         |
| **Simulador**          | Alterar parâmetros, repetir experimentos.            | Distinguir variação de efeito.               |
| **Oficina de modelos** | Ajustar regras, treinar e testar em dados separados. | Comparar desempenho e generalização.         |
| **Caderno de campo**   | Registrar hipótese, conclusão e limitações.          | Comunicar evidência e incerteza.             |

## Feedback e progressão

O retorno deve explicar por que uma escolha funciona, revelar o estado anterior e o posterior e permitir nova tentativa. Dicas em três níveis: pergunta orientadora, exemplo parcialmente resolvido e demonstração completa. A demonstração não conta como domínio; uma missão equivalente confirma a aprendizagem depois.

**CHAPTER 05 / SEPIA.LAB**

# Mapa curricular

São propostos 18 mundos, distribuídos em três eixos de seis mundos. Cada mundo contém lições curtas, uma oficina interativa e uma investigação de transferência. O escopo é planejado, não uma contagem de conteúdo existente.

| **Eixo**   | **Mundo**         | **Competência central**                       |
|------------|-------------------|-----------------------------------------------|
| **Lógica** | 01 · Signal       | Decomposição e algoritmos                     |
| **Lógica** | 02 · Variables    | Estados, tipos e expressões                   |
| **Lógica** | 03 · Gates        | Condições e lógica booleana                   |
| **Lógica** | 04 · Loops        | Repetição e término                           |
| **Lógica** | 05 · Structures   | Coleções, funções e busca                     |
| **Lógica** | 06 · Debug        | Testes, casos-limite e depuração              |
| **Dados**  | 07 · Sampling     | Origem, população, amostra e viés             |
| **Dados**  | 08 · Cleaning     | Qualidade, ausências e duplicidade            |
| **Dados**  | 09 · Distribution | Média, mediana, dispersão e outliers          |
| **Dados**  | 10 · Patterns     | Visualização, correlação e causalidade        |
| **Dados**  | 11 · Chance       | Probabilidade e incerteza                     |
| **Dados**  | 12 · Evidence     | Experimentos, hipóteses e comunicação         |
| **IA**     | 13 · Learning     | Regras, aprendizado e tipos de modelos        |
| **IA**     | 14 · Prediction   | Regressão, classificação e baseline           |
| **IA**     | 15 · Discovery    | Agrupamentos, distância e redução dimensional |
| **IA**     | 16 · Validation   | Treino, validação, teste, métricas e leakage  |
| **IA**     | 17 · Neural       | Redes neurais, embeddings e IA generativa     |
| **IA**     | 18 · Stewardship  | Ética, limites, monitoramento e projeto final |

Pré-requisitos são por competência, não apenas por posição no mapa. Um teste diagnóstico pode liberar mundos, mantendo a revisão de conceitos essenciais. O jogador pode consultar a biblioteca e repetir experiências a qualquer momento.

**CHAPTER 06 / SEPIA.LAB**

# Eixo I — Lógica de programação

O primeiro eixo ensina o jogador a representar um problema e a produzir uma sequência de instruções verificável. A sintaxe é secundária; o objetivo é construir um modelo mental de execução.

| **Mundo**         | **Conteúdos e atividades**                                                                         | **Critério de domínio**                                 |
|-------------------|----------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| **01 Signal**     | Decomposição, sequência, fluxograma e pseudocódigo. Programar rota de uma sonda.                   | Ordenar passos e prever o resultado.                    |
| **02 Variables**  | Tipos, variáveis, atribuição, estado, operadores e precedência. Ajustar leitura de um sensor.      | Rastrear mudanças e distinguir texto de número.         |
| **03 Gates**      | Comparações, AND/OR/NOT, tabelas-verdade e decisões encadeadas. Criar alarme.                      | Testar limites e combinações de condições.              |
| **04 Loops**      | Contadores, repetição por condição e por coleção, término. Escanear amostras.                      | Escolher repetição apropriada e evitar laços infinitos. |
| **05 Structures** | Listas, mapas, funções, parâmetros, retorno, busca linear e ordenação. Organizar inventário.       | Reutilizar procedimentos e explicar resultados.         |
| **06 Debug**      | Erros lógicos, rastreamento, casos de teste, invariantes e noção de eficiência. Reparar protocolo. | Encontrar causa e validar correção em novos casos.      |

## Missão integradora: o protocolo de mergulho

A sonda precisa visitar quatro pontos, registrar profundidade e retornar se a energia ficar abaixo de um limite. O jogador monta o fluxo, prevê a posição final, testa um caso normal e outro no limite. Uma solução que só funciona para a rota exibida não basta: a mesma regra deve funcionar com novos pontos.

## Ponte para dados

Ao final, as leituras produzidas pela sonda viram registros. O jogador percebe que um algoritmo pode gerar dados e que a qualidade do dado depende do procedimento de coleta. A oficina introduz tabelas sem exigir domínio de uma biblioteca de programação.

**CHAPTER 07 / SEPIA.LAB**

# Eixo II — Ciência de dados

O segundo eixo trabalha a investigação completa: perguntar, coletar, preparar, explorar, interpretar e comunicar. O jogador deve distinguir evidência de impressão e uma medida de uma explicação.

| **Mundo**           | **Conteúdos e atividades**                                                                         | **Critério de domínio**                                    |
|---------------------|----------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| **07 Sampling**     | População, amostra, unidades, metadados, seleção e representatividade. Planejar coleta em regiões. | Detectar cobertura insuficiente e justificar amostragem.   |
| **08 Cleaning**     | Dados ausentes, duplicados, tipos, chaves, unidade, filtragem, junções e agregação.                | Corrigir sem apagar informação válida; registrar decisões. |
| **09 Distribution** | Média, mediana, quantis, amplitude, desvio-padrão, histogramas e outliers.                         | Escolher medida adequada e explicar variabilidade.         |
| **10 Patterns**     | Gráficos, dispersão, associação, confundimento, escalas e séries temporais.                        | Descrever padrão sem concluir causalidade indevida.        |
| **11 Chance**       | Probabilidade, independência, condicionais, simulação e noção de intervalo de confiança.           | Distinguir probabilidade, estimativa e certeza.            |
| **12 Evidence**     | Hipóteses, grupo de comparação, randomização, teste, tamanho de efeito e comunicação.              | Defender conclusão com limites e evidência.                |

## Missão integradora: maré de evidências

As leituras indicam queda de oxigênio em uma região. O jogador revisa unidades, duplicidade, cobertura espacial e período, seleciona um gráfico e compara explicações concorrentes. A conclusão pode ser “evidência insuficiente”. O jogo não recompensa a hipótese mais dramática; recompensa a conclusão que os dados sustentam.

## Dados reais e simulados

Dados sintéticos são permitidos nas oficinas quando a finalidade é controlar uma variável didática; serão identificados explicitamente. Investigações com dados públicos reais exigem fonte, licença, período, método de coleta, unidades, limitações e registro de alterações. Não inventar valores atribuídos a instituições.

**CHAPTER 08 / SEPIA.LAB**

# Eixo III — Inteligência artificial

A IA entra depois que o jogador sabe estruturar problemas e examinar dados. O objetivo é desenvolver capacidade de construir, avaliar e questionar modelos, sem confundir previsão, causalidade e compreensão.

| **Mundo**          | **Conteúdos e atividades**                                                                      | **Critério de domínio**                                    |
|--------------------|-------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| **13 Learning**    | Regras fixas x aprendizado; atributos, rótulos, supervisão, agrupamento e introdução a reforço. | Escolher se IA é necessária e qual abordagem faz sentido.  |
| **14 Prediction**  | Regressão, classificação, árvore de decisão, baseline, limiar e função de perda.                | Comparar modelo com referência simples e interpretar erro. |
| **15 Discovery**   | Distância, escala, clustering, k-means, vetores e visualização de dimensões.                    | Explicar efeito da escala e limites de agrupamentos.       |
| **16 Validation**  | Treino/validação/teste, overfitting, leakage, matriz de confusão, precisão, recall e MAE.       | Avaliar em dados não usados no ajuste e escolher métrica.  |
| **17 Neural**      | Neurônios, pesos, camadas, perda, gradiente, embeddings, tokens, atenção e geração.             | Distinguir mecanismo de geração e verificação factual.     |
| **18 Stewardship** | Viés, privacidade, justiça, explicabilidade, drift, monitoramento e supervisão humana.          | Justificar implantação, revisão ou recusa do modelo.       |

## Profundidade matemática em camadas

A primeira camada é visual e intuitiva; a segunda introduz notação e cálculo; a terceira oferece investigações avançadas com vetores, probabilidade condicional, otimização e análise de erros. Nenhuma explicação deve sugerir que um gráfico de duas dimensões representa toda a geometria de um espaço de alta dimensão.

## IA generativa

Lumen produz textos e classificações experimentais. O jogador compara afirmações com registros, identifica respostas plausíveis sem suporte, avalia riscos de exposição de dados e reformula pedidos. Uma resposta fluente não é evidência de verdade; a experiência deve permitir reconhecer e comunicar incerteza.

**CHAPTER 09 / SEPIA.LAB**

# Missões demonstrativas

Os desafios abaixo ilustram a variedade de interações pretendida. São especificações pedagógicas, não conteúdo implementado.

## A. O alarme que não dispara — lógica

Estado inicial: três leituras de profundidade, bateria e temperatura. Regra: acionar retorno quando a bateria for menor ou igual a 20%, independentemente da profundidade. A interface apresenta blocos e um rastreador de condições. O jogador deve prever e testar bateria de 19%, 20% e 21%. Sucesso: todos os casos coerentes; dica: compare o limite com a expressão escolhida.

## B. A média que esconde o problema — estatística

Uma amostra simulada contém 2, 3, 3, 4 e 28 minutos de atraso. Média de 8 minutos; mediana de 3 minutos. A missão pergunta qual medida representa melhor o atraso típico e por que ambas devem ser comunicadas. O jogador visualiza a distribuição e justifica que a média é sensível ao valor extremo, sem removê-lo automaticamente.

## C. Um detector aparentemente perfeito — IA

Cenário simulado: 100 registros, 10 anomalias reais. Um detector marca todos como normais: 90% de acurácia e recall zero para anomalias. O jogador compara com outro detector e analisa falsos negativos, falsos positivos e custo do erro. O objetivo é escolher uma métrica compatível com a decisão, e não maximizar um número arbitrário.

## D. Previsão ou invenção — IA generativa

Lumen afirma que a mudança de temperatura causou uma queda de oxigênio. O gráfico mostra associação, mas não estabelece causa. O jogador identifica a afirmação sem evidência, solicita fontes e reformula uma conclusão proporcional aos dados. A resposta aceitável admite hipóteses alternativas.

## Modelo de missão

Toda missão deve especificar cenário, pergunta, dados, ação, regra de avaliação, feedback de erro, pistas graduais, alternativa acessível e evidência de transferência. A dificuldade cresce pela complexidade do raciocínio, não pelo tempo disponível.

**CHAPTER 10 / SEPIA.LAB**

# Interface e navegação

A interface é organizada como um caderno científico vivo: mapa dos módulos, bancada de experimentos, arquivo de dados, biblioteca de conceitos e registro de descobertas.

<img src="img/sepia-lab/media/image3.png" style="width:6.49606in;height:3.16142in" alt="Figura 3. Wireframe conceitual da bancada de investigação. Pontos simulados para ilustrar a interação." />

Figura 3. Wireframe conceitual da bancada de investigação. Pontos simulados para ilustrar a interação.

## Tela de missão

A região principal apresenta o experimento, gráfico ou dados manipuláveis; a lateral mostra pergunta, hipóteses, registro de ações e dicas. A conclusão é editável e pode ser revisitada. Em telas pequenas, as regiões são empilhadas sem esconder informações essenciais.

## Jornada de entrada

A primeira visita convida a escolher idioma e iniciar uma missão curta, sem pedir conta. O diagnóstico opcional permite reconhecer experiência anterior. Ao terminar, o jogador vê o conceito aprendido, o erro mais relevante, uma proposta de revisão e o próximo módulo disponível.

## Acessibilidade desde a concepção

Navegação integral por teclado, foco visível, instruções textuais, leitura por tecnologia assistiva, tabelas equivalentes a gráficos, rótulos explícitos, fontes ajustáveis, alto contraste e movimento reduzido. Interações de arrastar devem ter alternativa por seleção e botões. O objetivo é WCAG 2.2 AA; conformidade só poderá ser afirmada após auditoria.

**CHAPTER 11 / SEPIA.LAB**

# Gamificação e avaliação

O sistema de progresso diferencia atividade, persistência e domínio. A pontuação serve para orientar a jornada e não para transformar erro em punição.

| **Mecanismo**  | **Regra conceitual proposta**                                                                                 |
|----------------|---------------------------------------------------------------------------------------------------------------|
| **XP**         | Recompensa concluir atividades, revisar conceitos e finalizar investigações. Não certifica domínio por si só. |
| **Domínio**    | Evidência em exercícios independentes, com casos novos e explicação do raciocínio.                            |
| **Revisão**    | Reapresentação espaçada de conceitos em dificuldade adequada; intervalos a validar.                           |
| **Conquistas** | Explorador lógico, Curador de dados, Investigador crítico, Avaliador de modelos, Guardião ético.              |
| **Sequência**  | Opcional, com pausas sem perda de progresso. Sem pressão diária ou vidas limitadas.                           |
| **Portfólio**  | Caderno de campo com experimentos, decisões, justificativas e limites; exportação futura.                     |

## Rubrica proposta

Nível 1 — reconhecer: identifica o conceito em exemplo conhecido. Nível 2 — aplicar: resolve caso semelhante sem demonstração completa. Nível 3 — transferir: usa o conceito em um contexto novo e justifica a decisão. Nível 4 — avaliar: compara alternativas, identifica limitações e revisa a estratégia. Certificação de conclusão, se adotada, não deve ser apresentada como credencial profissional.

## Indicadores de aprendizagem

Medir desempenho pré e pós, retenção em revisões, taxa de transferência, tipos de erro e uso de dicas. Métricas de engajamento, como retorno e conclusão, são secundárias. Testes com participantes devem ser voluntários, com coleta mínima, documentação clara e resultados agregados.

**CHAPTER 12 / SEPIA.LAB**

# Projeto final e responsabilidade

O desafio final une os três eixos e exige uma decisão científica completa. A estação precisa avaliar se um sistema de alerta para anomalias ambientais é adequado para uso experimental.

## Operação Nereida

O jogador recebe registros com medições, unidades, horários e rótulos disponíveis. Define a pergunta, descreve o processo de coleta, verifica qualidade, formula hipóteses, escolhe uma regra simples de referência, ajusta um modelo e avalia dados separados. O conjunto de teste permanece reservado até a avaliação final; ajustes posteriores exigem nova validação.

| **Entrega**          | **Evidência esperada**                                             |
|----------------------|--------------------------------------------------------------------|
| **1 · Problema**     | Objetivo, hipótese, população e decisão a apoiar.                  |
| **2 · Dados**        | Dicionário, origem, qualidade e limitações.                        |
| **3 · Experimento**  | Fluxo lógico, divisão de dados, baseline e justificativa.          |
| **4 · Avaliação**    | Métricas pertinentes, erros, incerteza e grupos avaliados.         |
| **5 · Recomendação** | Utilizar, revisar ou não utilizar, com supervisão e monitoramento. |

## Regra de conclusão

O melhor resultado não é obrigatoriamente um modelo complexo. Se os dados não permitem generalização ou os custos dos erros são altos, a decisão de não colocar o sistema em uso é válida. A avaliação privilegia rigor, rastreabilidade e comunicação. O cenário é ficcional e não constitui uma ferramenta operacional de segurança ambiental.

## Ética transversal

Privacidade e vieses entram no momento da coleta; justiça e impactos entram na avaliação; supervisão humana e monitoramento entram na decisão. A IA generativa não substitui julgamento, e dados sensíveis não são exigidos dos jogadores. A UNESCO oferece referência para compreensão, aplicação e criação responsável de IA \[1\].

**CHAPTER 13 / SEPIA.LAB**

# Escopo e validação

A visão completa é ambiciosa; o lançamento inicial precisa testar o valor pedagógico antes de expandir para dezoito mundos.

| **Etapa**     | **Escopo proposto**                                                                     | **Critério para avançar**                                              |
|---------------|-----------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| **Protótipo** | Uma missão lógica, uma de dados e uma de IA com dados simulados e feedback.             | Usuários entendem objetivo e interações.                               |
| **MVP**       | Seis mundos centrais (01, 03, 08, 09, 13, 16), mais revisão e missão integradora curta. | Aprendizagem demonstrável em casos novos; fluxo acessível.             |
| **Versão 1**  | Dezoito mundos, narrativa completa, níveis e biblioteca.                                | Revisão pedagógica e testes de conteúdo, acessibilidade e usabilidade. |
| **Expansão**  | Desafios reais, portfólio, estudos avançados e integração opcional com Code Fauna.      | Qualidade, licenças e sustentabilidade confirmadas.                    |

## Riscos e mitigação

Escopo excessivo: limitar o MVP a conceitos transferíveis. Simplificação enganosa: validação de cada metáfora por especialistas. Gamificação superficial: premiar justificativa e transferência, não apenas acertos. Sobrecarga visual: modos de leitura e redução de movimento. Dados reais inconsistentes: documentar origem, transformações e limitações. Confusão com Coral.py: manter o foco no método e na investigação, não na sintaxe.

## Decisões em aberto

Nome comercial e domínio; nomes de personagens; público prioritário e faixa etária; quantidade final de lições; desenho de certificação; política de licenciamento; fontes reais autorizadas; métricas e limiares de domínio. Nenhuma funcionalidade descrita foi implementada ou validada nesta etapa. Não há avaliação comercial da marca Sepia.lab.

**CHAPTER 14 / SEPIA.LAB**

# Coleção e referências

O Sepia.lab completa a visão de Code Fauna com uma experiência independente de linguagem e complementar aos demais jogos.

| **Projeto**   | **Estética**                         | **Objeto de aprendizagem**               |
|---------------|--------------------------------------|------------------------------------------|
| **Coral.py**  | Pixel art 8-bit                      | Python, sintaxe e aplicações práticas.   |
| **Silk.web**  | Isométrico 2.5D                      | HTML, CSS, JavaScript e criação web.     |
| **Hermit.rs** | Low-poly industrial 3D               | Rust, recursos e engenharia de sistemas. |
| **Sepia.lab** | Ilustração científica retrofuturista | Raciocínio computacional, dados e IA.    |

## Relação com a coleção

A identidade comum pode incluir mascotes animais, idiomas, conquistas e mapa de competências, mantendo cada produto autônomo. Coral.py oferece uma ponte para executar em Python experimentos compreendidos no Sepia.lab; Silk.web ajuda a apresentar resultados; Hermit.rs aprofunda a engenharia de sistemas. A integração é uma possibilidade, não dependência obrigatória.

## Referências pedagógicas e de design

\[1\] UNESCO. AI competency framework for students (2024). Competências de IA, ética e desenho de sistemas; progressão compreender, aplicar e criar. https://www.unesco.org/en/articles/ai-competency-framework-students

\[2\] Google for Developers. Machine Learning Crash Course — Exercises. Referência para regressão, classificação, generalização, overfitting, redes neurais, embeddings, LLMs e fairness. https://developers.google.com/machine-learning/crash-course/exercises

\[3\] W3C. Web Content Accessibility Guidelines (WCAG) 2.2. Referência normativa de acessibilidade a ser verificada na implementação. https://www.w3.org/TR/WCAG22/

\[4\] Cavalcante, Yury. Coral.py. Projeto de referência da coleção. https://github.com/YUCAVALCANTE/coral-py

As referências fundamentam a seleção de competências e princípios; não constituem endosso ou certificação do produto. Figuras são estudos conceituais originais, e exemplos numéricos identificados são didáticos.
