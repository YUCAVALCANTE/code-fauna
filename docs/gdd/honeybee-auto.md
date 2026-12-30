> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, 36 missões, a Bancada livre e o projeto final em três operações da Cooperativa Melia. Em 30/12/2026 a arte foi refeita seguindo este GDD: prancha técnica da colmeia, com hexágonos, fluxogramas, âmbar e grafite (decisão 0051). O texto abaixo é o conceito original.

**Honeybee.auto**

*Work smarter, together.*

GAME DESIGN DOCUMENT • CONCEPÇÃO DE PRODUTO • DEZEMBRO DE 2026 • PROPOSTA

## 01 / Identidade e propósito

A colmeia Melia perde tempo com tarefas repetitivas. Honeybee orienta o redesenho de processos antes de automatizar as atividades.

| **Dimensão**      | **Definição**                                                            |
|-------------------|--------------------------------------------------------------------------|
| Mascote e arte    | Abelha — Colmeia hexagonal, fluxogramas; âmbar e grafite                 |
| Público e entrada | Nenhum; lógica básica ajuda.                                             |
| Categoria         | Experiência profissional especial, fora das trilhas obrigatórias.        |
| Acesso            | Gratuito, PT/EN, com revisão espaçada e progresso local; conta opcional. |

## 02 / Experiência de aprendizagem

O ciclo de cada missão é observar → prever → experimentar → interpretar → transferir. O mascote orienta sem resolver a tarefa pelo aluno. A narrativa evolui em quatro atos: descoberta, construção de fundamentos, investigação de falhas e entrega autônoma. Cada ato encerra com um desafio que exige explicar o raciocínio.

As lições combinam conceitos curtos, exemplos resolvidos, exercícios de reconhecimento e laboratórios. A transferência usa uma situação inédita; pistas conceituais são permitidas, mas uma demonstração completa exige nova tentativa independente. XP sinaliza atividade, não substitui domínio. Sem cronômetro obrigatório nem perda punitiva de progresso.

## 03 / Laboratório e acessibilidade

Motor de fluxos simulado, com eventos fictícios, filas e erros determinísticos. O laboratório deve ter controles de teclado, foco visível, alternativas textuais para gráficos e diagramas, contraste adequado, redução de movimento, feedback não dependente de cor e modo leve. O aluno pode reiniciar um experimento sem perder o restante da jornada.

**Jornada curricular**

*04 / Mundos, competências e progressão*

| **\#** | **Mundo**  | **Competência central**          |
|--------|------------|----------------------------------|
| 01     | Process    | Mapear e simplificar processos   |
| 02     | Trigger    | Eventos e gatilhos               |
| 03     | Actions    | Ações e parâmetros               |
| 04     | Conditions | Regras e ramificações            |
| 05     | Transform  | Mapeamento de dados              |
| 06     | Connect    | APIs e webhooks                  |
| 07     | Retry      | Falhas, repetição e idempotência |
| 08     | RPA        | Automação de interface e limites |
| 09     | LowCode    | Comparar plataformas             |
| 10     | Agents     | IA com aprovação humana          |
| 11     | Measure    | ROI, tempo e qualidade           |
| 12     | Control    | Permissões, logs e manutenção    |

A ordem é sugerida. O diagnóstico inicial pode direcionar o aluno aos fundamentos necessários, sem registrar domínio de atividades não avaliadas. Revisões espaçadas retomam erros conceituais e novas situações de transferência.

**Missões e evolução**

*05 / Avaliação, escopo e atualização*

## Missão demonstrativa

Automatizar consolidação de planilhas semanais com validação, tratamento de linhas duplicadas, alerta de falhas e cálculo de horas poupadas.

Feedback: primeiro identificar a regra ou hipótese aplicada, depois apresentar evidências do resultado e sugerir uma tentativa alternativa. A aprovação exige atender aos critérios essenciais e explicar pelo menos uma limitação da solução.

## Projeto final e avaliação

Entregar um fluxo de automação para uma operação fictícia, com mapa antes/depois, testes, controles e análise de benefício.

| **Nível**  | **Evidência de domínio**                                              |
|------------|-----------------------------------------------------------------------|
| Reconhecer | Identifica o conceito correto e distingue exemplos de contraexemplos. |
| Aplicar    | Resolve um problema guiado e verifica o resultado.                    |
| Transferir | Resolve situação inédita com critérios explícitos.                    |
| Avaliar    | Justifica escolhas, limitações, evidências e alternativas.            |

Certificado de conclusão condicionado às competências essenciais; não equivale a uma qualificação profissional regulamentada.

## MVP e riscos

Process, Trigger, Conditions e Retry, com editor de nós acessível. A expansão depende de validação pedagógica, testes de acessibilidade, desempenho e manutenção. Simulações não devem enviar mensagens, alterar contas ou conectar serviços reais sem autorização.

## 06 / Continuous Knowledge Update (CKU)

Revisão obrigatória a cada dois meses, inclusive se não houver mudanças. Registrar fonte, data de consulta, versão/vigência, jurisdição quando aplicável, lições afetadas, proposta, revisor e decisão. Mudanças críticas de segurança, regulação ou dependências têm revisão extraordinária. Nenhuma alteração conceitual é publicada sem validação humana e testes PT/EN. A pesquisa gera relatório/PR, não publicação automática.

Fontes iniciais a acompanhar: https://learn.microsoft.com/power-automate/; https://docs.n8n.io/; https://www.make.com/en/help. Catálogo de partida; verificar a versão, autoridade, licença e disponibilidade antes de incorporar conteúdo.

Indicadores: conclusão, transferência, erros recorrentes, acessibilidade, desempenho em dispositivos modestos e dias desde a última revisão. Nomes, arte, mecânicas e escopo são propostas, sem validação de marca ou compromisso de lançamento.
