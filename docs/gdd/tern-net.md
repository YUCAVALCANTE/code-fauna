**CODE FAUNA / GAME DESIGN DOCUMENT**

**Tern.net**

Everything is connected.

**Redes de computadores**

Um arquipélago depende da circulação de mensagens para manter suas comunidades conectadas. Tern ajuda a estabelecer caminhos, diagnosticar interrupções e compreender o que acontece entre a origem e o destino de uma requisição.

Mascote: Andorinha-do-mar \| Direção artística: Minimalismo geométrico

**10 mundos propostos / Português e inglês**

Yury Cavalcante \| Dezembro de 2026 \| Versão 1.0

Documento conceitual. Não representa um jogo publicado nem especifica código, arquitetura ou infraestrutura. Novas decisões criativas e pedagógicas dependem de aprovação e validação.

**01 / GAME DESIGN DOCUMENT**

Visão, universo e narrativa

## Propósito

Ensinar redes como um sistema de camadas, protocolos, endereços e decisões de encaminhamento. O estudante aprende a explicar o percurso de uma mensagem e a diagnosticar uma falha a partir de evidências.

## Público e fronteiras

Iniciantes em redes, estudantes de computação e desenvolvedores que desejam compreender o funcionamento da comunicação entre aplicações. Não é preciso configurar uma rede real.

Tern.net aborda comunicação; Silk.web aborda aplicações web; Raven.sh aborda operação; Mantis.sec aborda defesa. O laboratório de Tern.net é uma representação didática, não uma ferramenta de diagnóstico de redes reais.

## A jornada em quatro atos

| **Ato** | **Transformação narrativa**                                              |
|---------|--------------------------------------------------------------------------|
| **01**  | Ilhas: descobrir nós, topologias e papéis de comunicação.                |
| **02**  | Endereços: conectar comunidades por nomes, endereços e rotas.            |
| **03**  | Tráfego: observar transporte, requisições e congestionamento.            |
| **04**  | Conectividade: projetar redundância e restaurar serviços com evidências. |

## Personagens propostos

| **Personagem** | **Papel no jogo**                                                        |
|----------------|--------------------------------------------------------------------------|
| **Tern**       | Mensageira; acompanha o percurso das mensagens.                          |
| **Beacon**     | Cartógrafo; explica endereços, nomes e rotas.                            |
| **Gale**       | Operador de enlaces; apresenta falhas, atrasos e cenários de capacidade. |

**02 / GAME DESIGN DOCUMENT**

Direção artística e experiência

## Linguagem visual

Mapa aéreo de ilhas geométricas, azul oceânico, branco e amarelo. Os caminhos aparecem como linhas com setas, rótulos de capacidade e estado. Um painel de camadas mostra endereços e mensagens de modo legível.

## Paisagem sonora

Ambiente oceânico discreto e notas curtas para transmissão, chegada e perda; sons são sempre opcionais e duplicados por informações visuais e textuais.

## Metáfora pedagógica e seus limites

Ilhas → nós; rotas → enlaces; mensagens → tráfego. Um caminho desenhado não representa automaticamente um protocolo; diferenciar nomes, endereços, pacotes, conexões e conteúdo da aplicação.

## Paleta de referência

| \#234C66 | \#679CC4 | \#E5BB57 | \#6CA8A7 | \#F2F4EF |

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

| **Etapa** | **Ação do jogador**                  |
|-----------|--------------------------------------|
| **01**    | Receber solicitação de comunicação   |
| **02**    | Inspecionar topologia e camada       |
| **03**    | Prever caminho e possíveis falhas    |
| **04**    | Simular transmissão e medir          |
| **05**    | Diagnosticar e confirmar recuperação |

## Formatos de atividades

Montagem de topologia; ordenação de camadas; cálculo simples de sub-redes; previsão de rotas; comparação TCP/UDP; leitura de eventos; diagnóstico de serviços em simulação.

## Progressão e recompensas

Cada mundo começa com uma atividade diagnóstica opcional, apresenta um exemplo guiado e avança para exercícios de aplicação. A conclusão exige uma tarefa autônoma e uma variante de transferência. XP e conquistas podem celebrar competências, mas não substituem esses critérios.

## Feedback e recuperação

As pistas começam com uma pergunta de orientação, evoluem para uma indicação de onde investigar e, se necessário, apresentam um exemplo comentado. A tentativa pode ser refeita sem perder progresso; soluções alternativas válidas devem ser aceitas. Erros revelam por que a resposta não atende ao objetivo.

**04 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 1 de 2 \| Mundos 01 a 05

## 01 — Nodes

**Competência** Topologia e cliente-servidor

**Missão** Conectar dois clientes a um serviço e comparar topologias.

**Evidência de domínio** Identificar papéis e pontos únicos de falha.

## 02 — Layers

**Competência** OSI e TCP/IP

**Missão** Associar eventos de comunicação à camada apropriada.

**Evidência de domínio** Explicar responsabilidades sem tratar os dois modelos como idênticos.

## 03 — Address

**Competência** IP e sub-redes

**Missão** Distribuir endereços em duas redes didáticas.

**Evidência de domínio** Identificar quais hosts pertencem à mesma sub-rede com a máscara dada.

## 04 — Names

**Competência** DNS

**Missão** Resolver o nome de um serviço para um endereço simulado.

**Evidência de domínio** Distinguir falha de resolução de falha de conectividade.

## 05 — Routes

**Competência** Roteamento

**Missão** Escolher caminhos alternativos após um enlace indisponível.

**Evidência de domínio** Explicar a rota segundo os custos configurados e identificar destinos sem rota.

**05 / GAME DESIGN DOCUMENT**

Currículo e mapa de mundos

Etapa 2 de 2 \| Mundos 06 a 10

## 06 — Transport

**Competência** TCP e UDP

**Missão** Comparar transmissão de dados com perda simulada.

**Evidência de domínio** Justificar a escolha de transporte segundo requisitos da aplicação.

## 07 — Web

**Competência** HTTP e HTTPS

**Missão** Acompanhar uma requisição e sua resposta, incluindo proteção em trânsito.

**Evidência de domínio** Distinguir camada de aplicação e função do TLS.

## 08 — Traffic

**Competência** Latência, vazão e congestionamento

**Missão** Aumentar carga em um enlace com capacidade limitada.

**Evidência de domínio** Interpretar atraso, filas e vazão sem confundir unidades.

## 09 — Balance

**Competência** Distribuição de carga e redundância

**Missão** Distribuir requisições entre serviços com capacidades distintas.

**Evidência de domínio** Reconhecer falhas e explicar a estratégia de redistribuição.

## 10 — Network

**Competência** Projeto de rede

**Missão** Projetar comunicação entre ilhas com requisitos de disponibilidade.

**Evidência de domínio** Justificar topologia, endereçamento, redundância e testes de recuperação.

**06 / GAME DESIGN DOCUMENT**

Missões de referência

## A ilha isolada

**Cenário** Uma aplicação não responde para os habitantes de uma ilha. A simulação fornece estado dos enlaces, resolução DNS e resposta do serviço.

**Sequência de ação** Verificar o caminho entre os nós; comparar acesso por nome e endereço no laboratório; verificar resposta da aplicação; localizar a camada da falha; alterar apenas o elemento necessário; testar novamente.

**Critério de sucesso** O diagnóstico identifica a origem da falha com evidências. O jogador comprova a recuperação do serviço e não confunde indisponibilidade de DNS com interrupção de todos os enlaces.

**Transferência** O segundo cenário possui DNS correto e serviço indisponível. Repetir a investigação com novas evidências em vez de aplicar a correção anterior.

## O porto congestionado

Um caminho de baixa capacidade recebe mais mensagens que pode transmitir. O jogador compara latência e vazão, propõe redistribuição de tráfego e verifica se a nova rota melhora o resultado sem criar outro gargalo.

## Avaliação formativa

A primeira tentativa registra uma previsão antes de revelar o resultado. A avaliação considera a coerência da decisão, o resultado observado e a capacidade de explicar uma alternativa. O feedback identifica a etapa em que o raciocínio se desviou, não apenas uma nota final.

**O sucesso é demonstrado pela competência adquirida, não pelo número de tentativas ou pela velocidade.**

**07 / GAME DESIGN DOCUMENT**

Avaliação, acessibilidade e evolução

## Projeto final

Construir e justificar uma topologia para o arquipélago, com plano de endereçamento, serviços, caminho de uma requisição e redundância. Simular uma falha de enlace e uma falha de serviço; entregar diagnóstico e evidência de recuperação.

## MVP e critérios de expansão

Mapa de nós e enlaces, envio de mensagens, resolução DNS e comparação de latências. O laboratório deve explicitar a unidade e os parâmetros simulados; adiar protocolos completos e topologias extensas.

## Indicadores de aprendizagem

Acerto na identificação da camada da falha; distinção entre latência e vazão; previsão de caminhos; capacidade de comprovar recuperação em uma topologia inédita.

## Acessibilidade

Representação linear de nós, enlaces e rotas com rótulos; modo de tabela de mensagens; comandos alternativos ao arrastar; controle de velocidade de animação e descrição textual de alterações na topologia.

## Riscos de design e limites

O mapa pode sugerir que pacotes seguem sempre o mesmo caminho ou que latência depende apenas da distância. Explicitar simplificações, condições de simulação e efeitos de congestionamento. Não interpretar números simulados como medições reais.

## Validação e governança

Prototipar as atividades centrais, revisar rigor com especialistas e testar compreensão com iniciantes. Avaliar equivalência entre idiomas, legibilidade, navegação por teclado e alternativas aos desafios visuais. Após o piloto, revisar o currículo e registrar decisões. Não há datas de lançamento, métricas comprovadas ou licença definida para este jogo.

Referência interna: Code Fauna — Project Master Document v2.0, dezembro de 2026. Os dez mundos e a missão principal preservam o documento-mestre; personagens secundários, atividades detalhadas, paleta e regras de progressão são novas propostas.
