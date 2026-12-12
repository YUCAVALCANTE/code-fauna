**Raccoon.ml**

*Learn patterns. Test predictions.*

GAME DESIGN DOCUMENT • CONCEPÇÃO DE PRODUTO • DEZEMBRO DE 2026 • PROPOSTA

## 01 / Identidade e propósito

A estação Mosaic reúne registros ambientais e operacionais. Raccoon investiga quais padrões são úteis para prever resultados e quais surgem por acaso.

| **Dimensão**      | **Definição**                                                                                 |
|-------------------|-----------------------------------------------------------------------------------------------|
| Mascote e arte    | Guaxinim — Laboratório de classificação, colagem científica e visualização; índigo e âmbar    |
| Público e entrada | Python básico, estatística descritiva e álgebra elementar recomendados; diagnóstico opcional. |
| Categoria         | Formação principal, com progressão independente e trilhas sugeridas.                          |
| Acesso            | Gratuito, PT/EN, com revisão espaçada e progresso local; conta opcional.                      |

## 02 / Experiência de aprendizagem

O ciclo de cada missão é observar → prever → experimentar → interpretar → transferir. O mascote orienta sem resolver a tarefa pelo aluno. A narrativa evolui em quatro atos: descoberta, construção de fundamentos, investigação de falhas e entrega autônoma. Cada ato encerra com um desafio que exige explicar o raciocínio.

As lições combinam conceitos curtos, exemplos resolvidos, exercícios de reconhecimento e laboratórios. A transferência usa uma situação inédita; pistas conceituais são permitidas, mas uma demonstração completa exige nova tentativa independente. XP sinaliza atividade, não substitui domínio. Sem cronômetro obrigatório nem perda punitiva de progresso.

## 03 / Laboratório e acessibilidade

Python via Pyodide e scikit-learn em worker; dados pequenos, notebooks opcionais para experimentos maiores. O laboratório deve ter controles de teclado, foco visível, alternativas textuais para gráficos e diagramas, contraste adequado, redução de movimento, feedback não dependente de cor e modo leve. O aluno pode reiniciar um experimento sem perder o restante da jornada.

**Jornada curricular**

*04 / Mundos, competências e progressão*

| **\#** | **Mundo**      | **Competência central**                 |
|--------|----------------|-----------------------------------------|
| 01     | Problem        | Formulação do problema e baseline       |
| 02     | Data           | Dados, rótulos, qualidade e divisão     |
| 03     | Features       | Transformação e encoding                |
| 04     | Regression     | Regressão linear e regularização        |
| 05     | Classification | Logística, kNN e fronteiras             |
| 06     | Trees          | Árvores e ensembles                     |
| 07     | Margins        | SVM e kernels                           |
| 08     | Bayes          | Naive Bayes e pressupostos              |
| 09     | Clusters       | K-means e clustering hierárquico        |
| 10     | Dimensions     | PCA e escalonamento                     |
| 11     | Metrics        | MAE, RMSE, precisão, recall e AUC       |
| 12     | Validation     | Validação cruzada e seleção             |
| 13     | Tuning         | Hiperparâmetros e pipelines             |
| 14     | Imbalance      | Classes raras, limiares e custos        |
| 15     | Explain        | Interpretabilidade, equidade e limites  |
| 16     | Forecast       | Validação temporal e previsão           |
| 17     | Robustness     | Generalização e mudança de distribuição |
| 18     | Challenge      | Projeto final reproduzível              |

A ordem é sugerida. O diagnóstico inicial pode direcionar o aluno aos fundamentos necessários, sem registrar domínio de atividades não avaliadas. Revisões espaçadas retomam erros conceituais e novas situações de transferência.

**Missões e evolução**

*05 / Avaliação, escopo e atualização*

## Missão demonstrativa

Prever uma classe rara: treinar baseline e árvore, escolher limiar com dados de validação e justificar a métrica. Avaliar uma única vez no teste reservado.

Feedback: primeiro identificar a regra ou hipótese aplicada, depois apresentar evidências do resultado e sugerir uma tentativa alternativa. A aprovação exige atender aos critérios essenciais e explicar pelo menos uma limitação da solução.

## Projeto final e avaliação

Construir pipeline de ML clássico com dataset público licenciado, baseline, pré-processamento sem vazamento, comparação de modelos, métricas e relatório de limitações.

| **Nível**  | **Evidência de domínio**                                              |
|------------|-----------------------------------------------------------------------|
| Reconhecer | Identifica o conceito correto e distingue exemplos de contraexemplos. |
| Aplicar    | Resolve um problema guiado e verifica o resultado.                    |
| Transferir | Resolve situação inédita com critérios explícitos.                    |
| Avaliar    | Justifica escolhas, limitações, evidências e alternativas.            |

Certificado de conclusão condicionado às competências essenciais; não equivale a uma qualificação profissional regulamentada.

## MVP e riscos

Problem, Data, Regression, Trees e Metrics; um laboratório de modelos em Python com limite de tempo e memória. A expansão depende de validação pedagógica, testes de acessibilidade, desempenho e manutenção. Não confundir ajuste com generalização; manter dados de teste reservados, splits apropriados e transformações dentro do pipeline.

## 06 / Continuous Knowledge Update (CKU)

Revisão obrigatória a cada dois meses, inclusive se não houver mudanças. Registrar fonte, data de consulta, versão/vigência, jurisdição quando aplicável, lições afetadas, proposta, revisor e decisão. Mudanças críticas de segurança, regulação ou dependências têm revisão extraordinária. Nenhuma alteração conceitual é publicada sem validação humana e testes PT/EN. A pesquisa gera relatório/PR, não publicação automática.

Fontes iniciais a acompanhar: https://scikit-learn.org/stable/; https://developers.google.com/machine-learning/crash-course; https://pyodide.org/en/stable/. Catálogo de partida; verificar a versão, autoridade, licença e disponibilidade antes de incorporar conteúdo.

Indicadores: conclusão, transferência, erros recorrentes, acessibilidade, desempenho em dispositivos modestos e dias desde a última revisão. Nomes, arte, mecânicas e escopo são propostas, sem validação de marca ou compromisso de lançamento.
