**CODE FAUNA / GAME DESIGN DOCUMENT**

**Mantis.sec**

Protect what matters.

**Segurança cibernética defensiva**

Uma cidade digital apresenta sinais de comprometimento em serviços essenciais. Mantis acompanha o jogador na proteção de ativos, investigação de alertas e recuperação de operações. O desafio está em tomar decisões proporcionais às evidências, não em atacar sistemas reais.

Mascote: Louva-a-deus \| Direção artística: Cyberpunk neon noir

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Ensinar fundamentos de risco, identidade, criptografia, privacidade e resposta a incidentes. Desenvolver a capacidade de distinguir alerta de evidência, preservar dados e proteger confidencialidade, integridade e disponibilidade.

## Público e fronteiras

Iniciantes em segurança, estudantes de computação e pessoas responsáveis por aplicações ou informações. Não se exige experiência com ferramentas de ataque ou conhecimento prévio de redes.

O foco é defesa e autorização. Tern.net trata comunicação e Raven.sh trata operação de ambientes. Todas as missões de Mantis.sec são simuladas e não requerem acesso a terceiros, credenciais ou infraestrutura real.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                               |
|---------|---------------------------------------------------------------------------|
| **01**  | Inventário: conhecer ativos, riscos e responsabilidades.                  |
| **02**  | Proteção: fortalecer identidade, privilégios e controles.                 |
| **03**  | Investigação: interpretar sinais sem confundir suspeita e conclusão.      |
| **04**  | Resiliência: conter incidentes, recuperar serviços e registrar melhorias. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                       |
|----------------|-------------------------------------------------------------------------|
| **Mantis**     | Investigador; orienta o raciocínio baseado em evidências.               |
| **Iris**       | Responsável por identidade e privacidade; questiona acessos excessivos. |
| **Volt**       | Operador de serviços; traz necessidades de continuidade e recuperação.  |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Cidade noturna em grafite, neon verde e violeta. Painéis de eventos, mapas de confiança e cartões de ativos formam o núcleo das missões. O brilho é controlado e não há exigência de animações rápidas ou efeitos de piscar.

## Paisagem sonora

Ambient eletrônico discreto, com pulsos suaves para eventos. Não simular alarmes estridentes nem usar urgência artificial como requisito de desempenho.

## Metáfora pedagógica e seus limites

Portas → controles de acesso; credenciais → identidade; alertas → indícios; distritos → domínios de confiança. Uma porta fechada não garante segurança: é preciso verificar autorização, contexto e registros.

## Paleta de referência

| \#242B33 | \#77A83D | \#8C75B7 | \#43AEB0 | \#F3F0E6 |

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

| **Etapa** | **Ação do jogador**                     |
|-----------|-----------------------------------------|
| **01**    | Receber relato ou alerta simulado       |
| **02**    | Identificar ativo, impacto e evidências |
| **03**    | Selecionar controle proporcional        |
| **04**    | Simular ação e avaliar consequência     |
| **05**    | Documentar decisão e recuperação        |

## Formatos de atividades

Triagem de alertas; revisão de permissões; classificação de mensagens suspeitas; leitura de logs fictícios; escolha de controles; recuperação de serviços e elaboração de relatório de incidente.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Assets

**Competência** Ativos, ameaças, vulnerabilidades e riscos

**Missão** Priorizar proteção de um serviço a partir de criticidade e impacto.

**Evidência de domínio** Distinguir ativo, ameaça e vulnerabilidade; justificar a prioridade.

## 02 — Identity

**Competência** Autenticação e autorização

**Missão** Definir permissões para três perfis de uma aplicação simulada.

**Evidência de domínio** Diferenciar confirmar identidade de permitir uma ação.

## 03 — Keys

**Competência** Criptografia, hashes e senhas

**Missão** Escolher formas de proteger dados em trânsito e verificar integridade.

**Evidência de domínio** Explicar a diferença entre criptografia reversível e hash.

## 04 — Trust

**Competência** Menor privilégio e segmentação

**Missão** Reduzir acessos desnecessários em uma rede fictícia.

**Evidência de domínio** Preservar o serviço necessário enquanto limita permissões.

## 05 — Signals

**Competência** Logs, alertas e anomalias

**Missão** Relacionar eventos fictícios com horário, origem e contexto.

**Evidência de domínio** Separar hipótese de evidência conclusiva e registrar incertezas.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Deception

**Competência** Phishing e engenharia social

**Missão** Avaliar mensagens simuladas e escolher a forma de verificar autenticidade.

**Evidência de domínio** Justificar sinais de risco e indicar um canal seguro de confirmação.

## 07 — Shields

**Competência** Segurança de aplicações

**Missão** Revisar controles conceituais de validação, atualização e autorização.

**Evidência de domínio** Selecionar uma medida defensiva adequada a um cenário fechado.

## 08 — Privacy

**Competência** Minimização, retenção e acesso a dados

**Missão** Redesenhar um formulário que solicita dados desnecessários.

**Evidência de domínio** Justificar quais informações são necessárias e limitar exposição.

## 09 — Response

**Competência** Triagem, contenção e recuperação

**Missão** Investigar sessão suspeita e restabelecer acesso seguro.

**Evidência de domínio** Ordenar ações proporcionais, preservar evidência e verificar recuperação.

## 10 — Resilience

**Competência** Plano defensivo e continuidade

**Missão** Construir plano com ativos, responsáveis, controles e recuperação.

**Evidência de domínio** Explicar prioridades, lacunas e critérios de restauração.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## Credencial suspeita

**Cenário** Um alerta simulado aponta acesso fora do padrão. O serviço ainda funciona e um operador legítimo pode estar viajando. Há logs fictícios, registros de sessão e política de acesso.

**Sequência de ação** Inspecionar sinais; listar hipóteses; solicitar verificação pelo canal simulado; restringir a sessão confirmada como comprometida; preservar eventos; confirmar continuidade do serviço.

**Critério de sucesso** A ação é justificada por evidências e limitada à sessão afetada. O relatório diferencia fatos, hipóteses e medidas tomadas, sem atribuir culpa sem prova.

**Transferência** Um novo alerta é um falso positivo. O jogador demonstra que não bloquearia todos os acessos por causa de um sinal isolado.

## Permissões excessivas

Um perfil de leitura recebeu direito de alterar registros. O jogador compara suas funções autorizadas, remove o privilégio desnecessário e testa se as tarefas legítimas continuam disponíveis. A missão mede proteção e continuidade.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Elaborar um plano defensivo e relatório de resposta para a cidade simulada: inventário de ativos, riscos, controles, cronologia de evidências, ações de contenção e verificação de recuperação. Incluir riscos residuais e limites da conclusão.

## MVP e critérios de expansão

Três laboratórios isolados: identidade e permissões, análise de mensagens fictícias e triagem de logs sintéticos. Não incluir conexões externas, alvos reais ou credenciais reais.

## Indicadores de aprendizagem

Distinção entre autenticação e autorização; identificação de evidências relevantes; proporcionalidade de ações; preservação de serviços legítimos e dados pessoais.

## Acessibilidade

Alertas com texto e ícone além da cor; logs em formato tabular e leitura linear; mapa de confiança com alternativa de lista; brilho reduzido; sem contagem regressiva obrigatória.

## Riscos de design e limites

A narrativa pode premiar bloqueios indiscriminados ou estimular atribuições injustificadas. Avaliar proporcionalidade, autorização e impacto. Não ensinar abuso, não aceitar alvos reais e não simular incidentes usando dados pessoais.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
