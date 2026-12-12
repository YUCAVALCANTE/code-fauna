CODE FAUNA / PROPOSTA DE UNIVERSO EDUCACIONAL

Hermit.rs

Build. Borrow. Master.

Game Design Document • Visão conceitual, artística e pedagógica

<img src="img/hermit-rs/media/image1.png" style="width:6.53543in;height:3.39843in" />

Figura 1. Estudo visual esquemático original da estação Nacre e do mascote Hermit. Não representa arte final.

**Aprender Rust é reconstruir um mundo em que cada recurso tem um responsável, cada decisão tem consequências e cada sistema precisa funcionar de forma confiável.**

Projeto de Yury Cavalcante \| Versão conceitual 1.0 \| Dezembro de 2026

Documento de direção criativa. Todas as mecânicas, personagens e metas são propostas a validar, não funcionalidades implementadas.

**00 / ORIENTAÇÃO**

# Como ler este documento

Este GDD define o que Hermit.rs pretende ser antes de discutir como será produzido. Ele articula a fantasia do jogador, a direção artística, a progressão pedagógica, o desenho das missões e os critérios de qualidade. O documento é destinado ao autor do projeto e a futuros colaboradores de conteúdo, arte e experiência.

| **Capítulo** | **Conteúdo**                                   |
|--------------|------------------------------------------------|
| 01–03        | Visão, público e universo narrativo            |
| 04–05        | Identidade artística, mecânicas e feedback     |
| 06–07        | Progressão, recompensas e mapa dos mundos      |
| 08–09        | Currículo: fundamentos, ownership e sistemas   |
| 10–11        | Missões exemplares, interface e acessibilidade |
| 12–13        | Avaliação da aprendizagem, escopo e validação  |
| 14           | Referências e decisões em aberto               |

## Limites do documento

Não inclui código, infraestrutura, arquitetura de software, frameworks, especificações de compilação ou cronograma de engenharia. Termos de Rust aparecem apenas como objetivos educacionais. As ilustrações são esquemas de direção criativa.

## Relação com a coleção

Coral.py, Silk.web e Hermit.rs compartilham a proposta de aprender fazendo, mas não exigem que o jogador tenha completado os jogos anteriores. A marca Code Fauna é uma proposta de identidade comum, não uma dependência de produto.

**01 / VISÃO**

# O que é Hermit.rs?

Hermit.rs é um jogo educacional de resolução de problemas e reconstrução industrial, organizado em missões curtas e uma campanha progressiva. O jogador assume o papel de aprendiz de engenharia em uma estação automatizada desativada. Em vez de apenas responder questões de múltipla escolha, aprende a ler, escrever, corrigir e testar programas de Rust para reativar equipamentos.

## Proposta de valor

Rust é frequentemente associado a conceitos novos para quem já programa, como propriedade, empréstimos e tempos de vida. O jogo busca tornar essas relações observáveis: o estado de uma máquina, a disponibilidade de um recurso e os vínculos entre componentes ajudam a interpretar o comportamento do programa, sem substituir as regras reais da linguagem.

| **Pilar**         | **Consequência no jogo**                                                 |
|-------------------|--------------------------------------------------------------------------|
| Aprender fazendo  | Cada missão exige uma decisão de programação e uma evidência observável. |
| Confiabilidade    | Erros e diagnósticos são informação útil, não punição.                   |
| Autonomia         | Pistas diminuem gradualmente; projetos exigem aplicação independente.    |
| Fantasia coerente | A estação evolui conforme o jogador demonstra novas competências.        |
| Fidelidade        | A metáfora visual deve respeitar as regras e seus limites.               |

## Posicionamento

Coral.py enfatiza lógica e exploração retrô. Silk.web conecta estrutura, estética e interação. Hermit.rs acrescenta raciocínio sobre recursos, tipos, estados e confiabilidade. Não pretende substituir o estudo completo de sistemas, mas facilitar a entrada nesse universo.

**Promessa: construir sistemas que você entende, consegue explicar e sabe corrigir.**

**02 / PÚBLICO**

# Para quem estamos criando?

O público inclui iniciantes absolutos e pessoas que já programam em Python, JavaScript ou outras linguagens. A dificuldade particular de Rust demanda duas portas de entrada: uma jornada de fundamentos para quem nunca programou e um diagnóstico opcional para quem deseja chegar mais cedo aos conceitos específicos da linguagem.

| **Perfil**               | **Necessidade**                                  | **Percurso**                                       |
|--------------------------|--------------------------------------------------|----------------------------------------------------|
| Iniciante absoluto       | Aprender lógica, leitura de código e tipos.      | Tutorial completo, exemplos guiados e reforço.     |
| Programador em transição | Compreender diferenças de Rust sem repetir tudo. | Diagnóstico e acesso aos módulos dominados.        |
| Estudante de sistemas    | Praticar modelos de propriedade e falhas.        | Laboratórios, revisão e desafios de transferência. |
| Educador/autodidata      | Acompanhar competências com clareza.             | Objetivos por mundo e projetos avaliáveis.         |

## Experiência emocional

A estação deve provocar curiosidade, não intimidação. O primeiro reparo oferece satisfação imediata; os laboratórios mais difíceis cultivam confiança por meio de investigação. A frustração de um diagnóstico inesperado é acolhida com explicações e oportunidade de corrigir.

## Sessões, idioma e tom

Propõe-se missões de 5 a 12 minutos e sessões de 15 a 30 minutos, com atividades mais longas nos encerramentos. O foco inicial é computador, com teclado e área de trabalho confortável. Português e inglês são desejáveis; termos como ownership e borrowing aparecem acompanhados de explicações em português. Hermit fala como um colega paciente, não como um examinador.

**03 / MUNDO**

# A estação que perdeu sua memória

Nacre é uma estação de pesquisa e fabricação construída sobre plataformas interligadas. Uma longa interrupção deixou módulos isolados, inventários inconsistentes e sistemas incapazes de reconhecer estados válidos. O jogador desperta no setor de manutenção, onde Hermit, um caranguejo-eremita com concha mecânica modular, convida-o a restaurar a estação por etapas.

## Arco narrativo em quatro atos

| **Ato**           | **Transformação**                                               | **Mundos** |
|-------------------|-----------------------------------------------------------------|------------|
| I — Reativação    | Ligar consoles, controlar atuadores e definir procedimentos.    | 01–03      |
| II — Integridade  | Restabelecer regras de posse, acesso e validade dos recursos.   | 04–06      |
| III — Resiliência | Reconstruir componentes e lidar com estados ausentes ou falhas. | 07–09      |
| IV — Autonomia    | Coordenar setores, integrar módulos e concluir a estação.       | 10–12      |

## Personagens

Hermit, o engenheiro: curioso e pragmático; demonstra, pergunta e ajuda a ler diagnósticos. Torque, o besouro mecânico: introduz funções, tipos e montagem. Echo, o polvo de comunicações: orienta coordenação e mensagens. Rivet, a formiga inspetora: acompanha testes, estados e consistência. Cada personagem tem silhueta própria e função pedagógica, sem competir com Hermit.

## Conflito e resolução

Não existe um vilão a derrotar. O antagonista é a inconsistência: recursos disputados, informações ausentes, decisões sem tratamento e módulos desconectados. A vitória consiste em uma estação funcional, verificável e adaptável.

**Hermit: “Se a peça mudou de responsável, o console antigo ainda deveria poder utilizá-la? Vamos descobrir.”**

**04 / ARTE**

# Identidade visual e sonora

Low-poly 3D industrial, com câmera elevada, formas angulares, superfícies foscas e iluminação suave. A perspectiva ajuda a visualizar relações entre máquinas, enquanto a oficina mantém uma apresentação plana e legível. A estação parece habitada e reparável, não ameaçadora. A direção dialoga com jogos de construção industrial, mas não reproduz seus personagens ou interfaces.

<img src="img/hermit-rs/media/image1.png" style="width:6.53543in;height:3.39843in" />

Figura 2. Estudo de composição: módulos facetados, trilhos, iluminação de cobre e mascote com concha mecânica.

| **Cor**           | **Papel**                         |
|-------------------|-----------------------------------|
| Grafite \#202831  | Estrutura, fundo e oficina        |
| Ferrugem \#B86B42 | Peças, zonas industriais e ênfase |
| Cobre \#D9854C    | Hermit, ações e reparos           |
| Petróleo \#739A9E | Conexões e componentes estáveis   |
| Areia \#F4E9D9    | Texto e superfícies de leitura    |

Movimento: animações curtas de encaixe, acendimento e fluxo, sempre com opção de redução. Som: ambient eletrônico, batidas discretas e sons mecânicos suaves; confirmação, erro e conclusão distinguíveis também por texto. A tipografia deve privilegiar leitura, inclusive em mensagens de diagnóstico.

**05 / MECÂNICAS**

# O código é a ferramenta de reparo

A unidade básica é a missão. Cada missão começa com um estado observável da estação e um objetivo explícito. O jogador examina a situação, prevê uma mudança, realiza uma ação de programação e interpreta o resultado. O mundo é atualizado quando a solução satisfaz critérios verificáveis, não quando uma sequência arbitrária de palavras é reconhecida.

<img src="img/hermit-rs/media/image2.png" style="width:6.53543in;height:1.5685in" />

Figura 3. Ciclo de aprendizagem e investigação.

| **Atividade**    | **O que o jogador faz**                                    |
|------------------|------------------------------------------------------------|
| Previsão         | Escolhe ou explica o resultado esperado antes de testar.   |
| Reparo guiado    | Completa uma estrutura ou corrige uma falha identificada.  |
| Laboratório      | Explora estados de recursos e compara alternativas.        |
| Investigação     | Interpreta uma mensagem de diagnóstico e formula hipótese. |
| Construção livre | Resolve um problema novo sem roteiro de solução.           |

## Feedback e recuperação

Distinguir erro de compilação, falha de execução e resultado incorreto. Mostrar diagnóstico original quando disponível, explicação contextual e alteração visível apenas quando pertinente. Pistas em três níveis: objetivo, conceito e orientação localizada. A solução comentada pode ser consultada após tentativa, seguida de nova atividade equivalente. Não há perda de vidas por erro.

**O compilador é um aliado da aprendizagem, não um antagonista.**

**06 / PROGRESSÃO**

# Motivação sem punição

O avanço tem três dimensões independentes: participação, domínio e reconstrução. XP representa esforço e atividades concluídas; selos representam competências demonstradas; módulos restaurados representam progresso narrativo. Uma pessoa que necessitou de várias tentativas deve continuar elegível ao domínio.

| **Elemento**         | **Regra conceitual**                                                                                      |
|----------------------|-----------------------------------------------------------------------------------------------------------|
| XP                   | Recompensa primeiras conclusões, revisões e projetos; não premia tentativas repetitivas sem aprendizagem. |
| Selos                | Exigem aplicar uma competência em contexto diferente, com apoio reduzido.                                 |
| Concha modular       | Adereços cosméticos conquistados por exploração e domínio; não alteram dificuldade.                       |
| Mapa                 | Setores liberados por pré-requisitos; revisões permanecem acessíveis.                                     |
| Sequência de estudos | Indicador opcional de hábito, sem perda de progresso nem pressão por retorno diário.                      |
| Oficina livre        | Ambiente de experimentação sem impacto na campanha.                                                       |

## Exemplo de progressão

No laboratório de ownership, o jogador pode reparar uma máquina com pistas e concluir a missão. O selo de propriedade só é obtido ao analisar outro recurso não-Copy, prever sua transferência e evitar um uso inválido posterior. O sistema propõe reforço se houver confusão entre copiar e mover.

## Adaptação e autonomia

Desafios adicionais são oferecidos quando há interesse ou necessidade, sem esconder conteúdo obrigatório. A recompensa principal é ver a estação funcionando e conseguir resolver problemas de forma independente. Ranking competitivo não integra a proposta inicial; cooperação futura pode ser explorada sem comparação pública de desempenho.

**07 / MAPA**

# Doze mundos, uma estação

Cada setor de Nacre possui uma competência central e uma missão integradora. A campanha avança da lógica básica para o gerenciamento de recursos e sistemas. O mapa torna visível a relação entre conceitos e permite voltar a qualquer setor já liberado.

<img src="img/hermit-rs/media/image3.png" style="width:6.53543in;height:2.48346in" />

Figura 4. Mapa conceitual de progressão. Nomes em inglês provisórios, passíveis de localização.

| **Etapa**   | **Mundos**                      | **Competência integradora**                 |
|-------------|---------------------------------|---------------------------------------------|
| Fundamentos | Boot, Control, Machinery        | Ler e construir procedimentos simples.      |
| Integridade | Ownership, Borrowing, Lifetimes | Raciocinar sobre propriedade e referências. |
| Resiliência | Assembly, Protocols, Recovery   | Modelar estados, abstrair e tratar falhas.  |
| Sistemas    | Parallel, Cargo, Engineer       | Integrar, testar e coordenar componentes.   |

A ordem é intencionalmente pedagógica, não uma reprodução literal dos capítulos do livro oficial. Testes, leitura de diagnósticos e documentação atravessam toda a campanha. Collections, strings, slices e iteradores aparecem em contextos apropriados antes da integração final.

**08 / CURRÍCULO I**

# Fundamentos e propriedade

Os seis primeiros mundos fazem a transição entre conceitos comuns de programação e o modelo particular de Rust. A metáfora da estação deve servir como ponte para o código real, com exceções explicitamente apresentadas quando o exemplo físico deixa de representar a linguagem.

| **Mundo**      | **Conteúdo**                                                                | **Missão de encerramento**                                    |
|----------------|-----------------------------------------------------------------------------|---------------------------------------------------------------|
| 01 — Boot      | Variáveis, imutabilidade, mutabilidade, tipos e expressões.                 | Inicializar painel de energia com valores coerentes.          |
| 02 — Control   | Condições, loops, padrões simples.                                          | Controlar uma esteira conforme estado e limites.              |
| 03 — Machinery | Funções, parâmetros, retorno, escopo e testes iniciais.                     | Criar rotina reutilizável de calibragem.                      |
| 04 — Ownership | Propriedade, move, Copy, Clone, escopo e descarte.                          | Transferir recursos e distinguir cópia de movimento.          |
| 05 — Borrowing | Referências compartilhadas e mutáveis, regras de acesso, slices.            | Inspecionar e atualizar inventário sem transferir posse.      |
| 06 — Lifetimes | Validade de referências, relações de tempos de vida, referências pendentes. | Garantir que uma consulta não sobreviva ao dado referenciado. |

## Critérios de transferência

O jogador deve explicar por que um uso após move de um valor não-Copy é inválido, distinguir empréstimo de transferência, reconhecer os limites de referências mutáveis e entender que lifetimes descrevem relações de validade; anotações não prolongam a vida dos dados. A experiência deve abordar o término de empréstimos pelo uso, sem ensinar que toda referência dura necessariamente até o fim de um bloco.

**09 / CURRÍCULO II**

# Estados, abstrações e sistemas

Depois de construir o modelo mental de propriedade, a campanha amplia os problemas. O foco não é memorizar toda a linguagem, mas combinar competências em programas pequenos e verificáveis, preparando o aluno para continuar seus estudos em Rust.

| **Mundo**      | **Conteúdo**                                                        | **Missão de encerramento**                             |
|----------------|---------------------------------------------------------------------|--------------------------------------------------------|
| 07 — Assembly  | Structs, enums, métodos, match, coleções e strings.                 | Modelar módulos com estados válidos e inventário.      |
| 08 — Protocols | Traits, generics, limites de traits e iteradores.                   | Definir comportamento comum para diferentes sensores.  |
| 09 — Recovery  | Option, Result, propagação de erros e testes.                       | Recuperar operação com sensor ausente ou defeituoso.   |
| 10 — Parallel  | Threads, mensagens, dados compartilhados, sincronização e limites.  | Coordenar dois setores com mensagens e consistência.   |
| 11 — Cargo     | Módulos, crates, pacotes, dependências, documentação e organização. | Organizar uma pequena oficina em componentes.          |
| 12 — Engineer  | Integração, testes, revisão, documentação e autonomia.              | Restaurar um setor inteiro com critérios verificáveis. |

## Projeto final

Escolher entre laboratório de energia, centro logístico ou estação de sensores. A entrega deve modelar estados, manipular recursos com propriedade adequada, tratar falhas recuperáveis, conter testes e justificar decisões. Concorrência é exigida apenas quando a solução escolhida realmente precisa dela; uma alternativa equivalente pode demonstrá-la em laboratório separado.

Unsafe Rust, programação assíncrona avançada, macros complexas e sistemas embarcados são extensões possíveis, não promessas da campanha básica. O jogo não deve sugerir que Rust elimina todos os erros ou impasses de concorrência.

**10 / EXEMPLOS**

# Como uma missão acontece

<img src="img/hermit-rs/media/image4.png" style="width:6.53543in;height:1.91706in" />

Figura 5. Metáfora de propriedade, transferência e empréstimo compartilhado de um recurso não-Copy. O desenho não representa todos os casos de Rust.

## Missão A — Uma peça, um responsável (04)

Contexto: o robô A entrega uma peça ao B. Objetivo: prever o estado após a transferência. Evidência: B usa o recurso; A não tenta reutilizar o valor movido. Pistas: identificar proprietário, distinguir move de Copy, investigar o diagnóstico. Transferência: repetir com um tipo Copy e explicar a diferença.

## Missão B — Inspeção sem desmontagem (05)

Dois consoles precisam ler o mesmo inventário; outro deve atualizá-lo. Objetivo: usar referências adequadas e reconhecer conflitos. Evidência: consultas compartilhadas válidas e atualização sem empréstimos incompatíveis ativos. Transferência: modificar a ordem das operações.

## Missão C — Sinal perdido (09)

Um sensor pode retornar uma leitura, ausência de informação ou erro. Objetivo: distinguir ausência e falha, tratando estados explicitamente. Evidência: comportamento previsto nos três cenários, sem encerrar a rotina indevidamente. Pista: separar o que pode faltar do que pode falhar.

## Missão D — Dois setores, uma entrega (10)

Dois trabalhadores enviam resultados ao console. Objetivo: coordenar comunicação e verificar a integração. Evidência: ambas as entregas são reconhecidas, sem supor ordem fixa. Transferência: simular atraso e falha de um trabalhador; discutir limites de confiabilidade.

**11 / EXPERIÊNCIA**

# Uma oficina que ensina

A tela de missão reúne o cenário, o objetivo, a oficina e o retorno de verificação. O ambiente tridimensional é complementar: o jogador pode reduzir ou ocultar sua animação e acompanhar o mesmo estado em texto. A oficina é o foco de leitura e interação.

<img src="img/hermit-rs/media/image5.png" style="width:6.53543in;height:2.87559in" />

Figura 6. Wireframe conceitual de uma missão. Os controles, a distribuição e os tamanhos não são especificações finais.

## Jornada de telas

Escolha de idioma → introdução narrativa → diagnóstico opcional → mapa → missão → oficina e verificação → resultado comentado → revisão ou próxima missão. O jogador pode acessar glossário, histórico de tentativas, mapa e laboratório livre sem perder a posição na campanha.

## Acessibilidade

Navegação integral por teclado, foco visível, controles nomeados, contraste verificável, ajuste de texto, som e movimento opcionais. Propriedade, bloqueio e falha precisam de texto e símbolos, não apenas cor. A visualização deve oferecer resumo linear acessível, sem depender de perspectiva ou percepção de profundidade. Não há cronômetros obrigatórios nem precisão motora como critério de competência.

**O diagnóstico deve apontar o problema sem substituir a investigação do jogador.**

**12 / AVALIAÇÃO**

# Como saber se o jogador aprendeu?

A avaliação mede competência demonstrável, não apenas XP. Cada mundo combina previsão, execução, correção e transferência; uma solução pode passar por verificação comportamental e ainda exigir uma explicação breve. A avaliação deve reconhecer estratégias alternativas corretas e permitir novas tentativas.

| **Dimensão**   | **Evidência de aprendizagem**                               |
|----------------|-------------------------------------------------------------|
| Compreensão    | Prevê comportamento e identifica estados relevantes.        |
| Correção       | Resolve a missão segundo regras reais da linguagem.         |
| Investigação   | Interpreta diagnósticos e modifica uma hipótese.            |
| Transferência  | Aplica o conceito em um problema não visto.                 |
| Confiabilidade | Considera estados inesperados, testes e falhas apropriadas. |
| Autonomia      | Explica sua decisão sem depender de uma solução pronta.     |

## Rubrica de projetos

Em desenvolvimento: precisa de orientação para interpretar o problema. Em prática: resolve com apoio e identifica erros frequentes. Demonstrado: resolve situação nova e justifica a escolha. Consolidado: transfere a competência, considera alternativas e testa limites. Os níveis são descritivos e não classificam pessoas.

## Indicadores de validação

Conclusão da primeira missão, abandono por etapa, frequência de pistas, capacidade de prever move e borrowing, sucesso em exercícios de transferência e retorno voluntário. Comparar avaliação antes e depois de uma sessão, com tarefas equivalentes e sem confundir retenção de curto prazo com domínio duradouro. Se houver coleta, explicitar finalidade e minimizar dados pessoais.

**13 / PRODUTO**

# Escopo e caminho de validação

A visão de doze mundos é um horizonte de produto. O primeiro recorte deve testar o diferencial: se a metáfora visual ajuda a compreender Rust e interpretar diagnósticos sem introduzir equívocos. Recomenda-se prototipar a experiência desde fundamentos, mas testar ownership e borrowing cedo com participantes que já programam.

| **Etapa**               | **Entrega conceitual e critério**                                                                              |
|-------------------------|----------------------------------------------------------------------------------------------------------------|
| Protótipo de descoberta | Um tutorial e três desafios de propriedade. Observar se o jogador distingue move, Copy e empréstimo.           |
| Núcleo inicial          | Mundos 01–05, mapa parcial, pistas e revisão. Validar compreensão com iniciantes e programadores em transição. |
| Expansão                | Mundos 06–09, mais tipos de missão e projeto intermediário.                                                    |
| Campanha completa       | Mundos 10–12, projeto integrador e revisão de todo o currículo.                                                |

## Riscos de design

| **Risco**                | **Mitigação**                                                |
|--------------------------|--------------------------------------------------------------|
| Metáfora incorreta       | Revisão pedagógica; exemplos que mostram exceções e limites. |
| Complexidade gráfica     | Cenários modulares e estado legível sem animações.           |
| Memorização de respostas | Desafios de transferência e variação de contexto.            |
| Sobrecarga cognitiva     | Introduzir uma ideia nova por vez, com revisão opcional.     |
| Ambição excessiva        | Validar os setores centrais antes de ampliar a campanha.     |

Proposta de acesso gratuito e projeto aberto, coerente com a coleção. Licença, governança, compartilhamento de projetos e sustentabilidade permanecem decisões futuras.

**14 / REFERÊNCIAS**

# Referências e decisões em aberto

As fontes orientam a fidelidade pedagógica e a organização da aprendizagem. O conceito de Nacre, os personagens e os estudos visuais foram desenvolvidos como propostas originais para Hermit.rs, sem pretensão de constituir arte final ou associação oficial com a linguagem Rust.

## Referências de conteúdo e design

\[1\] The Rust Programming Language. https://doc.rust-lang.org/book/ — sequência de conceitos e fundamentos da linguagem.

\[2\] Understanding Ownership. https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html — modelo de propriedade, empréstimos e slices.

\[3\] Rustlings. https://rustlings.rust-lang.org/ — exercícios curtos de leitura, correção e prática.

\[4\] Learn Rust. https://rust-lang.org/learn/ — recursos oficiais e caminhos complementares.

\[5\] Fearless Concurrency. https://doc.rust-lang.org/book/ch16-00-concurrency.html — fundamentos e limites da segurança em concorrência.

\[6\] W3C. WCAG 2.2. https://www.w3.org/TR/WCAG22/ — referência para metas de acessibilidade.

Referências artísticas indicativas: Shapez 2 (modularidade), Factorio (organização de sistemas), Automachef (automação) e Lightbot (desafios espaciais). Ferris é a mascote não oficial da comunidade Rust; Hermit deve possuir identidade independente.

## Decisões a validar

Disponibilidade do nome Hermit.rs e da marca Code Fauna; desenho final dos personagens; dimensão da estação, duração das lições e valores de XP; idiomas e acessibilidade; profundidade do conteúdo avançado e possibilidade de colaboração. Não foi conduzida pesquisa de disponibilidade jurídica de marca nem testes com jogadores.

**Princípio final: cada decisão artística ou narrativa deve tornar a programação mais compreensível, sem enfraquecer a precisão conceitual de Rust.**
