**CODE FAUNA / GAME DESIGN DOCUMENT**

**Raven.sh**

Command your world.

**Linux, Git e DevOps**

Um centro de computação antigo guarda projetos que precisam ser recuperados, reorganizados e colocados em operação. Raven guia a exploração de arquivos, processos, históricos de código e entregas automatizadas.

Mascote: Corvo \| Direção artística: Retrocomputação CRT

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Ensinar autonomia no terminal, compreensão de estado, colaboração versionada e entrega reproduzível. O jogador deve aprender a inspecionar antes de alterar, testar antes de publicar e recuperar uma versão quando algo falha.

## Público e fronteiras

Iniciantes em programação, estudantes e desenvolvedores que utilizam ferramentas gráficas mas querem compreender a linha de comando, controle de versão e processos de entrega.

O foco é operação e entrega de software. Coral.py e Hermit.rs tratam implementação, Beaver.flow trata pipelines de dados e Tern.net redes. Raven.sh não executará comandos em arquivos ou sistemas reais do estudante.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                            |
|---------|------------------------------------------------------------------------|
| **01**  | Reativação: compreender terminal, arquivos e permissões.               |
| **02**  | Automação: controlar processos e tarefas repetitivas.                  |
| **03**  | Colaboração: preservar histórico e integrar alterações.                |
| **04**  | Entrega: testar, empacotar, publicar em simulação e recuperar versões. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                |
|----------------|------------------------------------------------------------------|
| **Raven**      | Curador dos sistemas; orienta inspeção e organização.            |
| **Patch**      | Colaborador; apresenta alterações e conflitos de código.         |
| **Relay**      | Operador de entregas; propõe testes, implantações e recuperação. |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Grafite, verde de fósforo e âmbar; terminais inspirados em CRT, árvores de diretórios e grafos de commits. A estética retrô é aplicada à moldura, não à legibilidade do texto. Filtro CRT desligável, sem cintilação obrigatória.

## Paisagem sonora

Ruídos eletrônicos discretos e teclas suaves. Sons de falha não são punitivos; o terminal fornece explicação em texto.

## Metáfora pedagógica e seus limites

Arquivos e processos são representados diretamente; grafos mostram relações entre commits; painéis exibem estágios de entrega. Um commit não é uma cópia de uma pasta e um container não é sinônimo de máquina virtual.

## Paleta de referência

| \#252D2C | \#64766D | \#B2D582 | \#D8AE63 | \#F2EEE4 |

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
| **01**    | Receber uma tarefa de recuperação     |
| **02**    | Inspecionar estado e histórico        |
| **03**    | Planejar comando ou alteração         |
| **04**    | Executar no laboratório isolado       |
| **05**    | Verificar saída, testes e recuperação |

## Formatos de atividades

Terminal guiado; árvore de arquivos; previsão de saída; inspeção de diffs; resolução de conflitos; construção de pipeline visual; comparação de versões e rollback em cenário simulado.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Terminal

**Competência** Shell, caminhos e navegação

**Missão** Localizar um projeto usando caminhos relativos e absolutos.

**Evidência de domínio** Explicar diretório atual e escolher a operação correta.

## 02 — Files

**Competência** Arquivos, diretórios e permissões

**Missão** Reorganizar arquivos e atribuir permissões adequadas aos perfis.

**Evidência de domínio** Preservar arquivos necessários e demonstrar acesso esperado.

## 03 — Processes

**Competência** Processos, sinais e estado

**Missão** Identificar um processo simulado que consome recursos.

**Evidência de domínio** Selecionar ação proporcional e verificar o estado posterior.

## 04 — Scripts

**Competência** Automação de tarefas

**Missão** Organizar uma rotina repetitiva com entradas, condições e tratamento de falha.

**Evidência de domínio** Repetir a rotina com resultados esperados em entradas diferentes.

## 05 — History

**Competência** Git, commits e diffs

**Missão** Registrar alterações pequenas e comparar duas versões.

**Evidência de domínio** Distinguir área de trabalho, preparação e commit.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Branches

**Competência** Branches, merges e conflitos

**Missão** Integrar alterações de dois colaboradores em ambiente simulado.

**Evidência de domínio** Resolver conflito preservando regras válidas e confirmar com testes.

## 07 — Build

**Competência** Testes e integração contínua

**Missão** Organizar pipeline que executa testes antes da entrega.

**Evidência de domínio** Impedir avanço quando uma regra de negócio falha.

## 08 — Release

**Competência** Entrega contínua e rollback

**Missão** Simular publicação de versão com falha e retorno à anterior.

**Evidência de domínio** Distinguir aprovação, publicação e recuperação.

## 09 — Containers

**Competência** Docker, imagens e containers

**Missão** Comparar configuração e instâncias de uma aplicação empacotada.

**Evidência de domínio** Explicar imagem versus container e necessidade de persistência.

## 10 — Operations

**Competência** Kubernetes introdutório e infraestrutura como código

**Missão** Planejar estado desejado de um serviço e descrever configuração reproduzível.

**Evidência de domínio** Justificar replicação, atualização e dependências sem operar infraestrutura real.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## A entrega interrompida

**Cenário** Duas alterações de um projeto fictício entram em conflito. Uma corrige a validação de entrada; outra altera o cálculo de uma saída. O laboratório exibe histórico, diff e testes.

**Sequência de ação** Inspecionar as versões; identificar a intenção de cada mudança; resolver preservando ambas as regras válidas; executar testes; simular publicação; verificar resultado e opção de rollback.

**Critério de sucesso** O histórico registra a resolução, os testes passam e a saída segue as duas regras. O jogador explica por que aceitar integralmente uma das versões seria incorreto.

**Transferência** Em um segundo conflito, uma das regras foi formalmente revogada. A solução deve seguir a especificação vigente, não preservar automaticamente todo o texto.

## Versão que falhou

Uma nova versão passa nos testes iniciais, mas falha em uma verificação simulada de funcionamento. O jogador interrompe a entrega, restaura a versão válida e registra uma nova condição de teste para evitar recorrência.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Entregar um serviço fictício com estrutura de arquivos, histórico de commits, revisão de alterações, pipeline de testes e entrega simulada. Demonstrar uma recuperação de falha, documentar permissões e justificar escolhas de reprodução e manutenção.

## MVP e critérios de expansão

Terminal isolado com navegação e manipulação de arquivos de exemplo, visualização do estado e Git básico. Incluir reinício do laboratório e confirmação de operações destrutivas dentro da simulação; nenhum comando acessa a máquina real.

## Indicadores de aprendizagem

Capacidade de prever efeitos de comandos; recuperação de estado; resolução de conflitos segundo requisitos; qualidade dos testes e evidência de rollback.

## Acessibilidade

Modo de fonte ajustável e alto contraste; terminal navegável por teclado e leitor de tela; saída textual selecionável; alternativa linear para grafos de commits; sem efeitos CRT obrigatórios.

## Riscos de design e limites

O estudante pode copiar comandos sem compreender consequências. Pedir previsão e inspeção de estado, usar ambientes isolados e oferecer reset. Nunca sugerir executar comandos destrutivos fora da simulação.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
