*Build it. Watch it.*

Game Design Document (GDD) conceitual — 22 de dezembro de 2026

# 1. Visão e proposta de valor

Na oficina dos suricatos, vizinhos solicitam aplicativos que consultam documentos e executam tarefas. O jogador compõe o assistente em camadas e assume o turno de vigia, no qual procura falhas, respostas não fundamentadas e ações que exigem aprovação.

Construir e testar um assistente educacional que usa modelo, contexto, recuperação e ferramentas com limites explícitos; priorizar confiabilidade em vez de resultados impressionantes.

**Área —** Aplicações de IA, RAG, ferramentas e agentes

**Posicionamento —** Core — continuação do Coral.py; ponte entre Lynx.ai e Orca.ml

**Mascote e direção de arte —** Suricato. Serigrafia: camadas de tinta representam modelo, memória, busca, ferramentas e avaliação.

**Público —** Pessoas com fundamentos de Python que querem construir aplicações com modelos de IA, incluindo chatbots e assistentes com documentos.

**Entrada —** Teste de variáveis, funções, listas/dicionários, tratamento de erros e leitura de dados. Recomendar Coral.py quando houver lacunas; Lynx.ai e Ant.api ajudam, mas não são obrigatórios.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 10 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Limites de escopo

Não treina redes neurais nem cobre MLOps em grande escala (Axolotl.dl e Orca.ml). Simulador fechado por padrão; sem chaves reais, pagamentos, acesso a sistemas privados ou ações irreversíveis. O jogo não ensina dependência de um único fornecedor.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Identificar quando usar ou não IA; entender chamadas, tokens, custo, respostas estruturadas e contexto.

- Projetar chatbots e busca semântica, estruturar RAG e avaliar fundamentação em fontes.

- Definir contratos e limites de ferramentas, tarefas com etapas e aprovações humanas.

- Testar respostas incorretas, entradas adversariais, privacidade, custo estimado e limites do sistema.

## Universo narrativo

Uma colônia de suricatos opera a oficina e a torre de vigia. Pedidos chegam em cartões: catálogo de biblioteca, inventário de loja, regulamento fictício. Cada passo adiciona camada ao cartaz; o turno de vigia revela situações que exigem correção.

## Pilares da experiência

**Aprender fazendo —** O conceito é apresentado como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa com interação guiada, avança para decisões independentes e termina com projeto cuja avaliação admite soluções alternativas válidas.

**Aprendizagem sem punição —** Erros são evidências de aprendizagem; não há vidas perdidas, cobrança, prazo compulsório ou bloqueio permanente. A revisão permanece disponível.

## Integração com o ecossistema

Coral.py (Python), Lynx.ai (uso crítico de IA), Ant.api (interfaces), Axolotl.dl (redes neurais), Raccoon.ml (ML), Orca.ml (operação e monitoramento).

# 3. Mecânicas e ciclo de jogo

## Interação central

Editor de Python, painel do fluxo (modelo, contexto, recuperação, ferramenta), documentos fictícios, console, orçamento simulado e bancada de testes. O jogador altera pequeno trecho, inspeciona eventos e compara respostas com critérios.

## Ciclo de uma missão

**1.** Receber pedido e decidir se uma regra, busca ou IA é adequada.

**2.** Escolher componentes, definir contrato e executar uma chamada simulada.

**3.** Inspecionar contexto, fontes, ferramentas, custo e resultado.

**4.** Rodar testes inéditos e situações de falha; corrigir o elo responsável.

**5.** Defender decisões, registrar limites e publicar apenas na prévia da oficina.

## Feedback e recomeço

O retorno distingue falha de recuperação, instrução, modelo, contrato de ferramenta e avaliação. O simulador usa casos determinísticos e variantes; resposta fluente sem fonte ou execução sem permissão não recebe crédito.

## Progressão

Cada mundo combina introdução contextual, treino assistido, desafio independente e verificação de recuperação. A conclusão da missão atualiza o mapa da experiência; o jogador pode rever qualquer missão. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, apresentar um novo caso equivalente para confirmar autonomia.

**Revisão —** Reapresentar conceitos errados em contextos diferentes. Distinguir erro conceitual, erro operacional e necessidade de acessibilidade.

# 4. Currículo e mundos 01–05

## 01. Post

**Conteúdo —** Partes do app, decisão de uso de IA, riscos e requisitos.

**Missão —** Separar solicitações que pedem IA das resolvidas por regra simples.

**Aceite —** Justificar escolha, objetivo e critério verificável.

## 02. Call

**Conteúdo —** Chamada por API, tokens, custo simulado e chaves protegidas.

**Missão —** Efetuar chamada fictícia dentro de orçamento, tratar erro.

**Aceite —** Contrato, limites, nenhum segredo real e custo estimado.

## 03. Brief

**Conteúdo —** Instruções, exemplos e saída estruturada.

**Missão —** Fazer o modelo preencher ficha JSON conforme esquema.

**Aceite —** Validar estrutura, rejeitar campos incorretos ou ausentes.

## 04. Dialogue

**Conteúdo —** Chatbot, histórico, contexto e limites.

**Missão —** Montar atendente que lembra do pedido sem reter dados desnecessários.

**Aceite —** Estado correto, limite e falha tratada.

## 05. Burrow

**Conteúdo —** Embeddings, similaridade e busca semântica.

**Missão —** Recuperar documento relevante mesmo com pergunta reformulada.

**Aceite —** Ranking inspecionável e teste de relevância.

# 5. Currículo e mundos 06–10

## 06. Sources

**Conteúdo —** RAG, divisão, recuperação, citação, abstinência.

**Missão —** Responder sobre regulamento e recusar inferência sem evidência.

**Aceite —** Fonte pertinente, resposta sustentada, “não sei” quando necessário.

## 07. Tools

**Conteúdo —** Contratos, parâmetros, validação e execução restrita.

**Missão —** Consultar estoque fictício e recusar chamada inválida.

**Aceite —** Somente ferramenta permitida, argumentos válidos e resultado conferido.

## 08. Agents

**Conteúdo —** Planejamento, etapas, limites e aprovação humana.

**Missão —** Organizar roteiro fictício sem comprar nada sem autorização.

**Aceite —** Limite de passos, ações reversíveis e aprovação antes de ação sensível.

## 09. Watch

**Conteúdo —** Avaliação, alucinação, instruções maliciosas e privacidade.

**Missão —** Testar assistente com perguntas inéditas e simular entrada não confiável.

**Aceite —** Falhas classificadas, testes repetíveis, proteção de dados e correções.

## 10. Colony

**Conteúdo —** Projeto final: construir, testar e defender app com IA.

**Missão —** Entregar um assistente de biblioteca ou loja em ambiente simulado.

**Aceite —** Fluxo funcional, fontes, teste, orçamento, limites e documentação.

# 6. Missão de referência e projeto final

## O regulamento do condomínio

Um morador fictício pergunta se pode fazer obra no sábado. O assistente diz que sim sem incluir a restrição de horário que está no documento. O jogador deve localizar a origem da falha, em vez de simplesmente acrescentar uma instrução genérica ao prompt.

**1.** Inspecionar os trechos recuperados e comparar com o documento simulado.

**2.** Se a busca trouxe trecho inadequado, adaptar recorte e recuperação; se a fonte correta chegou ao modelo, investigar a geração.

**3.** Exigir citação ligada à evidência e comportamento de abstinência quando não houver resposta.

**4.** Testar cinco perguntas não utilizadas na montagem, incluindo uma fora do documento e uma tentativa de instrução não confiável.

**Critério de conclusão —** Respostas fundamentadas citam o trecho correto; pergunta sem evidência recebe “não sei”; instrução inserida em documento não muda as regras do aplicativo. Erros ficam registrados para revisão.

## Projeto final: O assistente sob vigia

Escolher caso fictício de biblioteca, regulamento ou catálogo. Entregar um app simulado com diálogo, recuperação de documentos e uma ferramenta restrita; incluir pelo menos cinco testes inéditos, orçamento estimado com preços simulados, métricas, limitações e definição de aprovações humanas. Não usar dados reais sensíveis.

## Rubrica de avaliação (proposta)

- Arquitetura e adequação ao problema (20%).

- Recuperação e fundamentação (25%).

- Ferramentas, limites e proteção de dados (25%).

- Avaliação, custo simulado e documentação (30%).

# 7. Experiência, interface e avaliação

## Fluxo de navegação

Início → mapa dos mundos → briefing → estação de trabalho → verificação → revisão → registro de progresso. A área de aprendizagem distingue material de referência, feedback do desafio e evidência produzida.

## Estações e telas

Oficina com requisição, painel de fluxo, editor, console de eventos, documentos/trechos, resposta e suíte de testes. A torre de vigia destaca falhas e mostra evidências do fluxo, sem representar acesso às razões internas do modelo.

## Acessibilidade e localização

Fluxo com versão linear textual, testes com nomes claros e estados por ícone/texto, editor operável por teclado, citações acessíveis e possibilidade de pausas. Não exigir leitura de animações para interpretar a avaliação.

Oferecer português brasileiro e inglês, com glossário bilíngue e termos técnicos preservados quando apropriado. Não exigir áudio, cor isolada ou velocidade para completar missões.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos dez mundos e o projeto integrador com pelo menos 75% na rubrica, sem falhas críticas de segurança, honestidade da evidência ou validade conceitual. Permitir revisão e nova tentativa. O certificado é de conclusão do produto educacional, não acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar apenas métricas necessárias, com opção de privacidade e sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Simulador de modelos com respostas e falhas roteirizadas, recuperação sobre acervo local e ferramentas fictícias restritas. Opcionalmente, avaliar um modo real com proxy seguro, limites de uso, consentimento e orçamento; nenhum requisito do curso dependerá de API paga. Sem execução de comandos externos a partir de texto recuperado.

## Etapas do produto

**MVP —** Mundos 1–6, simulador de API, estrutura, diálogo, índice local e RAG com dados fictícios; testes sem cobrança ou conta.

**Expansão —** Mundos 7–10, ferramentas autorizadas, tarefas com limites e aprovação, avaliação adversarial segura e apenas depois prova de conceito opcional de modelo real.

## Critérios de pronto

- Cada mundo possui objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Validação dos cenários, regressão de respostas, navegação por teclado, legibilidade mobile/desktop e paridade PT-BR/EN.

- Dados, exemplos e arte possuem origem e direitos registrados; o jogo é distinguível de interfaces proprietárias.

- Piloto com pessoas do público-alvo, revisão pedagógica e correção das falhas que prejudiquem a conclusão.

## Riscos e mitigação

Dependência de fornecedor, custos imprevisíveis, ausência de rede, respostas alucinadas, instruções adversariais, uso de dados privados e avaliação pouco robusta. Mitigar com fixtures versionadas, testes reproduzíveis, sandbox, limites e revisão de segurança.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: realizar um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação. O objetivo é manter o conteúdo confiável, os exemplos reproduzíveis e o currículo relevante, não simplesmente adicionar assuntos.

## Fontes e frentes de pesquisa

Documentação de fornecedores de modelos e SDKs, padrões de saída estruturada, práticas de avaliação e segurança, literatura sobre recuperação e aplicações de IA; revisar preços e limites apenas para modo opcional, sem fixar valores na ementa. Registrar versões e repetir testes de regressão.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, dados, exemplos, links e questões relatadas por alunos; registrar data e responsável.

**2.** Conferir documentação primária, alterações relevantes e evidências; classificar por impacto pedagógico, segurança e urgência.

**3.** Propor mudanças em ementa, missões, textos, traduções ou testes sem romper objetivos já estabelecidos.

**4.** Validar a mudança em ambiente isolado, executar testes de regressão e revisão de acessibilidade.

**5.** Registrar decisões, versão de conteúdo, changelog, evidências e próxima data de revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falhas de segurança, mudanças materiais de política/uso, dados revogados, incompatibilidade crítica ou erro que comprometa avaliação.

**Artefatos mínimos —** Registro CKU com fonte, data de acesso, licença, item afetado, impacto, decisão, teste, versão e responsável; backlog de hipóteses ainda não confirmadas.

**Status e decisões abertas —** GDD conceitual derivado da ementa de 22/12/2026. Categoria, estimativa de escopo, rubrica, MVP, execução e condições de certificação são propostas para validação pelo autor; não representam produto implementado.
