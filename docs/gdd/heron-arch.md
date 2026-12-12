**Heron.arch**

*Design systems that last.*

GAME DESIGN DOCUMENT • CONCEPÇÃO DE PRODUTO • DEZEMBRO DE 2026 • PROPOSTA

## 01 / Identidade e propósito

A cidade de Atrium cresce e seus sistemas começam a falhar. Heron orienta a reconstrução dos serviços, confrontando escolhas arquiteturais e seus custos.

| **Dimensão**      | **Definição**                                                            |
|-------------------|--------------------------------------------------------------------------|
| Mascote e arte    | Garça — Blueprint, arquitetura modular; azul-petróleo e marfim           |
| Público e entrada | Lógica e noções de desenvolvimento recomendadas.                         |
| Categoria         | Formação principal, com progressão independente e trilhas sugeridas.     |
| Acesso            | Gratuito, PT/EN, com revisão espaçada e progresso local; conta opcional. |

## 02 / Experiência de aprendizagem

O ciclo de cada missão é observar → prever → experimentar → interpretar → transferir. O mascote orienta sem resolver a tarefa pelo aluno. A narrativa evolui em quatro atos: descoberta, construção de fundamentos, investigação de falhas e entrega autônoma. Cada ato encerra com um desafio que exige explicar o raciocínio.

As lições combinam conceitos curtos, exemplos resolvidos, exercícios de reconhecimento e laboratórios. A transferência usa uma situação inédita; pistas conceituais são permitidas, mas uma demonstração completa exige nova tentativa independente. XP sinaliza atividade, não substitui domínio. Sem cronômetro obrigatório nem perda punitiva de progresso.

## 03 / Laboratório e acessibilidade

Simulador determinístico de serviços, dependências e falhas. O laboratório deve ter controles de teclado, foco visível, alternativas textuais para gráficos e diagramas, contraste adequado, redução de movimento, feedback não dependente de cor e modo leve. O aluno pode reiniciar um experimento sem perder o restante da jornada.

**Jornada curricular**

*04 / Mundos, competências e progressão*

| **\#** | **Mundo**  | **Competência central**             |
|--------|------------|-------------------------------------|
| 01     | Brief      | Requisitos e atributos de qualidade |
| 02     | Boundaries | Coesão, acoplamento e modularidade  |
| 03     | Principles | SOLID e responsabilidades           |
| 04     | Patterns   | Padrões e trade-offs                |
| 05     | Layers     | Arquitetura em camadas e hexagonal  |
| 06     | Domain     | DDD e contextos delimitados         |
| 07     | Data       | Persistência e contratos            |
| 08     | Services   | Monólitos e microsserviços          |
| 09     | Scale      | Disponibilidade, filas e cache      |
| 10     | Decisions  | ADRs e dívida técnica               |
| 11     | Resilience | Falhas, observabilidade e segurança |
| 12     | Review     | Evolução arquitetural               |

A ordem é sugerida. O diagnóstico inicial pode direcionar o aluno aos fundamentos necessários, sem registrar domínio de atividades não avaliadas. Revisões espaçadas retomam erros conceituais e novas situações de transferência.

**Missões e evolução**

*05 / Avaliação, escopo e atualização*

## Missão demonstrativa

Reorganizar um sistema de reservas com dependências cíclicas. Comparar uma solução modular com serviços separados, simular falha e justificar a opção em um ADR.

Feedback: primeiro identificar a regra ou hipótese aplicada, depois apresentar evidências do resultado e sugerir uma tentativa alternativa. A aprovação exige atender aos critérios essenciais e explicar pelo menos uma limitação da solução.

## Projeto final e avaliação

Projetar a arquitetura de um sistema de inscrições, com diagrama, requisitos, ADRs e testes de cenários de falha.

| **Nível**  | **Evidência de domínio**                                              |
|------------|-----------------------------------------------------------------------|
| Reconhecer | Identifica o conceito correto e distingue exemplos de contraexemplos. |
| Aplicar    | Resolve um problema guiado e verifica o resultado.                    |
| Transferir | Resolve situação inédita com critérios explícitos.                    |
| Avaliar    | Justifica escolhas, limitações, evidências e alternativas.            |

Certificado de conclusão condicionado às competências essenciais; não equivale a uma qualificação profissional regulamentada.

## MVP e riscos

Brief, Boundaries, Layers e Decisions, com um simulador de dependências. A expansão depende de validação pedagógica, testes de acessibilidade, desempenho e manutenção. Não premiar microsserviços por padrão: a avaliação considera contexto, custo, complexidade e manutenção.

## 06 / Continuous Knowledge Update (CKU)

Revisão obrigatória a cada dois meses, inclusive se não houver mudanças. Registrar fonte, data de consulta, versão/vigência, jurisdição quando aplicável, lições afetadas, proposta, revisor e decisão. Mudanças críticas de segurança, regulação ou dependências têm revisão extraordinária. Nenhuma alteração conceitual é publicada sem validação humana e testes PT/EN. A pesquisa gera relatório/PR, não publicação automática.

Fontes iniciais a acompanhar: https://www.sei.cmu.edu/; https://www.iso.org/; https://martinfowler.com/. Catálogo de partida; verificar a versão, autoridade, licença e disponibilidade antes de incorporar conteúdo.

Indicadores: conclusão, transferência, erros recorrentes, acessibilidade, desempenho em dispositivos modestos e dias desde a última revisão. Nomes, arte, mecânicas e escopo são propostas, sem validação de marca ou compromisso de lançamento.
