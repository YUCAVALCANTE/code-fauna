**Firefly.ino**

*Code the physical world.*

GAME DESIGN DOCUMENT • CONCEPÇÃO DE PRODUTO • DEZEMBRO DE 2026 • PROPOSTA

## 01 / Identidade e propósito

A floresta de Lúmen perde seus sensores e iluminação. Firefly guia a recuperação dos circuitos e dispositivos conectados.

| **Dimensão**      | **Definição**                                                            |
|-------------------|--------------------------------------------------------------------------|
| Mascote e arte    | Vagalume — Dioramas eletrônicos, neon orgânico; verde e amarelo luminoso |
| Público e entrada | Nenhum; hardware físico opcional.                                        |
| Categoria         | Formação principal, com progressão independente e trilhas sugeridas.     |
| Acesso            | Gratuito, PT/EN, com revisão espaçada e progresso local; conta opcional. |

## 02 / Experiência de aprendizagem

O ciclo de cada missão é observar → prever → experimentar → interpretar → transferir. O mascote orienta sem resolver a tarefa pelo aluno. A narrativa evolui em quatro atos: descoberta, construção de fundamentos, investigação de falhas e entrega autônoma. Cada ato encerra com um desafio que exige explicar o raciocínio.

As lições combinam conceitos curtos, exemplos resolvidos, exercícios de reconhecimento e laboratórios. A transferência usa uma situação inédita; pistas conceituais são permitidas, mas uma demonstração completa exige nova tentativa independente. XP sinaliza atividade, não substitui domínio. Sem cronômetro obrigatório nem perda punitiva de progresso.

## 03 / Laboratório e acessibilidade

Simulador de estados e circuitos didáticos de baixa tensão; emulação externa opcional após validação de licença. O laboratório deve ter controles de teclado, foco visível, alternativas textuais para gráficos e diagramas, contraste adequado, redução de movimento, feedback não dependente de cor e modo leve. O aluno pode reiniciar um experimento sem perder o restante da jornada.

**Jornada curricular**

*04 / Mundos, competências e progressão*

| **\#** | **Mundo**     | **Competência central**              |
|--------|---------------|--------------------------------------|
| 01     | Spark         | Tensão, corrente e resistência       |
| 02     | Circuit       | Protoboard e componentes             |
| 03     | First Light   | Arduino e sketch                     |
| 04     | Signals       | Entrada e saída digital              |
| 05     | Analog        | ADC e sinais analógicos              |
| 06     | Pulse         | PWM                                  |
| 07     | Logic         | C/C++ e controle                     |
| 08     | Time          | millis e temporização não bloqueante |
| 09     | Sensors       | Sensores ambientais                  |
| 10     | Motion        | Motores e drivers                    |
| 11     | Display       | LCD e OLED                           |
| 12     | Communication | UART, I2C e SPI                      |
| 13     | Storage       | Registro de dados                    |
| 14     | Robotics      | Controle e robótica                  |
| 15     | Connected     | ESP32, Wi-Fi e MQTT                  |
| 16     | Embedded      | Interrupções e estados               |
| 17     | Smart Devices | IoT, Edge e TinyML                   |
| 18     | Maker         | Projeto integrado                    |

A ordem é sugerida. O diagnóstico inicial pode direcionar o aluno aos fundamentos necessários, sem registrar domínio de atividades não avaliadas. Revisões espaçadas retomam erros conceituais e novas situações de transferência.

**Missões e evolução**

*05 / Avaliação, escopo e atualização*

## Missão demonstrativa

Acender um LED virtual com resistor adequado e saída digital; depois programar um semáforo sem bloqueio e verificar estados e intervalos.

Feedback: primeiro identificar a regra ou hipótese aplicada, depois apresentar evidências do resultado e sugerir uma tentativa alternativa. A aprovação exige atender aos critérios essenciais e explicar pelo menos uma limitação da solução.

## Projeto final e avaliação

Projetar um observatório ambiental simulado, com sensores, lógica, registro de dados, alarmes e documentação dos testes.

| **Nível**  | **Evidência de domínio**                                              |
|------------|-----------------------------------------------------------------------|
| Reconhecer | Identifica o conceito correto e distingue exemplos de contraexemplos. |
| Aplicar    | Resolve um problema guiado e verifica o resultado.                    |
| Transferir | Resolve situação inédita com critérios explícitos.                    |
| Avaliar    | Justifica escolhas, limitações, evidências e alternativas.            |

Certificado de conclusão condicionado às competências essenciais; não equivale a uma qualificação profissional regulamentada.

## MVP e riscos

Spark, Circuit, First Light, Signals e Time; placa Uno de referência e simulação visual. A expansão depende de validação pedagógica, testes de acessibilidade, desempenho e manutenção. Não incentivar rede elétrica, baterias perigosas ou montagem física sem orientação. Identificar limitações da simulação e diferenças entre placas.

## 06 / Continuous Knowledge Update (CKU)

Revisão obrigatória a cada dois meses, inclusive se não houver mudanças. Registrar fonte, data de consulta, versão/vigência, jurisdição quando aplicável, lições afetadas, proposta, revisor e decisão. Mudanças críticas de segurança, regulação ou dependências têm revisão extraordinária. Nenhuma alteração conceitual é publicada sem validação humana e testes PT/EN. A pesquisa gera relatório/PR, não publicação automática.

Fontes iniciais a acompanhar: https://docs.arduino.cc/; https://docs.wokwi.com/; https://docs.espressif.com/. Catálogo de partida; verificar a versão, autoridade, licença e disponibilidade antes de incorporar conteúdo.

Indicadores: conclusão, transferência, erros recorrentes, acessibilidade, desempenho em dispositivos modestos e dias desde a última revisão. Nomes, arte, mecânicas e escopo são propostas, sem validação de marca ou compromisso de lançamento.
