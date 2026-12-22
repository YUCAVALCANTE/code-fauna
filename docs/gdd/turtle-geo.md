*Read the map. Code the world.*

Game Design Document (GDD) conceitual — 22 de dezembro de 2026

# 1. Visão e proposta de valor

O jogador é uma tartaruga-cartógrafa que percorre o Brasil em expedições. Para ajudar comunidades costeiras e urbanas, transforma coordenadas e dados públicos em mapas úteis, investiga problemas e defende decisões com evidências espaciais.

Aprender a raciocinar espacialmente e construir análises geográficas replicáveis, sem confundir um mapa bonito com uma conclusão válida.

**Área —** Geospatial com Python

**Posicionamento —** Core — proposta de continuação do Coral.py

**Mascote e direção de arte —** Tartaruga marinha. Xilogravura de cordel, com camadas de tinta que se sobrepõem como camadas espaciais.

**Público —** Pessoas com conhecimentos básicos de Python; profissionais de dados, estudantes e curiosos por geografia aplicada.

**Entrada —** Diagnóstico curto de variáveis, listas, funções, condições e leitura de dados. Se necessário, encaminhar ao Coral.py; o jogador pode explorar as primeiras missões sem bloqueio.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 10 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Limites de escopo

Não é um curso completo de cartografia, geodésia ou sensoriamento remoto profissional. Não promete previsões de risco ou decisões reais de saúde sem validação especializada. Dados sensíveis de pessoas não entram no jogo.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Distinguir coordenadas, unidades, distâncias e sistemas de referência; escolher uma projeção compatível com a análise.

- Manipular pontos, linhas, polígonos e camadas com Python; verificar geometria, cobertura e qualidade.

- Executar cruzamentos, buffers, análise de rotas e exploração de dados de satélite em casos delimitados.

- Criar mapa interpretável, explicar limitações e registrar fonte, data e método.

## Universo narrativo

Um atlas incompleto de comunidades brasileiras. A tartaruga recebe pedidos de habitantes fictícios e percorre costa, cidades, serras e rios. Cada expedição revela uma página do atlas; camadas corretas imprimem cores novas, e decisões questionáveis deixam marcas de alerta.

## Pilares da experiência

**Aprender fazendo —** O conceito é apresentado como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa com interação guiada, avança para decisões independentes e termina com projeto cuja avaliação admite soluções alternativas válidas.

**Aprendizagem sem punição —** Erros são evidências de aprendizagem; não há vidas perdidas, cobrança, prazo compulsório ou bloqueio permanente. A revisão permanece disponível.

## Integração com o ecossistema

Coral.py (Python), Mole.sql (consultas espaciais como extensão), Finch.stat (inferência e incerteza), Owl.bi (comunicação de indicadores).

# 3. Mecânicas e ciclo de jogo

## Interação central

Editor Python, mapa com controle de camadas, mapa de referência, painel de unidades e console de resultados. O jogador escreve ou completa código, compara a geometria produzida à intenção e registra a interpretação.

## Ciclo de uma missão

**1.** Receber uma pergunta situada em um território e identificar o tipo de evidência necessária.

**2.** Selecionar dados e verificar cobertura, fonte, unidades e coordenadas.

**3.** Escrever ou ajustar o código e imprimir uma camada no mapa.

**4.** Inspecionar visualmente, rodar verificações e corrigir inconsistências.

**5.** Entregar a conclusão com ressalvas; desbloquear outra região do atlas.

## Feedback e recomeço

Geometria deslocada, CRS incompatível, distância incoerente ou dados faltantes produzem explicação específica. O mapa não considera apenas a aparência: os testes conferem propriedades espaciais, unidades e interpretação. Dicas começam com uma pergunta, passam a um exemplo análogo e só depois mostram a solução comentada.

## Progressão

Cada mundo combina introdução contextual, treino assistido, desafio independente e verificação de recuperação. A conclusão da missão atualiza o mapa da experiência; o jogador pode rever qualquer missão. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, apresentar um novo caso equivalente para confirmar autonomia.

**Revisão —** Reapresentar conceitos errados em contextos diferentes. Distinguir erro conceitual, erro operacional e necessidade de acessibilidade.

# 4. Currículo e mundos 01–05

## 01. Compass

**Conteúdo —** Coordenadas, latitude, longitude, ordem dos eixos.

**Missão —** Localizar pontos de coleta em um mapa; corrigir coordenadas trocadas.

**Aceite —** Pontos no território esperado e justificativa da convenção.

## 02. Distance

**Conteúdo —** Distância na Terra curva, GPS e unidades.

**Missão —** Comparar duas rotas de ida de uma tartaruga sem medir graus como metros.

**Aceite —** Resultado coerente com unidade declarada e tolerância.

## 03. Shapes

**Conteúdo —** Pontos, linhas e polígonos; Shapely e validade.

**Missão —** Representar uma trilha e uma área protegida; reparar geometria inválida.

**Aceite —** Tipos e geometria válidos; interpretação do limite.

## 04. Projections

**Conteúdo —** CRS, reprojeção e distorção.

**Missão —** Escolher uma projeção adequada para medir área em uma cidade.

**Aceite —** Não misturar CRS; explicar a escolha e o erro evitado.

## 05. Layers

**Conteúdo —** GeoPandas; leitura, atributos, filtros e dados ausentes.

**Missão —** Carregar limites e pontos de serviço, filtrando por região.

**Aceite —** Filtro correto, contagem reconciliada e fonte identificada.

# 5. Currículo e mundos 06–10

## 06. Crossing

**Conteúdo —** Junção espacial, predicados, buffers e interseção.

**Missão —** Identificar áreas potencialmente atendidas por um serviço fictício.

**Aceite —** Predicado adequado, duplicatas tratadas e limitação explicitada.

## 07. Colors

**Conteúdo —** Mapas temáticos, classes, normalização e legenda.

**Missão —** Comparar contagens e taxas de indicadores entre municípios.

**Aceite —** Legenda/unidade corretas e representação não enganosa.

## 08. Routes

**Conteúdo —** Redes, caminhos, pesos e restrições.

**Missão —** Encontrar uma rota viável e comparar menor distância com tempo simulado.

**Aceite —** Percurso válido e critério de otimização defendido.

## 09. Satellite

**Conteúdo —** Raster, resolução, bandas, vegetação e água.

**Missão —** Interpretar recortes de imagens e um índice didático, sem superestimar precisão.

**Aceite —** Distinguir cobertura observada de inferência; indicar resolução.

## 10. Expedition

**Conteúdo —** Projeto integrador com dados públicos brasileiros.

**Missão —** Propor uma análise de acessibilidade ou uso do território e documentá-la.

**Aceite —** Atlas com código, provenance, mapa, validações e limitações.

# 6. Missão de referência e projeto final

## O posto de saúde

Uma comunidade fictícia deseja saber quais áreas ficam longe de um serviço. A primeira versão usa coordenadas em graus e chama o resultado de quilômetros. Outra versão conta vários registros pelo mesmo identificador. O mapa parece convincente, mas a conclusão é incorreta.

**1.** Identificar campos, coordenadas, unidade e ausência de valores.

**2.** Transformar as geometrias para uma referência adequada ao exercício e calcular a área de influência.

**3.** Cruzar os pontos e regiões, controlar duplicações e comparar a contagem antes/depois.

**4.** Apresentar uma legenda com unidade, limitação do critério por distância e fonte dos dados.

**Critério de conclusão —** A análise passa pelos testes de tipos, CRS, unidades, contagem e cobertura; o relatório não chama proximidade geométrica de tempo real de viagem.

## Projeto final: Atlas de uma expedição

Escolher um município ou região e formular uma pergunta espacial. Usar amostra pública licenciada ou cenário sintético; entregar um notebook/roteiro exportável, mapa temático, tabela de verificação, README com metodologia e texto curto sobre incerteza.

## Rubrica de avaliação (proposta)

- Pergunta, fonte e qualidade dos dados (20%).

- Validação de CRS, unidades e geometrias (25%).

- Procedimento espacial e testes (30%).

- Mapa, legibilidade e interpretação (25%).

# 7. Experiência, interface e avaliação

## Fluxo de navegação

Início → mapa dos mundos → briefing → estação de trabalho → verificação → revisão → registro de progresso. A área de aprendizagem distingue material de referência, feedback do desafio e evidência produzida.

## Estações e telas

Mapa em camadas ao centro; editor e console acessíveis em painéis; ficha da missão com objetivo e dados; atlas com páginas desbloqueadas. Uma alternativa em tabela e descrição textual acompanha mapas e cores.

## Acessibilidade e localização

Paletas distinguíveis, padrões além de cor, teclado para controles e code editor, resumo textual dos recortes e resultados, escalas e unidades explícitas. Não exigir arrastar elementos para medir ou selecionar.

Oferecer português brasileiro e inglês, com glossário bilíngue e termos técnicos preservados quando apropriado. Não exigir áudio, cor isolada ou velocidade para completar missões.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos dez mundos e o projeto integrador com pelo menos 75% na rubrica, sem falhas críticas de segurança, honestidade da evidência ou validade conceitual. Permitir revisão e nova tentativa. O certificado é de conclusão do produto educacional, não acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar apenas métricas necessárias, com opção de privacidade e sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Ambiente educacional isolado de Python, com bibliotecas geoespaciais e conjuntos de dados pequenos e fixados por versão. Se a execução no navegador não suportar a biblioteca, usar sandbox controlado ou exercícios guiados com resultados pré-calculados sem alterar a exigência pedagógica. Nada de acesso livre a arquivos ou rede.

## Etapas do produto

**MVP —** Mundos 1–5, um mapa interativo, laboratório de Python controlado, cinco conjuntos de dados pequenos; piloto do mundo 6 antes de expandir.

**Expansão —** Mundos 6–10, dados brasileiros adicionais e missões opcionais com mapas exportáveis. Rotas e satélite entram depois de validar desempenho e reprodutibilidade.

## Critérios de pronto

- Cada mundo possui objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Validação dos cenários, regressão de respostas, navegação por teclado, legibilidade mobile/desktop e paridade PT-BR/EN.

- Dados, exemplos e arte possuem origem e direitos registrados; o jogo é distinguível de interfaces proprietárias.

- Piloto com pessoas do público-alvo, revisão pedagógica e correção das falhas que prejudiquem a conclusão.

## Riscos e mitigação

Dependências pesadas, dados territoriais desatualizados, projeções inadequadas, mapas inacessíveis. Mitigar com amostras versionadas, testes espaciais independentes, mapas estáticos alternativos e validação da fonte.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: realizar um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação. O objetivo é manter o conteúdo confiável, os exemplos reproduzíveis e o currículo relevante, não simplesmente adicionar assuntos.

## Fontes e frentes de pesquisa

GeoPandas, Shapely e bibliotecas de raster; IBGE, INPE e portais oficiais de dados abertos; critérios de licença, cobertura, CRS, atualização e qualidade. Revisar amostras a cada ciclo, não depender de serviços vivos para aprovar missões.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, dados, exemplos, links e questões relatadas por alunos; registrar data e responsável.

**2.** Conferir documentação primária, alterações relevantes e evidências; classificar por impacto pedagógico, segurança e urgência.

**3.** Propor mudanças em ementa, missões, textos, traduções ou testes sem romper objetivos já estabelecidos.

**4.** Validar a mudança em ambiente isolado, executar testes de regressão e revisão de acessibilidade.

**5.** Registrar decisões, versão de conteúdo, changelog, evidências e próxima data de revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falhas de segurança, mudanças materiais de política/uso, dados revogados, incompatibilidade crítica ou erro que comprometa avaliação.

**Artefatos mínimos —** Registro CKU com fonte, data de acesso, licença, item afetado, impacto, decisão, teste, versão e responsável; backlog de hipóteses ainda não confirmadas.

**Status e decisões abertas —** GDD conceitual derivado da ementa de 22/12/2026. Categoria, estimativa de escopo, rubrica, MVP, execução e condições de certificação são propostas para validação pelo autor; não representam produto implementado.
