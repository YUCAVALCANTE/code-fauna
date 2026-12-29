> **Nota (29/12/2026):** o jogo foi publicado completo, com os 10 mundos, 30 missões, a Mesa livre e o projeto final “Exposição de evidências”. O texto abaixo é o conceito de 22/12/2026.

*See it. Show it. Mean it.*

Game Design Document (GDD) conceitual — 22 de dezembro de 2026

# 1. Visão e proposta de valor

O jogador é uma ave curadora de uma exposição. Cada visitante faz uma pergunta e a curadora organiza objetos para construir uma visualização. A interpretação do visitante se torna visível: se a representação sugerir a conclusão errada, o jogador precisa redesenhar a peça.

Aprender a transformar dados em evidência visual e reconhecer representações enganosas sem depender de menus de ferramentas de BI.

**Área —** Visualização de dados, percepção e comunicação crítica

**Posicionamento —** Studio — experiência especial sem programação

**Mascote e direção de arte —** Bowerbird, ave que ornamenta estruturas com objetos. Mesa de objetos reais fotografados de cima: laranjas, cordas, botões, fichas e papéis.

**Público —** Pessoas de qualquer área que precisam interpretar ou comunicar dados; analistas, gestores, designers, estudantes e público geral.

**Entrada —** Sem pré-requisito de programação. Teste formativo de leitura de proporções, médias e comparação; sugerir Finch.stat para reforço quando necessário.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 10 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Limites de escopo

Não é curso de Power BI, programação de gráficos ou estatística inferencial completa. Cenários de visualização enganosa são explicitamente críticos e seguidos de reparação; não há objetivo de enganar pessoas reais.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Formular a pergunta, identificar público e selecionar medidas e comparações adequadas.

- Mapear dados a posição, comprimento, área, cor e forma; reconhecer vieses de percepção.

- Construir, comparar e justificar representações; comunicar incerteza e limites.

- Reconhecer distorções de eixo, recortes, escala e agregação, corrigindo-as de forma transparente.

## Universo narrativo

Uma galeria de dez salas. Visitantes fictícios representam decisores, pesquisadores, comunidade e leitores. Cada sala tem objetos com propriedades reais, uma pergunta e um relatório da interpretação do visitante. O sucesso vem de comunicar com precisão, não de ornamentar.

## Pilares da experiência

**Aprender fazendo —** O conceito é apresentado como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa com interação guiada, avança para decisões independentes e termina com projeto cuja avaliação admite soluções alternativas válidas.

**Aprendizagem sem punição —** Erros são evidências de aprendizagem; não há vidas perdidas, cobrança, prazo compulsório ou bloqueio permanente. A revisão permanece disponível.

## Integração com o ecossistema

Finch.stat (estatística), Owl.bi (dashboards e indicadores), Morpho.ux (percepção e interfaces), Squirrel.sheet (planilhas).

# 3. Mecânicas e ciclo de jogo

## Interação central

Mesa com objetos manipuláveis e controles equivalentes de teclado: alinhar, agrupar, posicionar, dimensionar, etiquetar e escolher escala. A comparação mostra a pergunta, dados de origem, representação e leitura simulada.

## Ciclo de uma missão

**1.** Receber a pergunta do visitante e verificar denominador, período, medida e dados faltantes.

**2.** Escolher uma codificação visual e montar a representação com objetos.

**3.** Observar a interpretação do visitante-modelo e comparar com os dados.

**4.** Ajustar escalas, títulos, rótulos, hierarquia e sinalização de incerteza.

**5.** Defender a visualização, guardar a versão corrigida e avançar na galeria.

## Feedback e recomeço

Os visitantes são personas roteirizadas, não uma medição real da mente humana. A avaliação combina regras verificáveis (escala, unidade, relação visual, fonte) e justificativas. Mais de uma solução honesta pode receber pontuação máxima.

## Progressão

Cada mundo combina introdução contextual, treino assistido, desafio independente e verificação de recuperação. A conclusão da missão atualiza o mapa da experiência; o jogador pode rever qualquer missão. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, apresentar um novo caso equivalente para confirmar autonomia.

**Revisão —** Reapresentar conceitos errados em contextos diferentes. Distinguir erro conceitual, erro operacional e necessidade de acessibilidade.

# 4. Currículo e mundos 01–05

## 01. Question

**Conteúdo —** Pergunta, público, ação e contexto.

**Missão —** Escolher a pergunta certa para uma coleção de dados.

**Aceite —** O gráfico proposto atende a uma decisão, não só mostra números.

## 02. Evidence

**Conteúdo —** Média/mediana, total/proporção, denominador e ausência.

**Missão —** Comparar vendas de lojas de tamanhos diferentes.

**Aceite —** Medida e recorte adequados; omissões explicitadas.

## 03. Eye

**Conteúdo —** Percepção: posição, comprimento, área, cor e saliência.

**Missão —** Testar por que objetos maiores parecem desproporcionalmente relevantes.

**Aceite —** Codificação coerente com a precisão exigida.

## 04. Translate

**Conteúdo —** Mapear valores em posição, tamanho, cor e forma.

**Missão —** Construir visualização com botões e barbante sem menu pronto.

**Aceite —** Relação entre dado e atributo visual compreensível.

## 05. Sketch

**Conteúdo —** Exploração e comparação de cinco representações.

**Missão —** Montar alternativas para os mesmos dados, escolher conforme objetivo.

**Aceite —** Justificativa comparativa e legibilidade.

# 5. Currículo e mundos 06–10

## 06. Beyond

**Conteúdo —** Visualizações incomuns e contexto histórico.

**Missão —** Analisar diagramas históricos e redesenhar caso próprio.

**Aceite —** Relacionar forma à pergunta; evitar complexidade gratuita.

## 07. Focus

**Conteúdo —** Hierarquia, destaque, título, cor e limpeza.

**Missão —** Reorganizar um gráfico cheio de elementos redundantes.

**Aceite —** Mensagem e escalas transparentes, destaque intencional.

## 08. Lie

**Conteúdo —** Distorções de eixos, recortes, escalas e agregação.

**Missão —** Examinar versões enviesadas num laboratório fechado e indicar o mecanismo.

**Aceite —** Detectar o efeito enganoso e registrar por que é incorreto.

## 09. Truth

**Conteúdo —** Correção, incerteza, limites e informação ausente.

**Missão —** Reconstruir o gráfico enganoso e explicar diferenças ao visitante.

**Aceite —** Correção documentada; comparação honesta e incerteza explícita.

## 10. Exhibit

**Conteúdo —** Projeto final de visualização e defesa.

**Missão —** Preparar exposição de uma pergunta usando dados licenciados ou sintéticos.

**Aceite —** Visualização, rascunhos, fonte, justificativa e crítica.

# 6. Missão de referência e projeto final

## As vendas explodiram?

Uma loja fictícia quer que um aumento pequeno pareça enorme. O visitante recebe versões com eixo truncado, período seletivo e valores absolutos sem contexto. O jogador examina o efeito de cada distorção e, na etapa de reparação, apresenta a versão honesta.

**1.** Identificar pergunta, período completo, medida, denominação e base de comparação.

**2.** Em ambiente fechado, comparar versões e indicar qual mecanismo altera a impressão.

**3.** Construir uma versão com escala, rótulos, período e comparação coerentes; explicitar quando eixo não começa em zero e por quê.

**4.** Testar sua leitura com uma persona alternativa e escrever título proporcional à evidência.

**Critério de conclusão —** O jogador identifica screenshot/representação enviesada, corrige as distorções, preserva os dados e explica o que não pode concluir. Nenhum material enganoso é publicado como produto final.

## Projeto final: Exposição de evidências

Escolher um tema e uma pergunta, produzir três rascunhos e uma visualização final, anexar dados e fontes, explicar codificações, medidas, escala, títulos, acessibilidade e incerteza; avaliar a leitura de duas personas.

## Rubrica de avaliação (proposta)

- Pergunta e escolha da medida (25%).

- Mapeamento visual e precisão (30%).

- Legibilidade, acessibilidade e narrativa (20%).

- Crítica, limitações e defesa das decisões (25%).

# 7. Experiência, interface e avaliação

## Fluxo de navegação

Início → mapa dos mundos → briefing → estação de trabalho → verificação → revisão → registro de progresso. A área de aprendizagem distingue material de referência, feedback do desafio e evidência produzida.

## Estações e telas

Mesa de objetos, área de dados brutos, ficha de visitante, painel comparativo de rascunhos e galeria final. A mesma representação pode ser exibida com tabela/descrição textual.

## Acessibilidade e localização

Manipulação por teclado e campos numéricos além de arrastar, alternativas de cor e padrão, rótulos diretos, texto alternativo e tabela dos valores. Modo de alto contraste e movimento reduzido.

Oferecer português brasileiro e inglês, com glossário bilíngue e termos técnicos preservados quando apropriado. Não exigir áudio, cor isolada ou velocidade para completar missões.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos dez mundos e o projeto integrador com pelo menos 75% na rubrica, sem falhas críticas de segurança, honestidade da evidência ou validade conceitual. Permitir revisão e nova tentativa. O certificado é de conclusão do produto educacional, não acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar apenas métricas necessárias, com opção de privacidade e sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Simulador de cenas com propriedades de objetos vinculadas aos dados e regras de avaliação de escalas, rótulos, proporções e existência de fonte. Personas roteirizadas e dados licenciados/sintéticos. Não requer biblioteca externa de BI.

## Etapas do produto

**MVP —** Mundos 1–5, mesa, objetos, representações básicas, comparação de leituras e rubricas. Validar acessibilidade antes de ampliar.

**Expansão —** Mundos 6–10, biblioteca de exemplos históricos com direitos verificados, laboratório de vieses e galeria final exportável.

## Critérios de pronto

- Cada mundo possui objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Validação dos cenários, regressão de respostas, navegação por teclado, legibilidade mobile/desktop e paridade PT-BR/EN.

- Dados, exemplos e arte possuem origem e direitos registrados; o jogo é distinguível de interfaces proprietárias.

- Piloto com pessoas do público-alvo, revisão pedagógica e correção das falhas que prejudiquem a conclusão.

## Riscos e mitigação

Avaliação subjetiva, estética premiada acima da verdade, restrições motoras, uso indevido do laboratório de manipulação. Mitigar com critérios objetivos, alternativas de entrada, análise crítica obrigatória e aprovação final apenas de representações honestas.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: realizar um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação. O objetivo é manter o conteúdo confiável, os exemplos reproduzíveis e o currículo relevante, não simplesmente adicionar assuntos.

## Fontes e frentes de pesquisa

Literatura revisada sobre percepção e alfabetização visual, guias oficiais de visualização acessível e exemplos históricos em domínio público/licenças compatíveis. Confirmar qualquer estatística de pesquisa antes de incluí-la. Revisar data de dados, interpretações, direitos e acessibilidade.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, dados, exemplos, links e questões relatadas por alunos; registrar data e responsável.

**2.** Conferir documentação primária, alterações relevantes e evidências; classificar por impacto pedagógico, segurança e urgência.

**3.** Propor mudanças em ementa, missões, textos, traduções ou testes sem romper objetivos já estabelecidos.

**4.** Validar a mudança em ambiente isolado, executar testes de regressão e revisão de acessibilidade.

**5.** Registrar decisões, versão de conteúdo, changelog, evidências e próxima data de revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falhas de segurança, mudanças materiais de política/uso, dados revogados, incompatibilidade crítica ou erro que comprometa avaliação.

**Artefatos mínimos —** Registro CKU com fonte, data de acesso, licença, item afetado, impacto, decisão, teste, versão e responsável; backlog de hipóteses ainda não confirmadas.

**Status e decisões abertas —** GDD conceitual derivado da ementa de 22/12/2026. Categoria, estimativa de escopo, rubrica, MVP, execução e condições de certificação são propostas para validação pelo autor; não representam produto implementado.
