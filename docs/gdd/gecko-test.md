CONCEPÇÃO DE PRODUTO • VERSÃO 1.0 • DEZEMBRO DE 2026

Gecko.test

## Engenharia de qualidade e testes de software

Find it. Fix it. Prove it.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Lagartixa · Instituto Prisma                             |
| Status                                       | No ar, completo desde 25/12/2026: 12 mundos, 24 missões e projeto final ([jogar](https://yucavalcante.com/gecko-test/)) |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

Produtos chegam ao Instituto Prisma com sintomas imprecisos. Gecko investiga a causa, reproduz a falha e demonstra se a correção é suficiente.

Hermit.rs trabalha confiabilidade da linguagem; Gecko.test aprofunda qualidade, desenho de testes e evidências de regressão.

## Público e entrada

Noções elementares de funções e regras de negócio; casos visuais antes da automação.

## Direção artística e sonora

Laboratório de inspeção em ilustração editorial, carimbos e fichas de evidências. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Lagartixa é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Instituto Prisma.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**          | **Competência**                           | **Missão prática**                     |
|--------------------|-------------------------------------------|----------------------------------------|
| 01 · Observe       | Qualidade, defeito, erro e falha          | Reproduzir um incidente                |
| 02 · Specification | Critérios de aceitação e oráculos         | Transformar requisitos em casos        |
| 03 · Boundaries    | Classes de equivalência e valores-limite  | Escolher entradas representativas      |
| 04 · Unit          | Testes unitários e isolamento             | Validar função com casos contrastantes |
| 05 · Doubles       | Mocks, stubs e fakes                      | Simular dependências com limites       |
| 06 · Integration   | Contratos, integração e dados de teste    | Validar fronteiras de componentes      |
| 07 · Journey       | Testes end-to-end e acessibilidade        | Testar uma jornada completa            |
| 08 · Design        | TDD, BDD e refatoração                    | Evoluir uma regra a partir do teste    |
| 09 · Regression    | Cobertura, mutação e regressão            | Detectar alteração silenciosa          |
| 10 · Performance   | Carga, latência e critérios de serviço    | Comparar resultados sob carga          |
| 11 · Reliability   | Flakiness, falhas intermitentes e triagem | Isolar condições de execução           |
| 12 · Release       | Estratégia de qualidade e risco           | Decidir prontidão com evidências       |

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

## Missão demonstrativa — O desconto que escapou

Uma loja concede 10% para compras a partir de R\$ 100,00. Uma implementação incorreta usa valor maior que 100.

O jogador escolhe entradas, registra esperado e observado e demonstra a falha antes de alterar a regra.

Critério verificável: R\$ 99,99 não recebe desconto; R\$ 100,00 e R\$ 100,01 recebem. O caso exato revela o erro de fronteira.

Transferência: Criar casos para valores inválidos e uma regra de arredondamento explicitada.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Entregar plano de testes para um serviço fictício, reproduções, evidências de correção e riscos residuais.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

## MVP e evolução

Primeiro recorte: Observe, Specification, Boundaries, Unit. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Não equiparar cobertura a qualidade; não premiar quantidade de casos redundantes. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://csed.acm.org/knowledge-areas/
