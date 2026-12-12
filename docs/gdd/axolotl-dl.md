**Axolotl.dl**

*Build networks. Understand learning.*

GAME DESIGN DOCUMENT • CONCEPÇÃO DE PRODUTO • DEZEMBRO DE 2026 • PROPOSTA

## 01 / Identidade e propósito

No laboratório Synapse, Axolotl restaura uma rede de módulos adaptativos. Cada missão revela como pesos, ativações e gradientes transformam sinais em representações.

| **Dimensão**      | **Definição**                                                                                   |
|-------------------|-------------------------------------------------------------------------------------------------|
| Mascote e arte    | Axolote — Redes luminosas, aquário neural e arte generativa; violeta e ciano                    |
| Público e entrada | Python e fundamentos de ML, álgebra linear e derivadas recomendados; ponte didática disponível. |
| Categoria         | Formação principal, com progressão independente e trilhas sugeridas.                            |
| Acesso            | Gratuito, PT/EN, com revisão espaçada e progresso local; conta opcional.                        |

## 02 / Experiência de aprendizagem

O ciclo de cada missão é observar → prever → experimentar → interpretar → transferir. O mascote orienta sem resolver a tarefa pelo aluno. A narrativa evolui em quatro atos: descoberta, construção de fundamentos, investigação de falhas e entrega autônoma. Cada ato encerra com um desafio que exige explicar o raciocínio.

As lições combinam conceitos curtos, exemplos resolvidos, exercícios de reconhecimento e laboratórios. A transferência usa uma situação inédita; pistas conceituais são permitidas, mas uma demonstração completa exige nova tentativa independente. XP sinaliza atividade, não substitui domínio. Sem cronômetro obrigatório nem perda punitiva de progresso.

## 03 / Laboratório e acessibilidade

TensorFlow.js para redes pequenas e visualizações; notebooks Python com PyTorch/Keras para experimentos avançados. O laboratório deve ter controles de teclado, foco visível, alternativas textuais para gráficos e diagramas, contraste adequado, redução de movimento, feedback não dependente de cor e modo leve. O aluno pode reiniciar um experimento sem perder o restante da jornada.

**Jornada curricular**

*04 / Mundos, competências e progressão*

| **\#** | **Mundo**    | **Competência central**                           |
|--------|--------------|---------------------------------------------------|
| 01     | Tensors      | Tensores, formas e operações                      |
| 02     | Neuron       | Perceptron e ativações                            |
| 03     | Forward      | Propagação e funções de perda                     |
| 04     | Gradient     | Derivadas e gradientes                            |
| 05     | Backprop     | Regra da cadeia e backpropagation                 |
| 06     | Optimize     | SGD, Adam e learning rate                         |
| 07     | Dense        | MLPs e aproximação                                |
| 08     | Generalize   | Regularização, dropout e early stopping           |
| 09     | Convolution  | CNN e filtros                                     |
| 10     | Vision       | Classificação de imagens e transferência          |
| 11     | Sequence     | RNN, LSTM e sequências                            |
| 12     | Embeddings   | Representações vetoriais                          |
| 13     | Attention    | Atenção e máscaras                                |
| 14     | Transformers | Arquitetura e tokenização                         |
| 15     | Generative   | Autoencoders e noções de difusão                  |
| 16     | Evaluate     | Avaliação, vieses e ablação                       |
| 17     | Efficient    | Quantização, inferência e orçamento computacional |
| 18     | Project      | Projeto final documentado                         |

A ordem é sugerida. O diagnóstico inicial pode direcionar o aluno aos fundamentos necessários, sem registrar domínio de atividades não avaliadas. Revisões espaçadas retomam erros conceituais e novas situações de transferência.

**Missões e evolução**

*05 / Avaliação, escopo e atualização*

## Missão demonstrativa

Treinar uma pequena rede em dados bidimensionais, variar camadas e taxa de aprendizado, observar curvas de treino/validação e diagnosticar overfitting.

Feedback: primeiro identificar a regra ou hipótese aplicada, depois apresentar evidências do resultado e sugerir uma tentativa alternativa. A aprovação exige atender aos critérios essenciais e explicar pelo menos uma limitação da solução.

## Projeto final e avaliação

Comparar uma rede simples com outra arquitetura adequada a um conjunto licenciado, documentando baseline, curvas, resultados em teste, custo e limites.

| **Nível**  | **Evidência de domínio**                                              |
|------------|-----------------------------------------------------------------------|
| Reconhecer | Identifica o conceito correto e distingue exemplos de contraexemplos. |
| Aplicar    | Resolve um problema guiado e verifica o resultado.                    |
| Transferir | Resolve situação inédita com critérios explícitos.                    |
| Avaliar    | Justifica escolhas, limitações, evidências e alternativas.            |

Certificado de conclusão condicionado às competências essenciais; não equivale a uma qualificação profissional regulamentada.

## MVP e riscos

Tensors, Neuron, Forward, Gradient e Dense; laboratório de rede pequena sem GPU obrigatória. A expansão depende de validação pedagógica, testes de acessibilidade, desempenho e manutenção. Não prometer treinar LLMs grandes no navegador. Respeitar orçamento de memória, tempo, energia, acessibilidade e licenças dos dados.

## 06 / Continuous Knowledge Update (CKU)

Revisão obrigatória a cada dois meses, inclusive se não houver mudanças. Registrar fonte, data de consulta, versão/vigência, jurisdição quando aplicável, lições afetadas, proposta, revisor e decisão. Mudanças críticas de segurança, regulação ou dependências têm revisão extraordinária. Nenhuma alteração conceitual é publicada sem validação humana e testes PT/EN. A pesquisa gera relatório/PR, não publicação automática.

Fontes iniciais a acompanhar: https://www.tensorflow.org/js; https://pytorch.org/tutorials/; https://www.tensorflow.org/resources/learn-ml. Catálogo de partida; verificar a versão, autoridade, licença e disponibilidade antes de incorporar conteúdo.

Indicadores: conclusão, transferência, erros recorrentes, acessibilidade, desempenho em dispositivos modestos e dias desde a última revisão. Nomes, arte, mecânicas e escopo são propostas, sem validação de marca ou compromisso de lançamento.
