**CODE FAUNA / PROPOSTA DE UNIVERSO EDUCACIONAL**

Silk.web

Learn to weave the web.

Game Design Document • Visão conceitual, artística e pedagógica

<img src="img/silk-web/media/image1.png" style="width:6.7in;height:3.35in" />

Figura 1. Ilustração esquemática original da cidade e de Silk; não representa arte final.

Um jogo de aprendizagem em que cada linha de código ajuda a reconstruir uma cidade e a transformar espaços em experiências digitais.

Projeto de Yury Cavalcante \| Versão conceitual 1.0 \| Dezembro de 2026

> *Documento de direção criativa. As decisões aqui propostas são hipóteses de design a validar, não funcionalidades já implementadas.*

**00 / ORIENTAÇÃO**

# Como ler este documento

O GDD define a experiência pretendida antes do desenvolvimento. Ele serve como referência compartilhada para conteúdo educacional, narrativa, arte, design de interação e avaliação do produto.

| **Seção** | **Assunto**                               | **Página** |
|-----------|-------------------------------------------|------------|
| 01        | Visão e posicionamento                    | 3          |
| 02        | Público e experiência desejada            | 4          |
| 03        | Universo, narrativa e personagens         | 5          |
| 04        | Direção artística e sonora                | 6          |
| 05        | Mecânica central e loop de jogo           | 7          |
| 06        | Progressão e motivação                    | 8          |
| 07        | Mapa dos mundos e currículo               | 9          |
| 08        | Currículo: HTML e CSS                     | 10         |
| 09        | Currículo: JavaScript e integração        | 11         |
| 10        | Missões exemplares                        | 12         |
| 11        | Experiência de interface e acessibilidade | 13         |
| 12        | Avaliação e critérios pedagógicos         | 14         |
| 13        | Escopo, validação e expansão              | 15         |
| 14        | Referências e decisões em aberto          | 16         |

## Limites do documento

Não inclui código, arquitetura de software, banco de dados, infraestrutura, cronogramas de engenharia ou requisitos de implementação. Quando uma funcionalidade é citada, ela descreve o comportamento percebido pelo jogador.

**01 / VISÃO**

# O que é Silk.web?

Silk.web é um jogo educacional de construção e exploração, com desafios curtos e progressivos de desenvolvimento web. Seu diferencial é fazer da transformação de uma cidade a consequência visível das decisões de programação do jogador.

## Proposta de valor

HTML estabelece o que existe; CSS define como os elementos se organizam e se apresentam; JavaScript determina como eles respondem. A cidade funciona como metáfora visual, enquanto uma oficina exibe o resultado real de uma página web. Essa distinção evita ensinar que um edifício isométrico é, literalmente, uma página HTML.

## Pilares de design

| **Pilar**                | **Implicação para a experiência**                                            |
|--------------------------|------------------------------------------------------------------------------|
| Construir para aprender  | Cada conceito resolve uma necessidade concreta do mundo.                     |
| Ver para compreender     | O resultado de uma alteração deve ser imediatamente observável e explicável. |
| Experimentar sem medo    | Erros são recuperáveis; testar hipóteses não custa vidas nem progresso.      |
| Dominar antes de avançar | O jogador demonstra compreensão em contexto novo, não apenas repetição.      |
| Criar com autonomia      | A jornada termina em projetos que admitem diferentes soluções.               |

## Posicionamento na coleção

Coral.py apresenta a lógica de programação com estética retrô. Silk.web introduz criação e interação na web por uma linguagem visual vetorial 2.5D. A ligação com Code Fauna é uma proposta de marca, não um requisito para jogar; cada experiência deve funcionar de forma independente.

> *Promessa ao jogador: você não está apenas completando exercícios; está construindo algo que pode explicar, modificar e recriar.*

**02 / PÚBLICO**

# Para quem estamos criando?

O público primário é quem nunca criou uma página web. O jogo também pode servir a pessoas que já conhecem lógica de programação, mas querem compreender a construção de interfaces.

| **Perfil**                     | **Necessidade**                                  | **Resposta do jogo**                                               |
|--------------------------------|--------------------------------------------------|--------------------------------------------------------------------|
| Iniciante absoluto             | Entender termos e perder o medo de errar.        | Tutorial guiado, exemplos pequenos, feedback em linguagem simples. |
| Estudante em transição         | Relacionar teoria de curso a situações práticas. | Missões de aplicação, revisão e projeto pessoal.                   |
| Programador de outra linguagem | Aprender a lógica do navegador e da interface.   | Diagnóstico opcional e desafios de transferência.                  |
| Educador                       | Usar uma atividade com objetivo observável.      | Objetivos claros, sessões curtas e registro de competências.       |

## Experiência emocional

A entrada deve provocar curiosidade e segurança; a primeira transformação, satisfação; as missões combinadas, orgulho de autoria. A dificuldade cresce por número de conceitos e autonomia, não por pressão de tempo. A frustração aceitável é a de investigar um problema, nunca a de não compreender a interface.

## Sessões e dispositivo

A hipótese inicial é de missões de 3 a 8 minutos e sessões de 10 a 20 minutos, com pausas entre desafios. O fluxo principal é pensado para navegador em computador, com leitura e revisão adaptáveis ao celular. A experiência móvel de edição deverá ser validada antes de ser prometida.

## Tom de comunicação

Amigável, curioso, direto e respeitoso. Silk não infantiliza o jogador, nem usa culpa por ausência ou falhas. Termos técnicos em inglês permanecem reconhecíveis, com explicação no idioma escolhido. Português e inglês são propostos como idiomas iniciais.

**03 / MUNDO**

# A cidade que perdeu seus fios

Há muito tempo, uma cidade chamada Loom era mantida por uma rede de fios que conectava lugares, habitantes e serviços. Aos poucos, essa rede deixou de funcionar: placas desapareceram, praças se desorganizaram e mecanismos pararam de responder. Silk convida o jogador a reconstruir os vínculos por meio da linguagem da web.

## Arco narrativo

| **Ato**         | **Transformação**                               | **Aprendizagem**                     |
|-----------------|-------------------------------------------------|--------------------------------------|
| I — Reconstruir | Os primeiros edifícios e ruas voltam a existir. | Estrutura, significado e aparência.  |
| II — Conectar   | Bairros se organizam e espaços se tornam úteis. | Layout, responsividade e composição. |
| III — Despertar | A cidade reage, comunica e recebe visitantes.   | Lógica, eventos, estado e dados.     |
| IV — Criar      | O jogador projeta um distrito próprio.          | Integração e autonomia.              |

## Personagens e funções

Silk, a tecelã: mascote principal, guia e companheira. Curiosa, paciente e habilidosa, ela explica intenções e oferece pistas graduais; não entrega automaticamente a solução. Seus fios visualizam conexões entre componentes.

Milo, o besouro cartógrafo: apresenta organização de ruas e espaços, com foco em layout. Luma, a mariposa dos faróis: apresenta eventos, estados e mudanças. Nia, a abelha mensageira: introduz dados, comunicação e a necessidade de atender pessoas diversas. Os três são personagens auxiliares propostos; Silk deve permanecer o centro da identidade.

## O conflito

O antagonista não é um vilão, mas a desorganização: espaços sem significado, elementos que se sobrepõem, mecanismos sem resposta e serviços que excluem habitantes. A resolução consiste em compreender e corrigir problemas. Não há combate, morte ou perda permanente.

> *Exemplo de fala: “Esta praça precisa de espaço para todos. O que mudaria se você organizasse seus bancos em uma única direção?”*

**04 / ARTE**

# Identidade visual e sonora

A estética proposta é isométrica vetorial 2.5D, com volumes geométricos simplificados, sombras suaves, aparência acolhedora e uma cidade que cresce em camadas. O isométrico é uma escolha artística, não uma restrição à representação das páginas web.

<img src="img/silk-web/media/image1.png" style="width:6.7in;height:3.35in" />

Figura 2. Estudo esquemático de linguagem visual: quarteirões, volumes suaves e mascote.

## Paleta e uso

| **Cor**             | **Papel**                           |
|---------------------|-------------------------------------|
| Lavanda · \#63508D  | Marca, foco e ações principais.     |
| Turquesa · \#83B6BA | Interação, água, mecanismos ativos. |
| Pêssego · \#E6AC83  | Construções e detalhes acolhedores. |
| Sálvia · \#A3B899   | Áreas verdes e estrutura do mundo.  |
| Marfim · \#F2EDE6   | Superfícies e respiro visual.       |

A paleta serve ao cenário; textos, estados e controles devem usar combinações de contraste verificadas. A tipografia da marca pode ser arredondada, enquanto instruções privilegiam legibilidade. Animações curtas mostram mudanças, com opção de reduzir movimento. Som: lo-fi instrumental, pequenos efeitos de construção e confirmação; nenhuma informação depende exclusivamente de áudio.

**05 / MECÂNICAS**

# O código é a ação do jogador

Em Silk.web, o jogador alterna entre o mundo da cidade e a oficina. A missão fornece uma necessidade, a oficina permite experimentar uma solução e o mundo reage quando as condições são atendidas. O jogador também vê uma prévia web real, independente da metáfora isométrica.

<img src="img/silk-web/media/image2.png" style="width:6.7in;height:1.48357in" />

Figura 3. Ciclo de aprendizagem: observar, prever, construir, testar e refletir.

## Tipos de atividade

| **Atividade**            | **O que o jogador faz**                                       |
|--------------------------|---------------------------------------------------------------|
| Descoberta               | Identifica elementos, prevê efeitos e explora um exemplo.     |
| Construção guiada        | Completa uma pequena alteração e interpreta o resultado.      |
| Investigação             | Encontra e corrige um comportamento que não atende à missão.  |
| Desafio de transferência | Resolve uma situação diferente usando o mesmo conceito.       |
| Criação livre            | Escolhe uma solução própria dentro de critérios de qualidade. |

## Feedback e recuperação

Antes de testar, o jogador pode prever o que acontecerá. Após o teste, recebe uma explicação sobre o que funcionou e o que ainda precisa mudar. A pista 1 lembra o objetivo; a pista 2 aponta o conceito; a pista 3 mostra um exemplo análogo; uma solução comentada fica disponível após tentativas, seguida de novo desafio para verificar domínio.

Recomeçar restaura apenas a atividade atual. Não há vidas, contagem regressiva obrigatória, penalidade por consultar materiais ou bloqueio por sequência interrompida. A cidade preserva o progresso já conquistado.

**06 / PROGRESSÃO**

# Motivação sem punição

A progressão combina três dimensões: competência demonstrada, transformação do mundo e liberdade criativa. O jogo distingue participação de domínio para não transformar pontos em substituto da aprendizagem.

| **Sistema**              | **Regra conceitual**                                                                                                              |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Fios de experiência (XP) | 10 por missão concluída; 5 por revisão concluída; 30 por projeto de mundo. Valores iniciais para teste, sem bônus por velocidade. |
| Selos de competência     | Obtidos após aplicar um conceito em situação nova. Revisáveis, sem expiração punitiva.                                            |
| Mapa de bairros          | Desbloqueio por objetivos essenciais, não por quantidade de XP.                                                                   |
| Coleção de decoração     | Recompensas cosméticas sem vantagem pedagógica; podem ser escolhidas pelo jogador.                                                |
| Ritmo de estudo          | Metas opcionais, lembretes configuráveis e sequência sem perda de conteúdo.                                                       |
| Modo revisão             | Reapresenta conceitos após intervalos e permite escolher tópicos frágeis.                                                         |

## Exemplo de domínio

Uma missão de Flexbox pode ser concluída com pistas. O selo exige, posteriormente, escolher e aplicar uma estratégia de alinhamento em outro contexto, sem solução pronta. O jogador pode revisitar o conteúdo quantas vezes precisar; a assistência não é tratada como fracasso.

## Progressão adaptativa

O diagnóstico inicial é opcional e permite sugerir pontos de partida. Dificuldades recorrentes acionam uma trilha de reforço, não um rebaixamento. Desafios avançados são oferecidos quando há evidência de domínio, preservando a opção de seguir a trilha regular.

> *Não se propõe ranking público no núcleo do jogo. A comparação principal é com a evolução do próprio jogador; desafios comunitários podem ser avaliados futuramente.*

**07 / MAPA**

# Dez mundos, uma cidade

Os mundos são regiões de Loom, cada uma com uma competência central e um projeto de encerramento. A ordem é pedagógica, mas a cidade permite revisitar regiões e explorar elementos conquistados.

<img src="img/silk-web/media/image3.png" style="width:6.7in;height:2.29714in" />

Figura 4. Mapa conceitual da progressão. Os nomes em inglês são provisórios e podem ser localizados.

| **Mundo**         | **Competência**   | **Resultado no universo** |
|-------------------|-------------------|---------------------------|
| 01 Foundations    | HTML semântico    | Primeiro quarteirão.      |
| 02 Colors         | CSS básico        | Identidade visual.        |
| 03 Districts      | Box model e fluxo | Espaços organizados.      |
| 04 Connections    | Flexbox           | Praça funcional.          |
| 05 Metropolis     | Grid              | Bairro planejado.         |
| 06 Awakening      | Fundamentos de JS | Faróis operacionais.      |
| 07 Interaction    | DOM e eventos     | Serviços interativos.     |
| 08 Transformation | Responsividade    | Cidade adaptável.         |
| 09 Networks       | Dados e APIs      | Rede de informação.       |
| 10 Creator        | Integração        | Distrito autoral.         |

Acessibilidade, semântica, leitura de erros e boas práticas atravessam todos os mundos, em vez de aparecerem apenas como conteúdo extra. Os objetivos e a ordem são alinhados de forma geral ao currículo MDN \[1\], sem pretensão de cobrir toda a formação profissional.

**08 / CURRÍCULO I**

# HTML e CSS: construir a cidade

A primeira metade da jornada estabelece a diferença entre significado, apresentação e organização. O jogador trabalha com páginas reais de complexidade crescente e vê, em paralelo, os espaços da cidade se transformarem.

| **Mundo**      | **Objetivos observáveis**                                                                                                                     | **Projeto de fechamento**                       |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| 01 Foundations | Distinguir estrutura e estilo; usar títulos, parágrafos, links, imagens com alternativas, listas, regiões semânticas e formulários rotulados. | Página de boas-vindas de um bairro.             |
| 02 Colors      | Selecionar elementos; entender classes, cascata, herança, cores, fontes e estados de foco.                                                    | Identidade visual de uma biblioteca.            |
| 03 Districts   | Distinguir conteúdo, preenchimento, borda e margem; compreender fluxo, dimensões e unidades.                                                  | Cartões de serviços sem sobreposição.           |
| 04 Connections | Organizar elementos em uma dimensão; distinguir eixo principal e transversal; usar espaçamento e quebra.                                      | Praça com serviços alinhados e legíveis.        |
| 05 Metropolis  | Definir linhas, colunas, áreas e espaçamento; escolher Grid ou Flexbox de acordo com o problema.                                              | Mapa de serviços em grade com layout funcional. |

## Padrão de lições por mundo

Abertura narrativa; demonstração comentada; três a cinco missões de prática; uma investigação; uma aplicação sem solução pronta; um pequeno projeto. O tamanho é uma hipótese de conteúdo, ajustável por teste. Cada mundo inclui revisão de um conceito anterior para reforçar a integração.

## Critério transversal

Uma solução visualmente semelhante não é automaticamente correta: o significado da estrutura, o uso por teclado, o contraste e o comportamento em diferentes condições também importam. O jogador pode resolver com estratégias equivalentes quando preservam o objetivo da atividade.

**09 / CURRÍCULO II**

# JavaScript e a cidade viva

Os mundos seguintes introduzem comportamento, interação e dados. A narrativa desloca o foco de construir espaços para fazê-los servir aos habitantes. A oficina mantém a distinção entre as três tecnologias.

| **Mundo**         | **Objetivos observáveis**                                                                                            | **Projeto de fechamento**                |
|-------------------|----------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| 06 Awakening      | Usar variáveis, tipos, operadores, condições, laços, funções, arrays e objetos em pequenas situações.                | Painel de controle de faróis.            |
| 07 Interaction    | Identificar elementos, reagir a eventos, atualizar conteúdo e estado, validar entradas e oferecer retorno acessível. | Serviço de reserva de espaços fictícios. |
| 08 Transformation | Adaptar layouts a telas; usar unidades flexíveis, pontos de quebra e imagens adequadas; verificar navegação.         | Portal de serviços responsivo.           |
| 09 Networks       | Interpretar JSON; compreender pedidos e respostas, operações assíncronas, carregamento, erro e ausência de dados.    | Painel de informações da cidade.         |
| 10 Creator        | Planejar, construir, testar, justificar escolhas e melhorar um projeto integrado.                                    | Distrito autoral com página funcional.   |

## Projeto final

O jogador escolhe entre biblioteca, mercado, jardim ou centro cultural. A entrega é uma experiência web com estrutura significativa, layout adaptável, pelo menos uma interação JavaScript, estados claros e requisitos básicos de acessibilidade. Dados simulados são suficientes para praticar estados; uma integração externa é opcional.

A cidade autoral é uma representação da entrega, enquanto a página final é o artefato que demonstra aprendizagem. A possibilidade de exportar ou compartilhar esse projeto é proposta para uma etapa posterior de validação.

**10 / EXEMPLOS**

# Como uma missão acontece

Os exemplos abaixo estabelecem o padrão editorial e a forma de avaliar o comportamento, sem prescrever implementação ou trechos de código.

## Missão A — Uma biblioteca que todos entendem

Mundo 01. A biblioteca tem uma placa visualmente grande, mas os habitantes não conseguem identificar a organização da página. Objetivo: estruturar títulos, regiões e links com significado. O jogador escolhe elementos apropriados e testa a navegação. Sucesso: a hierarquia é coerente e os links têm descrição útil. Pista: tamanho visual e significado não são a mesma coisa. Transferência: reorganizar a página de um mercado.

## Missão B — A praça dos encontros

Mundo 04. Três espaços de convivência precisam se alinhar, mantendo distância consistente. Objetivo: organizar elementos em um eixo e controlar espaçamento. O jogador prevê o efeito, altera a regra na oficina e testa. Sucesso: os três itens ficam na direção solicitada, com espaçamento regular; uma variante estreita introduz quebra. Pista: qual eixo você precisa controlar? Transferência: organizar uma barra de serviços.

## Missão C — O farol que responde

Mundo 07. O farol precisa alternar entre ligado e desligado por um controle. Objetivo: relacionar evento, estado e atualização visual. Sucesso: cada ativação alterna o estado, o controle funciona por teclado e seu rótulo comunica o estado. Pista: o que deve mudar quando o evento ocorre? Transferência: criar um controle para abrir e fechar um painel.

## Missão D — A estação sem notícias

Mundo 09. Um painel recebe informações de uma fonte que pode falhar. Objetivo: lidar com carregamento, sucesso, vazio e erro. Sucesso: o jogador mostra mensagens adequadas para cada estado e permite tentar novamente. Pista: uma resposta vazia é diferente de uma falha. Transferência: adaptar o comportamento a uma lista de eventos.

> *Modelo editorial: contexto → objetivo → condição inicial → ação → evidências de sucesso → pistas → transferência. Cada desafio deve ter uma explicação de por que a solução funciona.*

**11 / EXPERIÊNCIA**

# Uma interface que ensina

A experiência principal se concentra em uma única missão de cada vez. O cenário não compete com o espaço de trabalho: ele representa o significado da ação, enquanto a oficina apresenta o exercício e uma prévia web utilizável.

<img src="img/silk-web/media/image4.png" style="width:6.7in;height:3.49357in" />

Figura 5. Wireframe conceitual da missão. A disposição, os controles e as dimensões serão testados; não é uma interface final.

## Jornada de telas

Entrada e escolha de idioma → introdução com Silk → diagnóstico opcional → mapa da cidade → seleção de mundo → missão → resultado comentado → revisão ou próxima missão. A oficina livre e o caderno de conceitos permanecem acessíveis sem abandonar a jornada.

## Acessibilidade desde o conceito

Navegação completa por teclado, foco visível, rótulos textuais, contraste adequado, tamanhos de texto ajustáveis, redução de movimento, som opcional e informação não dependente de cor. O mapa isométrico deve possuir alternativa em lista e as transformações devem ter descrição textual. A meta é avaliar aderência a WCAG 2.2 nível AA \[4\], sem alegar conformidade antes de auditoria.

**12 / AVALIAÇÃO**

# Como saber se o jogador aprendeu?

A aprendizagem deve ser medida por evidências de compreensão, não apenas por tempo de tela. As métricas propostas são hipóteses para avaliar tanto a qualidade pedagógica quanto a experiência de jogo.

| **Dimensão**         | **Evidência ou indicador**                                                      |
|----------------------|---------------------------------------------------------------------------------|
| Compreensão          | Explica ou prevê o efeito de uma alteração antes de testá-la.                   |
| Aplicação            | Conclui um desafio com objetivo verificável, inclusive por solução equivalente. |
| Transferência        | Resolve nova tarefa com o mesmo conceito sem exemplo idêntico.                  |
| Retenção             | Volta a aplicar o conceito em revisão posterior.                                |
| Usabilidade          | Conclui a primeira missão, entende mensagens e recupera erros.                  |
| Engajamento saudável | Retorna voluntariamente; sessões não dependem de punições ou pressão.           |

## Rubrica de projetos

| **Nível**         | **Descrição**                                                          |
|-------------------|------------------------------------------------------------------------|
| 0 — Em construção | Ainda não atende ao objetivo essencial.                                |
| 1 — Guiado        | Atende ao objetivo com apoio substancial.                              |
| 2 — Autônomo      | Atende ao objetivo em contexto novo e explica a escolha.               |
| 3 — Integrado     | Combina conceitos, testa condições alternativas e justifica melhorias. |

A rubrica é aplicada por competência. Para fins de avanço, os critérios essenciais devem ser demonstrados, com novas tentativas permitidas. Não se exige uma sintaxe única se outras soluções atendem aos critérios, exceto quando a missão explicitamente ensina um recurso específico.

Indicadores de produto: conclusão da primeira missão, abandono por etapa, uso de pistas, taxa de transferência e retorno para revisão. Coleta de dados, se adotada, deve ser transparente e mínima. Nenhuma meta numérica é apresentada como resultado já obtido.

**13 / PRODUTO**

# Escopo e caminho de validação

Silk.web deve nascer pequeno o suficiente para testar sua ideia central: aprender a construir uma experiência web ao transformar uma cidade. Os dez mundos compõem a visão de produto, não o compromisso de um primeiro lançamento.

| **Etapa**               | **Escopo proposto**                                                   | **Critério de passagem**                                                |
|-------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------------------|
| Protótipo conceitual    | Uma missão HTML e uma de CSS; mapa parcial, Silk, oficina e feedback. | Pessoas entendem o objetivo e a relação entre página e cidade.          |
| Fatia vertical          | Um mundo curto completo, revisão e uma interação JS demonstrativa.    | O ciclo de jogo se sustenta e há evidência de transferência.            |
| Primeira versão pública | Mundos 01–05, com uma amostra de JavaScript claramente indicada.      | Conteúdo revisado, navegação acessível e problemas críticos resolvidos. |
| Visão completa          | Mundos 06–10, projetos, revisão expandida e idiomas.                  | Validação pedagógica e experiência integrada.                           |

## Riscos de design

| **Risco**                    | **Resposta conceitual**                                       |
|------------------------------|---------------------------------------------------------------|
| Metáfora esconde o conceito  | Sempre mostrar a prévia real e explicar a correspondência.    |
| Arte sobrecarrega a atenção  | Cenário calmo, redução de movimento e oficina prioritária.    |
| Gamificação substitui estudo | Selos dependem de aplicação e transferência.                  |
| Escopo cresce demais         | Validar uma fatia completa antes de produzir todos os mundos. |

Proposta de distribuição: acesso gratuito e projeto aberto, alinhado ao espírito da coleção. Licença, governança comunitária e modelo de sustentabilidade ainda precisam de decisão explícita. O núcleo não depende de uma conta compartilhada com Coral.py nem de ranking.

**14 / REFERÊNCIAS**

# Referências e decisões em aberto

A direção conceitual é original, mas dialoga com práticas existentes de formação front-end e jogos educacionais. As referências informam escolhas, não autorizam copiar personagens, layouts ou materiais.

## Referências de conteúdo e design

\[1\] MDN Web Docs. MDN Curriculum — Core modules. https://developer.mozilla.org/en-US/curriculum/core/ — referência para organização de HTML, CSS, JavaScript e acessibilidade.

\[2\] Codepip. Games. https://codepip.com/games/ — referência para desafios de programação associados a mudanças visuais, especialmente Flexbox Froggy e Grid Garden.

\[3\] MDN Web Docs. Resources for educators. https://developer.mozilla.org/en-US/curriculum/resources-for-educators/ — referência para planejamento de objetivos de aprendizagem.

\[4\] W3C. Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/WCAG22/ — referência normativa para metas de acessibilidade.

Referências artísticas indicativas: Monument Valley (geometria e composição), Mini Motorways (clareza e simplicidade), Townscaper (construção modular). O documento utiliza ilustrações esquemáticas próprias, sem reproduzir ativos desses jogos.

## Decisões a validar

- Disponibilidade jurídica e comercial de Silk.web, identidade Code Fauna e nomes dos personagens; não foi realizada pesquisa de marca neste documento.

- Se a cidade deve ser persistente entre missões ou apresentar apenas transformações locais; o conceito propõe persistência como hipótese.

- Quantidade e duração de missões, valores de XP, critérios de domínio e idioma inicial a validar com jogadores.

- Qualidade da experiência móvel, exportação de projetos, contas e recursos comunitários; itens fora do compromisso inicial.

## Princípio de encerramento

Toda escolha futura deve responder a uma pergunta: ela torna mais claro para o jogador como a web funciona e aumenta sua capacidade de criar algo por conta própria? Se não, é uma candidata a simplificação.
