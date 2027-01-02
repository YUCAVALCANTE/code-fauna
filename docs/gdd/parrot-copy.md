> **Nota (02/01/2027):** o jogo foi publicado completo, com os 10 mundos, e entrou no portfólio oficial como o nº 53, na trilha Produto e design. Veja a [decisão 0061](../../decisoes/0061-parrot-copy-53o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção. O teste dos textos com leitores de verdade, previsto no texto, ainda não foi feito.

# Parrot.copy

*Say less. Mean it. Test it.*

Um jogo para aprender a escrever textos de tela que todo mundo entende.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

Na Cidade Balão, as placas falam difícil, os botões dizem “OK” para tudo e ninguém sabe se cancelou ou confirmou. O papagaio Parrot repetia o que ouvia, até perceber que repetir não é explicar. O jogador assume a revisão da cidade e reescreve botões, avisos, formulários e mensagens de erro, testando cada texto com quem vai usar.

**Área —** Escrita para interfaces e linguagem simples

**Posicionamento —** Studio, trilha Produto e design, depois de Morpho.ux

**Mascote e direção de arte —** Papagaio-verdadeiro (Amazona aestiva). História em quadrinhos: quadros, balões, retícula e letreiro.

**Público —** Pessoas de design, desenvolvimento, produto, atendimento e serviço público; quem escreve avisos, mensagens e formulários sem ser redator.

**Entrada —** Nenhum pré-requisito. Não é preciso saber desenhar nem programar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 10 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

O Morpho.ux ensina o caminho inteiro da experiência e trata de rótulos e erros de passagem. Só que o texto costuma ser a última coisa feita e a primeira que confunde. É também uma habilidade que qualquer pessoa usa no trabalho. No Brasil, a Lei 15.263/2025 passou a exigir linguagem simples na comunicação dos órgãos públicos com a população, o que deixa o assunto ainda mais útil.

## Limites de escopo

Não é curso de gramática, publicidade, redação para busca nem literatura. Não ensina persuasão que esconda informação. Não promete uma frase perfeita: o critério é a pessoa certa entender e conseguir agir.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Identificar o que a pessoa precisa saber e fazer em cada momento.

- Escrever botões, títulos, rótulos e ajuda que dispensem explicação.

- Escrever erros que digam o que houve e como resolver, sem culpar.

- Aplicar linguagem simples sem perder precisão.

- Manter tom, termos e padrões em um guia que outros consigam usar.

- Testar compreensão com pessoas e preparar o texto para tradução e leitor de tela.

## Universo narrativo

A cidade é uma revista em quadrinhos viva: quando um texto está errado, o quadro seguinte mostra a confusão que ele causou. Três atos: Balão (01–04), dizer o necessário; Página (05–07), acompanhar a pessoa do começo ao fim; Edição (08–10), manter, testar e publicar.

## Personagens

**Parrot, mascote e guia —** Papagaio-verdadeiro verde, de testa azul, rosto amarelo e lápis atrás da asa. Fala muito e está aprendendo a cortar. Quando erra, o balão dele amassa. Pergunta: “se você lesse só isto, o que faria?”.

**Seu Protocolo —** Tatu do balcão da prefeitura. Acha que texto difícil parece sério, e tem medo real de ser impreciso.

**Lia —** Cutia que usa os serviços da cidade com pressa, celular rachado e internet ruim. É a leitora.

**Dona Vírgula —** Garça editora. Corta sem dó e sempre explica o corte.

## Direção de arte

Quadrinhos de traço vivo, com tinta preta irregular, retícula de pontos, cores levemente fora de registro e papel de jornal. O espaço entre quadros é usado para contar tempo. Os balões mudam de forma conforme o tom. As telas de aplicativo dentro da história são limpas e realistas, para que o texto seja lido como seria na vida.

O mapa é uma página dupla. Mundo novo está a lápis; em andamento, em tinta preta; concluído, colorido. Paleta: verde, amarelo, azul, coral, preto e creme.

**A arte ensina —** O balão tem tamanho fixo: se não coube, sobrou palavra. A consequência aparece no quadro seguinte, o que liga texto a ação. O jogo avisa que, na tela de verdade, a pessoa pode ampliar a letra e o balão precisa crescer.

**Diferença para os vizinhos —** Meerkat.bot é serigrafia em camadas; Turtle.geo é cordel entalhado; Cheetah.go (proposta) é cartaz único. Aqui há sequência, balão e ritmo de página.

**A espécie —** O papagaio-verdadeiro vive no Brasil e é um dos alvos do tráfico de animais. Uma página explica como denunciar e por que não comprar.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Morpho.ux —** Pesquisa, estrutura e desenho da interface. Aqui a tela existe e o problema está no que ela diz.

**Bat.a11y (proposta) —** Acesso técnico. O mundo 07 trata do texto alternativo como escrita, e Bat mostra como ele chega à pessoa.

**Chameleon.product —** Decidir o que o produto faz.

**Lynx.ai —** Uso crítico de IA, inclusive para rascunhar textos.

**Armadillo.ts e Silk.web —** Construção da interface.

# 3. Mecânicas e ciclo de jogo

## Interação central

Cada missão é uma tira de três ou quatro quadros. O jogador vê a situação, escreve ou escolhe o texto da tela, e a tira segue com o que Lia entendeu e fez. Textos diferentes levam a finais diferentes.

Uma régua mostra comprimento, palavras difíceis e termos que mudaram de nome, mas não dá nota: serve de alerta. A avaliação do texto livre combina itens verificáveis (diz o que aconteceu, diz o próximo passo, usa o mesmo termo) com comparação guiada entre a versão do jogador e exemplos comentados.

## Ciclo de uma missão

**1.** Ver quem lê, onde está e o que quer fazer.

**2.** Prever o que a pessoa vai entender do texto atual.

**3.** Escrever a nova versão e cortar.

**4.** Rodar a tira e observar a ação de Lia.

**5.** Ajustar, comparar com alternativas e explicar a escolha.

## Tipos de atividade

**Cortar —** Tirar palavras sem tirar informação.

**Nomear —** Escolher o rótulo que as pessoas usam.

**Reescrever —** Transformar um aviso em algo que se possa cumprir.

**Ordenar —** Pôr primeiro o que decide a ação.

**Testar —** Perguntar sem entregar a resposta e ler o resultado.

## Feedback e progressão

O retorno separa quatro situações: falta informação, sobra texto, a ação está ambígua e o tom não combina com o momento. Textos corretos fora do modelo são aceitos; quando a conferência automática não tem certeza, ela diz isso. A primeira vitória vem em até dois minutos: trocar um “OK” por um verbo.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Quadros, balões e onomatopeias para montar tiras próprias, e um guia de escrita pessoal, exportável. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–05

## 01. Balloon

**Conteúdo —** Leitor, contexto, objetivo, ação; verbo no botão; uma ideia por vez.

**Missão —** Trocar os “OK” da cidade.

**Aceite —** Botão compreensível lido fora da tela.

## 02. Eraser

**Conteúdo —** Cortar, ordem direta, voz ativa, palavra comum, frase curta, precisão.

**Missão —** Reduzir o aviso do Seu Protocolo sem mudar a regra.

**Aceite —** Obrigação, prazo e exceção preservados.

## 03. Labels

**Conteúdo —** Rótulos, termos, siglas, consistência, menus, resultados de busca.

**Missão —** Descobrir por que ninguém acha a segunda via.

**Aceite —** Mesmo conceito com o mesmo nome em toda parte.

## 04. Form

**Conteúdo —** Pergunta, ajuda, exemplo, campo opcional, formato, privacidade e motivo do pedido.

**Missão —** Reescrever a inscrição que todos abandonam.

**Aceite —** Pessoa sabe o que pôr e por que se pede.

## 05. Oops

**Conteúdo —** Erros: o que houve, o que fazer, sem culpa, sem código sozinho, prevenção.

**Missão —** Transformar “erro 422” em ajuda.

**Aceite —** Causa e saída claras; dado digitado não se perde.

# 5. Currículo e mundos 06–10

## 06. Moments

**Conteúdo —** Tela vazia, espera, sucesso, confirmação, ação irreversível, notificação e silêncio.

**Missão —** Impedir que alguém apague tudo sem querer.

**Aceite —** Consequência dita antes; alternativas sem ambiguidade.

## 07. Voice

**Conteúdo —** Voz e tom, assunto sensível, gênero e inclusão, texto alternativo, título e link para leitor de tela.

**Missão —** Dar uma notícia ruim com respeito.

**Aceite —** Tom ajustado ao momento; link compreensível isolado.

## 08. Honest

**Conteúdo —** Consentimento, preço, cancelamento, urgência falsa, culpa e padrão enganoso.

**Missão —** Tirar a armadilha de uma tela de assinatura.

**Aceite —** Escolhas com o mesmo destaque e informação essencial visível.

## 09. Second Edition

**Conteúdo —** Guia de escrita, glossário, variáveis, plural, espaço para tradução, inglês e português, teste de compreensão.

**Missão —** Fazer cinco pessoas escreverem com uma voz só.

**Aceite —** Regra usável por outra pessoa e texto que aceita idioma maior.

## 10. Front Page

**Conteúdo —** Projeto final: reescrever um serviço completo.

**Missão —** Publicar a edição especial da cidade.

**Aceite —** Antes e depois testados, com guia e decisões justificadas.

# 6. Missão de referência e projeto final

## Cancelar o cancelamento

Lia quer encerrar uma assinatura. A tela pergunta:

> Tem certeza de que deseja cancelar?
>
> [ Cancelar ]  [ OK ]

Ela toca em “Cancelar” e, no mês seguinte, é cobrada.

**1.** Escrever o que cada botão faz, sem ver a resposta. Pedir o mesmo a outra pessoa.

**2.** Localizar a causa: “cancelar” é, ao mesmo tempo, a ação pedida e o nome costumeiro do botão que desiste dela.

**3.** Descartar o conserto fácil de trocar para “Sim” e “Não”: quem só lê os botões continua sem saber, e um leitor de tela pode anunciar o botão sozinho.

**4.** Reescrever com o objeto e a consequência:

> Encerrar assinatura?
>
> Você poderá usar até 30 de janeiro. Depois disso, não haverá nova cobrança.
>
> [ Manter assinatura ]  [ Encerrar assinatura ]

**5.** Conferir se a tela seguinte usa a mesma palavra e confirma a data.

**Critério de conclusão —** Cada botão faz sentido sozinho, a consequência aparece antes da ação e nenhuma das escolhas é escondida ou envergonha a pessoa.

**Transferência —** Em um formulário, aparece “Erro 422: dados inválidos” depois que Lia digita o CPF com uma letra. Trocar os botões não ajuda. Falta dizer qual campo, o que houve e como corrigir: “O CPF tem 11 números. Confira o que foi digitado.”

## Projeto final: Edição especial

Escolher um serviço pequeno, fictício ou público, e reescrever o percurso inteiro: entrada, formulário, erro, espera, confirmação e uma mensagem difícil. Entregar antes e depois, um guia de uma página com voz, termos e exemplos, uma versão curta em inglês e o resultado de um teste de compreensão com três pessoas ou com os registros fornecidos. No meio do trabalho, uma regra do serviço muda.

## Rubrica de avaliação (proposta)

- Clareza: a pessoa sabe o que houve e o que fazer (35%).

- Precisão e honestidade (25%).

- Consistência, tom e guia (20%).

- Teste e resposta ao que foi observado (20%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a prancheta (tira), a mesa de corte, a banca (testes de compreensão), o glossário e o guia. No celular, os quadros são lidos um a um, de cima para baixo.

## Acessibilidade e localização

Cada quadro tem descrição e a tira tem roteiro em texto; balões aceitam letra grande sem cortar; nenhuma missão depende de sotaque, som ou trocadilho. Erros de digitação do jogador não descontam nota quando o sentido está claro.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 10 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Tiras com ramificações escritas e revisadas, no navegador, sem conta e sem servidor. A conferência do texto livre usa regras simples e visíveis; não há IA julgando a escrita, para evitar custo, envio de dados e nota sem explicação.

O português e o inglês **não** são tradução um do outro: ambiguidades como a de “cancelar” mudam entre as línguas, e cada missão precisa de um caso que funcione em cada uma. Isso aumenta o trabalho de conteúdo e deve entrar no planejamento.

## Etapas do produto

**MVP —** Mundos 01–05, do botão à mensagem de erro.

**Expansão —** Mundos 06–08, com momentos críticos e honestidade; depois 09 e 10, com guia e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Cada texto de referência foi testado com pelo menos cinco pessoas de perfis diferentes.

- A conferência aceita um conjunto de respostas boas e variadas e recusa respostas curtas que omitem informação.

- Os textos da própria interface seguem o que o jogo ensina.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Correção automática injusta; virar lista de regras; humor que envelhece; duas línguas dobrarem o esforço. Mitigar com itens verificáveis, exemplos comentados, avaliação pelo resultado na tira e lotes pequenos.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Lei de linguagem simples, guias públicos de escrita, diretrizes de acessibilidade do W3C, estudos de compreensão e guias abertos de estilo.

Conferido em 29/12/2026:

- Lei 15.263, de 14 de novembro de 2025, que institui a Política Nacional de Linguagem Simples para os órgãos públicos. Recomenda ordem direta, frases curtas, palavras comuns, informação principal no início e teste com o público: planalto.gov.br

A conferir antes da produção: normas técnicas de linguagem simples, situação de conservação da espécie e canais de denúncia de tráfico.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram aprovados pelo autor em 29/12/2026. “Parrot” também é nome de uma fabricante de drones e de um sistema operacional; pesquisar marca antes de página pública. Falta o autor confirmar a escrita separada para cada idioma, que é a decisão mais cara deste documento. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
