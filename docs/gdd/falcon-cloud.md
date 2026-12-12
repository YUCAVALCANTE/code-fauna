CONCEPÇÃO DE PRODUTO • VERSÃO 1.0 • DEZEMBRO DE 2026

Falcon.cloud

## Cloud computing e sistemas distribuídos

Think beyond one machine.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Falcão · Arquipélago Cirrus                              |
| Status                                       | Conceitual — não implementado                            |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

Cirrus precisa distribuir serviços entre ilhas com falhas, latência e orçamento. Falcon ajuda a construir sistemas que continuam úteis mesmo quando uma parte deixa de funcionar.

Raven.sh ensina operação e automação; Tern.net ensina transporte; Falcon.cloud aprofunda arquitetura distribuída e custo.

## Público e entrada

Noções de redes e sistemas recomendadas; simulações sem contas cloud.

## Direção artística e sonora

Ilhas flutuantes, arquitetura futurista e diagramas de dependências. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Falcão é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Arquipélago Cirrus.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**        | **Competência**                                   | **Missão prática**                 |
|------------------|---------------------------------------------------|------------------------------------|
| 01 · Cloud       | IaaS, PaaS, SaaS e responsabilidade compartilhada | Selecionar modelo de serviço       |
| 02 · Compute     | VMs, containers e serverless                      | Alocar capacidade para cargas      |
| 03 · Storage     | Objetos, blocos, arquivos e durabilidade          | Escolher armazenamento por acesso  |
| 04 · Network     | Regiões, zonas, redes e identidade                | Desenhar topologia segura          |
| 05 · Scale       | Balanceamento, autoscaling e filas                | Atender picos de demanda           |
| 06 · Distributed | Replicação, partição, consistência                | Simular falhas de comunicação      |
| 07 · Reliability | SLO, redundância e degradação                     | Priorizar recuperação de serviço   |
| 08 · Recovery    | Backup, RTO, RPO e testes de restauração          | Restaurar dados sob restrições     |
| 09 · Observe     | Logs, métricas, traces e alertas                  | Diagnosticar incidente             |
| 10 · FinOps      | Custos, utilização e orçamento                    | Comparar arquiteturas equivalentes |
| 11 · Security    | Privilégio mínimo e segredos                      | Corrigir permissões excessivas     |
| 12 · Architect   | Trade-offs e documentação                         | Defender arquitetura distribuída   |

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

## Missão demonstrativa — A ilha indisponível

Uma aplicação tem duas instâncias em uma única zona. A zona inteira fica indisponível.

O jogador distribui instâncias entre zonas, simula falhas e verifica se banco, rede e balanceador também são dependências resilientes.

Critério verificável: Duas instâncias na mesma zona não toleram a perda dessa zona. Distribuição ajuda apenas se os demais componentes suportarem a falha.

Transferência: Introduzir limite de orçamento e comparar disponibilidade, RTO e custo.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Projetar arquitetura de serviço educacional com SLO, diagrama, orçamento hipotético, teste de recuperação e justificativas.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

## MVP e evolução

Primeiro recorte: Cloud, Compute, Storage, Network. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Sem criar recursos pagos ou usar credenciais reais; valores de preço fictícios e parametrizados. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://csed.acm.org/knowledge-areas/
