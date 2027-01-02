> **Nota (02/01/2027):** entrou a missão extra "OpenTelemetry: o caminho da resposta" (convés 11, Avaliação), sobre rastros, métricas e custo por resposta. Ela não conta para o certificado nem tranca o caminho. O texto abaixo é a concepção original.

CONCEPÇÃO DE PRODUTO • VERSÃO 1.0 • DEZEMBRO DE 2026

Orca.ml

## Engenharia de IA, MLOps e LLMOps

From models to production.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Orca · Estação Pelágica                                  |
| Status                                       | No ar, completo desde 25/12/2026: 12 conveses, 36 missões e projeto final ([jogar](https://yucavalcante.com/orca-ml/)) |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

A estação Pelágica precisa colocar modelos em operação sem perder confiabilidade. Orca acompanha versões, monitora alertas e decide quando reverter ou retreinar.

Sepia.lab ensina fundamentos de modelos; Orca.ml concentra-se em entrega, avaliação contínua e operação responsável.

## Público e entrada

Base de ML e dados recomendada (Sepia.lab); laboratório conceitual antes de código.

## Direção artística e sonora

Ficção científica marítima, sistemas holográficos e diagramas de ciclo de vida. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Orca é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Estação Pelágica.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**        | **Competência**                             | **Missão prática**                           |
|------------------|---------------------------------------------|----------------------------------------------|
| 01 · Lifecycle   | Problema, baseline, contratos e riscos      | Definir objetivo e limites do modelo         |
| 02 · Data        | Versionamento, qualidade, leakage e splits  | Montar dados reproduzíveis                   |
| 03 · Experiments | Tracking, métricas e parâmetros             | Comparar experimentos                        |
| 04 · Registry    | Artefatos, registro e promoção              | Escolher versão com evidências               |
| 05 · Serving     | Batch, online, latência e throughput        | Selecionar forma de inferência               |
| 06 · Deploy      | Shadow, canary e rollback                   | Planejar implantação gradual                 |
| 07 · Monitor     | Drift, qualidade, atraso de rótulos         | Interpretar alertas sem concluir causalidade |
| 08 · Features    | Consistência treino/serving, feature stores | Detectar divergência de atributos            |
| 09 · Retrieval   | Embeddings, recuperação e RAG               | Avaliar evidência recuperada                 |
| 10 · Agents      | Ferramentas, permissões e controle humano   | Desenhar fluxo limitado e auditável          |
| 11 · Evaluate    | LLM evaluation, segurança e custo           | Comparar respostas e falhas                  |
| 12 · Operate     | Governança, incidentes e reprodutibilidade  | Operar serviço de IA responsável             |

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

## Missão demonstrativa — O modelo silencioso

Um classificador teve recall de 90% na validação. Na operação, a distribuição de uma variável muda e os rótulos chegam com atraso.

O jogador compara histogramas, volume, latência e métricas disponíveis, escolhe alerta e plano de investigação.

Critério verificável: Drift de entrada é um sinal, não prova de degradação. Não é possível confirmar recall atual sem rótulos representativos; investigar antes de retreinar ou reverter.

Transferência: Com rótulos atrasados e queda confirmada, propor critérios de rollback e reavaliação.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Desenhar serviço de detecção simulado com modelo registrado, pipeline, avaliação, monitoramento, fallback e plano de incidentes.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

## MVP e evolução

Primeiro recorte: Lifecycle, Data, Experiments, Registry. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Não enviar dados pessoais a serviços de IA; avaliar qualidade e custo separadamente; evitar autonomia sem limites. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://csed.acm.org/knowledge-areas/
