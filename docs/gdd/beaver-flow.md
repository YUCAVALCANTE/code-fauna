**CODE FAUNA / GAME DESIGN DOCUMENT**

**Beaver.flow**

Build the flow.

**Engenharia de dados**

Uma comunidade ribeirinha precisa de canais, reservatórios e estações de tratamento para receber informações confiáveis. Beaver guia o jogador na construção de fluxos que devem continuar funcionando quando chegam novos lotes ou uma estação falha.

Mascote: Castor \| Direção artística: Diorama 3D

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Desenvolver a capacidade de pensar em fluxos, dependências, qualidade, rastreabilidade e recuperação de falhas. Ensinar que um pipeline que termina sem erro não é necessariamente um pipeline correto.

## Público e fronteiras

Estudantes, analistas que desejam avançar para engenharia de dados e iniciantes em arquitetura de dados. Noções de tabelas ajudam, mas os primeiros mundos apresentam os conceitos necessários.

O foco é ingestão, transformação e entrega de dados. Mole.sql trata persistência e consulta; Sepia.lab usa os dados para investigar; Raven.sh trata operação e entrega de software. A arquitetura de nuvem é tratada conceitualmente.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                                       |
|---------|-----------------------------------------------------------------------------------|
| **01**  | Nascente: conectar fontes e conhecer seus formatos.                               |
| **02**  | Tratamento: organizar reservatórios, camadas e controles de qualidade.            |
| **03**  | Expansão: coordenar dependências e lidar com volumes e eventos.                   |
| **04**  | Resiliência: rastrear falhas, recuperar fluxos e entregar indicadores confiáveis. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                   |
|----------------|---------------------------------------------------------------------|
| **Beaver**     | Construtor; orienta decisões de fluxo e capacidade.                 |
| **Brook**      | Responsável pela qualidade; compara amostras e contratos.           |
| **Reed**       | Operador de estações; apresenta incidentes, atrasos e dependências. |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Dioramas de rios, madeira, vegetação e estações modulares. Cada transformação aparece como um módulo com entradas, saídas e estado. Os dados também são mostrados em tabelas e contadores; a câmera não precisa se mover para que o estudante compreenda o fluxo.

## Paisagem sonora

Água suave, madeira e pequenos sons mecânicos. Alertas de atraso e falha são acompanhados por rótulos e não criam pressão temporal.

## Metáfora pedagógica e seus limites

Água → dados; canais → pipelines; reservatórios → armazenamento; estações → transformação e controle. Vazão e capacidade são analogias: linhas por segundo e bytes não equivalem literalmente a litros.

## Paleta de referência

| \#29463F | \#638E65 | \#77B3C7 | \#B98A57 | \#F1EEE1 |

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
| **01**    | Receber uma necessidade de informação |
| **02**    | Inspecionar origem e contrato         |
| **03**    | Montar o fluxo e suas dependências    |
| **04**    | Simular execução e falhas             |
| **05**    | Validar saída e rastrear a origem     |

## Formatos de atividades

Construção modular de DAGs; comparação de amostras antes e depois; classificação de problemas de qualidade; análise de dependências; experimentos de atraso; leitura de linhagem e reprocessamento.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Source

**Competência** Origens, formatos e ingestão

**Missão** Conectar uma fonte de registros e outra de eventos, preservando identificação e data.

**Evidência de domínio** Distinguir coleta de transformação e identificar campos obrigatórios.

## 02 — Flow

**Competência** ETL e ELT

**Missão** Organizar extração, carga e transformação em ordens distintas.

**Evidência de domínio** Explicar em que local e momento cada transformação ocorre.

## 03 — Reservoir

**Competência** Warehouse, lake e lakehouse

**Missão** Selecionar reservatórios para arquivos brutos e consultas analíticas.

**Evidência de domínio** Justificar escolha por formato, uso e necessidade de governança.

## 04 — Layers

**Competência** Bronze, Silver e Gold

**Missão** Construir camadas de origem preservada, dados tratados e agregações.

**Evidência de domínio** Rastrear um indicador até a origem e não sobrescrever dados brutos.

## 05 — Quality

**Competência** Contratos, nulos, duplicidades

**Missão** Inspecionar lote com campos ausentes e entregas repetidas.

**Evidência de domínio** Aplicar regras justificadas e reconciliar entradas, rejeições e saídas.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Schedule

**Competência** Dependências e orquestração

**Missão** Montar fluxo em que relatórios dependem de duas fontes prontas.

**Evidência de domínio** Executar na ordem correta e impedir saída incompleta após uma falha.

## 07 — Rapids

**Competência** Batch e streaming

**Missão** Comparar lote diário e eventos que chegam com atraso.

**Evidência de domínio** Explicar atualização, latência e tratamento de eventos tardios.

## 08 — Scale

**Competência** Particionamento e processamento distribuído

**Missão** Distribuir registros entre estações com volumes desiguais.

**Evidência de domínio** Reconhecer desequilíbrio e justificar uma chave de partição.

## 09 — Trace

**Competência** Lineage e observabilidade

**Missão** Investigar a origem de um indicador que mudou inesperadamente.

**Evidência de domínio** Localizar etapa afetada por evidências e verificar o reprocessamento.

## 10 — Cloud

**Competência** Capacidade, custo e governança

**Missão** Comparar cenários com diferentes frequências e volumes de execução.

**Evidência de domínio** Justificar trade-offs de capacidade, custo e qualidade sem prometer economia real.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## A cheia de registros

**Cenário** Um mesmo lote chega duas vezes à estação; os indicadores Gold aumentam indevidamente. A chave de evento e a data de ingestão estão disponíveis.

**Sequência de ação** Rastrear o lote; verificar se a chave identifica um evento de maneira única; definir deduplicação; preservar Bronze; reprocessar Silver e Gold; comparar contagens e somas.

**Critério de sucesso** Os totais retornam ao esperado, registros legítimos são preservados e uma repetição do processamento não cria novos registros. O jogador documenta a regra.

**Transferência** Uma atualização legítima chega para um registro existente. Diferenciar reentrega de uma nova versão e justificar a política de atualização.

## A estação em atraso

Uma fonte diária ainda não chegou, mas o indicador está agendado. O jogador identifica a dependência, impede publicação incompleta, informa a defasagem e reexecuta apenas as etapas afetadas quando a fonte fica disponível.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Projetar um pipeline de ponta a ponta para indicadores de uma comunidade: diagrama de dependências, regras de qualidade, trilha de linhagem, evidências de reprocessamento e justificativa de custos e latência. Simular uma falha e demonstrar recuperação.

## MVP e critérios de expansão

Ingestão de duas fontes pequenas, transformação, deduplicação e validação de saída. Um editor visual de fluxo e tabelas antes/depois é suficiente. Adiar distribuição real, nuvem e grandes volumes até validar a metáfora.

## Indicadores de aprendizagem

Reconciliação de contagens e totais; identificação da etapa causadora de uma falha; preservação de registros legítimos; qualidade da justificativa de reprocessamento.

## Acessibilidade

Modo de lista ordenada do pipeline com entradas, saídas e dependências; avisos textuais de falha; controle de animação da água; alternativas ao arrastar módulos, incluindo seleção e conexão por teclado.

## Riscos de design e limites

O jogador pode otimizar apenas vazão e esquecer qualidade. Tornar controles de integridade e rastreabilidade condições de conclusão. Custos e volumes simulados não representam preços ou benchmarks de provedores.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
