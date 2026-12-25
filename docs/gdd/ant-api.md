CONCEPÇÃO DE PRODUTO • VERSÃO 1.0 • DEZEMBRO DE 2026

Ant.api

## Back-end, APIs e integração de serviços

Small requests. Powerful systems.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Formiga · Colônia Atlas                                  |
| Status                                       | No ar, completo desde 25/12/2026: 12 mundos, 36 missões e projeto final ([jogar](https://yucavalcante.com/ant-api/)) |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

A colônia Atlas recebe solicitações de abastecimento e precisa conectá-las a serviços confiáveis. A formiga Ada orienta o aprendiz na passagem do pedido à resposta.

Silk.web concentra-se no cliente; Tern.net trata a rede; Ant.api ensina contratos, regras de negócio e serviços no servidor.

## Público e entrada

Iniciantes com noções de programação; HTTP introdutório integrado.

## Direção artística e sonora

Ilustração em corte transversal, fluxos animados e mapas de serviços. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Formiga é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Colônia Atlas.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**         | **Competência**                           | **Missão prática**                      |
|-------------------|-------------------------------------------|-----------------------------------------|
| 01 · Requests     | Cliente, servidor, HTTP, métodos e status | Interpretar pedidos e respostas         |
| 02 · Contracts    | Recursos, REST, JSON, contratos           | Definir rotas e representações          |
| 03 · Validation   | Esquemas, erros, paginação e filtros      | Rejeitar entrada inválida com feedback  |
| 04 · Storage      | Persistência, transações e idempotência   | Evitar pedidos duplicados               |
| 05 · Identity     | Autenticação, autorização e escopos       | Restringir acesso a recursos            |
| 06 · Architecture | Camadas, domínio, dependências            | Separar regra de negócio de transporte  |
| 07 · Performance  | Cache, limites e invalidação              | Reduzir chamadas sem servir dado errado |
| 08 · Async        | Filas, jobs, retries, dead letter         | Processar solicitações assíncronas      |
| 09 · Events       | Webhooks, assinatura e deduplicação       | Receber eventos confiáveis              |
| 10 · Alternatives | GraphQL, contratos e trade-offs           | Escolher interface por necessidade      |
| 11 · Resilience   | Timeouts, observabilidade e testes        | Diagnosticar falhas entre serviços      |
| 12 · Delivery     | Documentação, versionamento, integração   | Publicar contrato simulado              |

## Progressão

Ato I — reconhecer e interpretar; Ato II — aplicar e construir; Ato III — comparar e diagnosticar; Ato IV — integrar e defender. As dificuldades crescem pela complexidade do problema, não pela velocidade exigida.

# 03 Mecânicas e experiência do jogador

## Ciclo de jogo

| **Etapa**       | **Experiência**                                |
|-----------------|------------------------------------------------|
| 01 · Observar   | Receber contexto e identificar o problema.     |
| 02 · Prever     | Registrar hipótese ou resultado esperado.      |
| 03 · Construir  | Manipular o ambiente, parâmetros ou artefatos. |
| 04 · Testar     | Comparar resultado observado com critérios.    |
| 05 · Refletir   | Explicar erro, alternativa e limite.           |
| 06 · Transferir | Resolver situação nova com menor apoio.        |

## Missão demonstrativa — Pedido duplicado

Uma estação envia POST /pedidos com chave de idempotência X. O servidor registra o pedido, mas a resposta se perde; o cliente repete a chamada.

O jogador monta o contrato e compara o estado do estoque quando uma repetição cria novo pedido ou devolve o resultado já registrado.

Critério verificável: Com a mesma chave e o mesmo conteúdo, deve haver um único pedido efetivo; conflito de conteúdo com a mesma chave deve ser tratado explicitamente.

Transferência: Simular falha durante a gravação e reenvio concorrente, preservando consistência.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Desenhar uma API de biblioteca ou abastecimento, com contrato, testes de permissões, persistência simulada e recuperação de falhas.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

## MVP e evolução

Primeiro recorte: Requests, Contracts, Validation, Storage. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Usar ambientes simulados, nenhum segredo real; avaliar autorização no servidor, não só no cliente. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://developer.mozilla.org/en-US/docs/Web/HTTP
