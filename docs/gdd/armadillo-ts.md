*Shape it. Trust it.*

Game Design Document (GDD) conceitual — 22 de dezembro de 2026

# 1. Visão e proposta de valor

Uma catedral de vitrais perdeu partes de suas janelas. O tatu-bola recupera peças representadas por valores, objetos, componentes e estados. Tipos incorretos não encaixam; uma peça que compila mas não atende à intenção deixa o desenho incompleto.

Modelar dados com tipos, compreender limites do compilador e construir um aplicativo React pequeno e funcional, sem decorar tipos por tentativa e erro.

**Área —** TypeScript e React

**Posicionamento —** Core — continuação do Silk.web

**Mascote e direção de arte —** Tatu-bola. Vitral artesanal: cada peça encaixa somente quando sua forma e seu contrato são compatíveis.

**Público —** Pessoas que dominam fundamentos de JavaScript e querem criar interfaces tipadas, testáveis e sustentáveis.

**Entrada —** Diagnóstico de variáveis, objetos, arrays, funções, eventos e DOM/JavaScript básico; indicar os mundos pertinentes do Silk.web sem impedir exploração.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 10 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Limites de escopo

Não abrange todo o ecossistema React, frameworks de renderização, estado global complexo ou backend de produção. Tipagem não substitui validação de entrada e testes. Proposta de stack a validar na revisão de lançamento.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Usar tipos primitivos, objetos, interfaces, funções, uniões, narrowing e genéricos com propósito.

- Distinguir verificação estática de comportamento em tempo de execução; tratar dados externos e valores ausentes.

- Criar componentes React, props, estado, eventos, listas, formulários e estados de carregamento/erro.

- Integrar uma interface acessível a dados simulados e entregar um app com testes e documentação.

## Universo narrativo

O atelier da catedral possui janelas temáticas: contratos, componentes e luz. O tatu-bola é artesão; cada problema de dados ou interação é uma encomenda dos moradores. A restauração progride visualmente quando testes de tipos e de comportamento são satisfeitos.

## Pilares da experiência

**Aprender fazendo —** O conceito é apresentado como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa com interação guiada, avança para decisões independentes e termina com projeto cuja avaliação admite soluções alternativas válidas.

**Aprendizagem sem punição —** Erros são evidências de aprendizagem; não há vidas perdidas, cobrança, prazo compulsório ou bloqueio permanente. A revisão permanece disponível.

## Integração com o ecossistema

Silk.web (JavaScript e interfaces), Ant.api (contratos de dados), Gecko.test (testes), Morpho.ux (experiência), Weaver.hub (colaboração).

# 3. Mecânicas e ciclo de jogo

## Interação central

Editor TypeScript/TSX, painel de diagnósticos, prévia responsiva do vitral/aplicativo e inspeção de tipos. Em missões iniciais, o jogador escolhe e ajusta peças; depois escreve código completo com ajuda gradual.

## Ciclo de uma missão

**1.** Ler o requisito da peça ou componente e identificar entradas, saídas e estados.

**2.** Modelar o contrato e escrever código em pequenos passos.

**3.** Ler diagnósticos; editar sem mascarar erros por coerção indevida.

**4.** Rodar testes de comportamento e comparar com especificação visual e acessível.

**5.** Integrar a peça; explicar por que o contrato importa e reusar o padrão.

## Feedback e recomeço

Erros do compilador recebem explicação contextual e exemplos pequenos. Testes de interação revelam consequências que tipos não detectam. O jogo oferece pistas sobre intenção e alternativas, sem premiar somente a eliminação de mensagens de erro.

## Progressão

Cada mundo combina introdução contextual, treino assistido, desafio independente e verificação de recuperação. A conclusão da missão atualiza o mapa da experiência; o jogador pode rever qualquer missão. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, apresentar um novo caso equivalente para confirmar autonomia.

**Revisão —** Reapresentar conceitos errados em contextos diferentes. Distinguir erro conceitual, erro operacional e necessidade de acessibilidade.

# 4. Currículo e mundos 01–05

## 01. Shell

**Conteúdo —** Tipos básicos, inferência e motivação para TypeScript.

**Missão —** Corrigir etiquetas de vitrais com valores e tipos incompatíveis.

**Aceite —** Sem erros estáticos; sem mascarar tipos com any.

## 02. Shapes

**Conteúdo —** Objetos, arrays, interfaces e contratos.

**Missão —** Modelar catálogo de peças com propriedades obrigatórias e opcionais.

**Aceite —** Contrato consistente e coleções manipuladas corretamente.

## 03. Joints

**Conteúdo —** Parâmetros, retornos e funções tipadas.

**Missão —** Criar função que calcula o encaixe de uma peça.

**Aceite —** Entradas/saídas coerentes e casos de teste.

## 04. Choices

**Conteúdo —** Uniões, valores ausentes, narrowing e casos discriminados.

**Missão —** Tratar peças disponíveis, quebradas e desconhecidas.

**Aceite —** Todos os estados pertinentes cobertos; null/undefined tratados.

## 05. Molds

**Conteúdo —** Genéricos, restrições e reuso.

**Missão —** Construir um molde reaproveitável para listas variadas.

**Aceite —** Preserva informação de tipo e evita abstração desnecessária.

# 5. Currículo e mundos 06–10

## 06. Panes

**Conteúdo —** Componentes React, props e composição.

**Missão —** Criar uma janela com componentes reutilizáveis.

**Aceite —** Props claras, composição correta e render esperado.

## 07. Light

**Conteúdo —** Estado e eventos, atualização previsível.

**Missão —** Alternar iluminação e selecionar peças sem corromper estado.

**Aceite —** Interações corretas e atualização coerente.

## 08. Frames

**Conteúdo —** Listas, chaves, formulários e acessibilidade.

**Missão —** Montar formulário de pedidos com erros legíveis.

**Aceite —** Rótulos, teclado, validação e lista consistente.

## 09. Window

**Conteúdo —** Busca assíncrona, carregamento, erro e validação de resposta.

**Missão —** Consultar catálogo fictício, lidar com erro e dado inválido.

**Aceite —** Estados distintos; resposta externa validada.

## 10. Cathedral

**Conteúdo —** Projeto final de aplicativo React tipado.

**Missão —** Montar painel de encomendas ou inventário com fluxo completo.

**Aceite —** Compilação, comportamento, acessibilidade, teste e README.

# 6. Missão de referência e projeto final

## O catálogo que compila e ainda falha

O catálogo recebe um JSON de uma fonte simulada. O programa compila porque declarou que todos os itens são válidos, mas um registro não contém preço e outro apresenta um campo incompatível. A interface precisa comunicar o problema sem quebrar nem inventar dados.

**1.** Definir o contrato de dados esperados e os estados da interface.

**2.** Tratar o JSON como entrada não confiável e aplicar validação explícita.

**3.** Renderizar loading, sucesso, vazio e falha; comunicar registro inválido de modo acessível.

**4.** Rodar verificações estáticas e cenários de comportamento com dados bons, incompletos e incorretos.

**Critério de conclusão —** O aplicativo trata respostas válidas e inválidas, sem afirmar que a tipagem garante a validade de um payload externo. Nenhum erro é ocultado por conversão de tipo sem justificativa.

## Projeto final: A janela viva

Construir um catálogo, agenda, painel de tarefas ou inventário React tipado. O app deve incluir componentes, formulários acessíveis, filtros, fonte de dados simulada, estados assíncronos, pelo menos três testes relevantes e instruções de uso.

## Rubrica de avaliação (proposta)

- Modelagem de dados e contratos (25%).

- Componentização e comportamento (30%).

- Validação, estados de erro e testes (25%).

- Acessibilidade, documentação e clareza (20%).

# 7. Experiência, interface e avaliação

## Fluxo de navegação

Início → mapa dos mundos → briefing → estação de trabalho → verificação → revisão → registro de progresso. A área de aprendizagem distingue material de referência, feedback do desafio e evidência produzida.

## Estações e telas

Atelier com inventário de peças, editor, diagnósticos agrupados por categoria, prévia do aplicativo e histórico de versões. O vitral é recompensa visual, não meio exclusivo de interpretar acerto.

## Acessibilidade e localização

Editor navegável por teclado, diagnósticos associados à linha, contraste e ícones/texto além da cor, prévia com foco e formulários rotulados; alternativa ao drag-and-drop.

Oferecer português brasileiro e inglês, com glossário bilíngue e termos técnicos preservados quando apropriado. Não exigir áudio, cor isolada ou velocidade para completar missões.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos dez mundos e o projeto integrador com pelo menos 75% na rubrica, sem falhas críticas de segurança, honestidade da evidência ou validade conceitual. Permitir revisão e nova tentativa. O certificado é de conclusão do produto educacional, não acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar apenas métricas necessárias, com opção de privacidade e sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Execução isolada de exemplos pequenos com compilador TypeScript e ambiente React versionados; prévia restrita em sandbox, dependências controladas e API simulada. Não instalar pacotes arbitrários nem executar código no contexto principal.

## Etapas do produto

**MVP —** Mundos 1–5, editor, compilação, testes, vitral com peças e missões de modelagem de dados; protótipo de componente no mundo 6.

**Expansão —** Mundos 6–10, ambiente React integrado com estados assíncronos, acessibilidade e exportação do projeto final.

## Critérios de pronto

- Cada mundo possui objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Validação dos cenários, regressão de respostas, navegação por teclado, legibilidade mobile/desktop e paridade PT-BR/EN.

- Dados, exemplos e arte possuem origem e direitos registrados; o jogo é distinguível de interfaces proprietárias.

- Piloto com pessoas do público-alvo, revisão pedagógica e correção das falhas que prejudiquem a conclusão.

## Riscos e mitigação

Mudança de versões, diagnósticos confusos, diferenças entre tipos e runtime, exemplos que compilam mas não atendem aos requisitos. Fixar versões, automatizar testes e manter múltiplas respostas corretas.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: realizar um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação. O objetivo é manter o conteúdo confiável, os exemplos reproduzíveis e o currículo relevante, não simplesmente adicionar assuntos.

## Fontes e frentes de pesquisa

TypeScript Handbook, documentação oficial do React, notas de versão e orientações de acessibilidade; revisar versões, exemplos de TSX, depreciações, diagnósticos e exercícios. Separar mudança de API de objetivo conceitual.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, dados, exemplos, links e questões relatadas por alunos; registrar data e responsável.

**2.** Conferir documentação primária, alterações relevantes e evidências; classificar por impacto pedagógico, segurança e urgência.

**3.** Propor mudanças em ementa, missões, textos, traduções ou testes sem romper objetivos já estabelecidos.

**4.** Validar a mudança em ambiente isolado, executar testes de regressão e revisão de acessibilidade.

**5.** Registrar decisões, versão de conteúdo, changelog, evidências e próxima data de revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falhas de segurança, mudanças materiais de política/uso, dados revogados, incompatibilidade crítica ou erro que comprometa avaliação.

**Artefatos mínimos —** Registro CKU com fonte, data de acesso, licença, item afetado, impacto, decisão, teste, versão e responsável; backlog de hipóteses ainda não confirmadas.

**Status e decisões abertas —** GDD conceitual derivado da ementa de 22/12/2026. Categoria, estimativa de escopo, rubrica, MVP, execução e condições de certificação são propostas para validação pelo autor; não representam produto implementado.
