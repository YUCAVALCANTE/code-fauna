CONCEPÇÃO DE PRODUTO • VERSÃO 1.0 • DEZEMBRO DE 2026

Bison.sys

## Arquitetura de computadores e sistemas digitais

Understand the machine.

| **Categoria**                                | **Identidade**                                           |
|----------------------------------------------|----------------------------------------------------------|
| Core Learning Games — formação computacional | Bisão · Oficina Sílex                                    |
| Status                                       | Conceitual — não implementado                            |
| Idiomas                                      | Português e inglês; tradução com revisão de terminologia |
| Acesso                                       | Gratuito; estudo autônomo; nenhuma trilha obrigatória    |

# 01 Visão e posicionamento

A oficina Sílex guarda uma máquina desmontada. Bison ajuda o jogador a reconstruí-la desde sinais binários até uma CPU didática capaz de executar instruções.

Raven.sh ensina sistemas operacionais; Bison.sys mostra as abstrações de hardware que sustentam a execução.

## Público e entrada

Aritmética básica; nenhuma experiência de hardware obrigatória.

## Direção artística e sonora

Pixel Art 16-bit, diagramas de circuitos e peças encaixáveis. Sons discretos de confirmação e ambiente, sempre opcionais. A interface mantém contraste, hierarquia e densidade adequados ao estudo; a animação ilustra estados, não substitui informação.

## Personagens e narrativa

Bisão é o guia principal, não o resolvedor do desafio. Um personagem aprendiz apresenta hipóteses incompletas; um mentor de campo questiona resultados. A narrativa avança de reconhecimento do ambiente a missões de aplicação, depois a incidentes e, finalmente, a uma entrega autônoma em Oficina Sílex.

## Promessa educacional

Ao concluir, o estudante deve explicar o método, aplicá-lo em situação nova e justificar limites. A competência não depende da memorização de uma interface ou de pontos acumulados.

# 02 Currículo

Sequência proposta de mundos; cada mundo inclui introdução, prática guiada, desafio independente, feedback e transferência. O diagnóstico inicial pode recomendar pontos de entrada, sem bloquear o estudo.

| **Mundo**         | **Competência**                            | **Missão prática**                  |
|-------------------|--------------------------------------------|-------------------------------------|
| 01 · Bits         | Binário, hexadecimal e representação       | Codificar números e caracteres      |
| 02 · Logic        | Portas, tabelas verdade e álgebra booleana | Montar circuitos combinacionais     |
| 03 · Arithmetic   | Somadores, complemento de dois e overflow  | Construir somador de largura fixa   |
| 04 · Memory       | Latches, flip-flops e registradores        | Armazenar estado                    |
| 05 · ALU          | Operações aritméticas e lógicas            | Selecionar função de uma ALU        |
| 06 · Instructions | ISA, opcodes e operandos                   | Interpretar instruções didáticas    |
| 07 · CPU          | Busca, decodificação e execução            | Simular ciclos de instrução         |
| 08 · Assembly     | Registradores, saltos e pilha              | Escrever programa simbólico         |
| 09 · Hierarchy    | RAM, cache e localidade                    | Comparar padrões de acesso          |
| 10 · IO           | Barramentos, interrupções e periféricos    | Coordenar entrada e saída           |
| 11 · Parallel     | Pipeline, hazards e núcleos                | Analisar dependências e desempenho  |
| 12 · Machine      | Integração, limites e eficiência           | Executar programa na CPU construída |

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

## Missão demonstrativa — O contador que voltou a zero

Um registrador sem sinal de quatro bits contém 1111. A instrução adiciona 0001, mantendo quatro bits.

O jogador percorre a soma, observa carry e diferencia o resultado armazenado de sua interpretação matemática.

Critério verificável: O resultado armazenado é 0000 com carry de saída 1; 15+1=16 não cabe em quatro bits sem sinal.

Transferência: Comparar overflow com sinal no caso 0111+0001 em complemento de dois.

## Interface e feedback

Tela de missão com contexto, área de trabalho, indicadores e diário de evidências. O painel distingue entrada, ação, resultado e explicação. Pistas em três níveis: pergunta orientadora, exemplo parcial e demonstração comentada. A solução completa não conta como domínio independente.

## Progressão e recompensas

Selos por competência demonstrada, coleção cosmética do universo e histórico de estudos opcional. XP sinaliza atividade, não aprendizagem. Não há punição por ausência, ranking obrigatório ou cronômetro. Revisão espaçada retorna aos erros conceituais.

# 04 Avaliação, entrega e evolução

## Projeto final

Construir CPU didática com ALU, registradores, memória e conjunto de instruções, executar programa e explicar limitações.

| **Dimensão**  | **Peso** | **Evidência**                        |
|---------------|----------|--------------------------------------|
| Compreensão   | 20%      | Explica conceitos e pré-condições.   |
| Aplicação     | 30%      | Resolve tarefa e valida resultado.   |
| Transferência | 30%      | Adapta método a problema não visto.  |
| Justificativa | 20%      | Comunica limites, escolhas e riscos. |

Proposta de domínio: 80% ou mais na rubrica, com todos os critérios essenciais atendidos; erros críticos não podem ser compensados por XP ou outros acertos. Permitir refazer e exportar evidências de conclusão. Certificado de curso livre, sem equivalência acadêmica automática.

## MVP e evolução

Primeiro recorte: Bits, Logic, Arithmetic, Memory. Incluir diagnóstico, um desafio de transferência, feedback em PT/EN, revisão, acessibilidade e teste com iniciantes. Expandir em lotes após validação dos critérios e revisão do conteúdo por especialista.

## Acessibilidade e qualidade

Navegação por teclado e foco visível; texto ampliável, contraste verificável, alternativas textuais para gráficos e mapas, movimento reduzido, feedback que não depende apenas de cor ou som. Testes com usuários e tecnologias assistivas são necessários antes de declarar conformidade.

## Riscos e limites

Deixar explícito que a CPU é um modelo simplificado; não confundir frequência com desempenho. Licenças e direitos de dados, arte e bibliotecas devem ser verificados; seguir política vigente da Code Fauna. O nome e os elementos visuais ainda requerem aprovação e pesquisa de marca.

## Indicadores e validação

Acompanhar conclusão, transferência, erros por conceito, utilização de pistas, abandono e acessibilidade. Métricas agregadas e consentimento conforme política vigente; não coletar conteúdo sensível. Piloto deve verificar se o estudante consegue aplicar o conceito fora do jogo.

## Referências de desenho curricular

https://csed.acm.org/knowledge-areas/
