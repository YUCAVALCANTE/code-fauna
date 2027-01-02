> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 52, na trilha Inteligência artificial. Veja a [decisão 0060](../../decisoes/0060-lyrebird-nlp-52o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Lyrebird.nlp

*Hear it. Count it. Mean it.*

Um jogo para aprender processamento de linguagem natural (NLP) e text mining: tokenização, TF-IDF, Naive Bayes, análise de sentimento, LDA, Word2Vec e BERT.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

A Tipografia Eco recebe milhares de cartas, reclamações e bilhetes, e ninguém dá conta de ler tudo. A ave-lira Lyrebird imita qualquer frase com perfeição, sem entender nenhuma, e quer mudar isso. O jogador monta, letra por letra, os programas que limpam, contam, comparam, classificam e resumem textos, sabendo sempre o que se perdeu no caminho.

**Área —** Processamento de linguagem natural e mineração de textos em Python

**Algoritmos e ferramentas pelo nome —** Expressões regulares, tokenização, BPE, stemming e lematização, bag of words, n-gramas, TF-IDF, similaridade de cosseno, Naive Bayes, regressão logística, SVM, análise de sentimento, reconhecimento de entidades (NER), LDA e NMF, Word2Vec, GloVe, FastText, BERT e BERTimbau; NLTK, spaCy, scikit-learn e Hugging Face Transformers.

**Posicionamento —** Core, trilha Inteligência artificial

**Mascote e direção de arte —** Ave-lira (Menura novaehollandiae). Tipos móveis: letras de metal e madeira, tinta, prensa e papel.

**Público —** Pessoas de dados, atendimento, pesquisa, jornalismo e direito que têm textos demais para ler; estudantes de computação, letras e ciências sociais.

**Entrada —** Python básico, com textos, listas e dicionários. Um teste curto de entrada, sem cadeado, indica o Coral.py a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Texto é o dado mais comum no trabalho e o menos aproveitado: avaliações, chamados, prontuários, contratos. O Axolotl.dl ensina redes recorrentes e transformers, e o Meerkat.bot usa modelos prontos para montar assistentes. Nenhum ensina o que vem antes e resolve boa parte dos casos: limpar, contar, classificar e medir.

## Limites de escopo

Não ensina a treinar grandes modelos de linguagem, não cobre reconhecimento de voz e não é curso de linguística. O português do Brasil é a língua principal dos exemplos, e não um apêndice. Nenhum material de curso de terceiros é copiado: textos, bases e exercícios são próprios ou de licença aberta.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Preparar textos sabendo o que cada limpeza apaga.

- Representar textos com contagem, TF-IDF e vetores densos, e escolher entre eles.

- Treinar e avaliar classificadores, começando pelo mais simples.

- Extrair entidades, temas e padrões, sem tratar tema automático como verdade.

- Usar um modelo BERT pronto e decidir quando ele compensa.

- Encontrar viés, vazamento de resposta e dados pessoais em uma base de textos.

## Universo narrativo

A tipografia atende uma cidade inteira: a feira reclama, o hospital registra, o jornal pergunta. Quatro atos: Letra (01–03), preparar; Linha (04–06), contar e classificar; Página (07–09), encontrar sentido; Edição (10–12), modelos modernos, cuidado e entrega. As decisões de limpeza do começo ainda mudam o resultado do fim.

## Personagens

**Lyrebird, mascote e guia —** Ave-lira castanha, de cauda comprida em forma de lira, com pontas de pena manchadas de tinta. Repete frases inteiras, inclusive as erradas. Pergunta: “eu repeti ou entendi?”.

**Dona Caixa-Alta —** Coruja tipógrafa. Guarda cada letra no lugar e exige que o original nunca seja jogado fora.

**Bento —** Tatu do balcão, que lê as cartas de verdade. Sabe quando “ótimo” é ironia.

**Os Erros de Revisão —** Pequenos tipos fora do lugar que passeiam pela página: acento perdido, gíria, emoji, abreviação. Não são inimigos; são língua viva.

## Direção de arte

Composição tipográfica: letras de chumbo e madeira gasta, tinta irregular, papel com marca da pressão, fios e vinhetas de metal. As figuras são montadas com letras e ornamentos. Palavras em exercício aparecem em texto digital liso, sem textura.

O mapa é uma grande fôrma de impressão. Mundo novo tem as gavetas fechadas; em andamento, a composição espelhada; concluído, a folha impressa. Paleta: preto de tinta, papel, vermelho de impressão, metal e madeira.

**A arte ensina —** Cada tipo é um símbolo de um conjunto finito, como o vocabulário de um modelo. A gaveta com mais peças mostra as letras mais usadas. O jogo avisa que juntar tipos forma palavras, e não sentido.

**Diferença para os vizinhos —** Meerkat.bot é serigrafia; Turtle.geo é xilogravura de cordel; Parrot.copy (proposta) é quadrinho. Aqui a unidade é a letra física, com relevo e encaixe.

**A espécie —** A ave-lira vive no sudeste da Austrália e imita outras aves e sons do ambiente. Uma página traz gravações com licença e transcrição.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Axolotl.dl —** Como redes neurais, LSTM e transformers funcionam por dentro. Aqui o BERT chega treinado e é usado e avaliado.

**Meerkat.bot —** Assistentes, busca com geração e agentes. Aqui a tarefa é analisar textos.

**Raccoon.ml —** Classificação e avaliação em geral, retomadas no contexto de texto.

**Starling.vec (proposta) —** Busca rápida em muitos vetores. Aqui os vetores são criados e interpretados.

**Parrot.copy (proposta) —** Escrever para pessoas. **Elephant.gov** aprofunda privacidade.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada mostra o mesmo texto em três estados: original, preparado e em números. Cada etapa do código move os tipos e deixa na mesa o que foi retirado. Um clique em um resultado volta à frase original.

Todo classificador vem com a gaveta dos erros: os textos que ele errou, para ler um a um. A missão só termina depois que o jogador lê alguns e muda alguma coisa por causa deles.

## Ciclo de uma missão

**1.** Ler dez textos de verdade antes de programar.

**2.** Prever o que o método simples vai errar.

**3.** Preparar, representar ou classificar.

**4.** Medir e abrir a gaveta dos erros.

**5.** Mudar uma coisa, comparar e registrar o que se perdeu.

## Tipos de atividade

**Compor —** Montar a sequência de preparação.

**Contar —** Calcular um TF-IDF pequeno à mão e conferir no código.

**Classificar —** Treinar e escolher o limiar pelo custo do erro.

**Ler os erros —** Agrupar falhas por causa.

**Rotular —** Anotar textos e medir quanto duas pessoas concordam.

## Feedback e progressão

O retorno separa quatro situações: preparação que apagou informação, medida errada para o caso, resposta vazada para o treino e conclusão maior que os dados. A primeira vitória vem em até dois minutos: descobrir a palavra que mais aparece nas reclamações da feira.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Letras, vinhetas e papéis para compor cartazes próprios, e um caderno de receitas de texto, exportável. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Type Case

**Conteúdo —** Texto como dado, codificação, acentos, emoji, maiúsculas, expressões regulares.

**Missão —** Recuperar cartas com letras quebradas.

**Aceite —** Original preservado e regra testada em casos estranhos.

## 02. Composing

**Conteúdo —** Tokenização por palavra e por pedaço (BPE), frase, stopwords, stemming, lematização.

**Missão —** Descobrir que limpeza estragou o sentido.

**Aceite —** Perda de cada etapa explicada com exemplo.

## 03. Proof

**Conteúdo —** Contagem, frequência, n-gramas, bag of words, nuvem de palavras e seus limites.

**Missão —** Achar as reclamações que se repetem.

**Aceite —** Contagem comparada por tamanho de texto.

## 04. Weight

**Conteúdo —** TF-IDF, similaridade de cosseno, busca por palavras, palavras-chave.

**Missão —** Encontrar cartas parecidas com a de hoje.

**Aceite —** Cálculo pequeno feito à mão e conferido.

## 05. Sorting

**Conteúdo —** Naive Bayes, regressão logística, SVM linear, treino e teste, precisão, revocação e F1.

**Missão —** Mandar cada carta para o setor certo.

**Aceite —** Método simples como referência; erro caro priorizado.

## 06. Mood

**Conteúdo —** Análise de sentimento, dicionário e modelo, negação, ironia, nota e texto que discordam.

**Missão —** Medir a satisfação sem cair no “não gostei”.

**Aceite —** Negação tratada; ironia declarada como limite.

# 5. Currículo e mundos 07–12

## 07. Names

**Conteúdo —** Entidades (NER), regras, padrões, relações simples, anonimização.

**Missão —** Tirar dados pessoais antes de publicar as cartas.

**Aceite —** Falhas de anonimização procuradas de propósito.

## 08. Drawers

**Conteúdo —** Temas com LDA e NMF, agrupamento, número de temas, nome dado por pessoa.

**Missão —** Organizar cinco anos de cartas.

**Aceite —** Tema conferido em textos lidos, e não só em palavras.

## 09. Neighbours

**Conteúdo —** Word2Vec, GloVe, FastText, vetores de frase, contexto, analogias e viés.

**Missão —** Descobrir por que “banco” tem dois vizinhos diferentes.

**Aceite —** Limite de um vetor por palavra explicado.

## 10. Masks

**Conteúdo —** BERT e BERTimbau, atenção em conceito, palavra mascarada, uso pronto, ajuste fino, custo.

**Missão —** Decidir se o modelo grande vale a troca.

**Aceite —** Ganho comparado ao TF-IDF, com tempo e memória.

## 11. Margins

**Conteúdo —** Rótulos, concordância, desbalanceamento, vazamento, variação regional, viés, privacidade, licença e textos gerados por IA.

**Missão —** Descobrir por que o classificador trata mal um bairro.

**Aceite —** Resultado aberto por grupo e correção proposta.

## 12. Front Page

**Conteúdo —** Projeto final: de textos brutos a uma decisão.

**Missão —** Publicar a edição que responde à cidade.

**Aceite —** Processo reproduzível, erros lidos, limite e privacidade tratados.

# 6. Missão de referência e projeto final

## A carta que virou elogio

Uma cliente escreveu: “Não gostei do atendimento.” O painel marcou como elogio. O código segue uma receita comum: passar para minúsculas, tirar pontuação e remover stopwords, as palavras muito frequentes.

**1.** Prever o que sobra da frase depois de cada etapa.

**2.** Abrir a mesa: depois da limpeza restam “gostei” e “atendimento”. A palavra “não” estava na lista de stopwords em português, e foi embora.

**3.** Descartar a explicação fácil de que “o modelo é fraco”. Nenhum modelo consegue usar o que foi apagado antes dele.

**4.** Tirar “não” da lista, junto com outras palavras que mudam o sentido, e usar pares de palavras, para que “não gostei” conte como uma unidade.

**5.** Medir de novo só nas frases com negação e ler os erros que ficaram.

**Critério de conclusão —** As frases com negação do teste melhoram sem piorar as demais, e o jogador explica por que uma receita pronta de limpeza é uma decisão, e não um detalhe.

**Transferência —** Outro classificador acerta quase tudo, inclusive textos vazios de opinião. Mexer nas stopwords não ajuda. Cada carta traz o nome do setor no rodapé, e o modelo aprendeu a ler o rodapé: a resposta vazou para dentro da pergunta.

## Projeto final: A edição da cidade

Escolher uma coleção de textos com licença aberta ou própria, sem dados pessoais, e uma decisão a apoiar. Entregar preparação justificada, método simples como referência, um segundo método, medida por grupo, vinte erros lidos e agrupados, e uma página para quem decide. No meio do projeto chegam textos de outra origem, com outro jeito de escrever.

## Rubrica de avaliação (proposta)

- Preparação e representação justificadas (30%).

- Modelo, comparação e medida adequada (30%).

- Leitura dos erros, viés e privacidade (25%).

- Decisão e clareza para quem não é da área (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a caixa de tipos, a prensa (código), a gaveta dos erros, o varal de folhas e o glossário. No celular, os três estados do texto alternam com um toque.

## Acessibilidade e localização

Destaques em texto têm rótulo falado, além de cor; mapas de palavras têm lista equivalente; ornamentos feitos de letras são ignorados por leitor de tela e têm descrição; textos sensíveis são avisados antes.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção. A versão conferida traz scikit-learn e NLTK; spaCy, gensim e PyTorch não fazem parte dela. Assim, contagem, TF-IDF, classificadores e NMF rodam de verdade, e o Word2Vec usa vetores prontos e reduzidos, com treino didático em escala pequena.

Para o BERT há dois caminhos a medir: um modelo pequeno executado no navegador em outro motor, ou respostas pré-calculadas e identificadas como tal. As bibliotecas completas ficam no caderno.

**Caderno no Google Colab —** Os mundos 08, 09 e 10 terminam com um caderno que usa gensim, spaCy e o BERTimbau de verdade, com um ajuste fino pequeno. O caderno abre pelo botão “Abrir no Google Colab” ou é baixado como .ipynb, para quem prefere o próprio computador ou não quer conta Google. É um complemento: missões, projeto final e certificado não dependem dele, e o progresso não é enviado ao Google. O jogo avisa antes de sair da página que o serviço é de outra empresa, que o uso gratuito tem limites variáveis e que o trabalho precisa ser salvo. Nenhum texto com dado pessoal deve ser enviado ao caderno, e isso retoma o mundo 07.

## Etapas do produto

**MVP —** Mundos 01–06, da letra ao sentimento.

**Expansão —** Mundos 07–09, com entidades, temas e vetores; depois 10–12, com BERT, cuidado e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Exemplos em português escritos ou revisados por pessoas de regiões diferentes.

- Cada resultado do jogo é reproduzido fora dele com as bibliotecas oficiais.

- Nenhum texto contém dado pessoal real.

- Cada caderno roda do começo ao fim em uma sessão nova do Colab gratuito, com versões fixadas, e é testado de novo a cada revisão do jogo.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Virar lista de bibliotecas; inglês dominar os exemplos; BERT pesado demais; reforçar preconceito presente nos textos. Mitigar com leitura obrigatória de exemplos, base própria em português, alternativa pré-calculada e o mundo 11.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Documentação de scikit-learn, NLTK, spaCy e Hugging Face, artigos originais de TF-IDF, LDA, Word2Vec e BERT, e anais de processamento do português.

Conferido em 29/12/2026:

- Google Colab: gratuito, sem garantia de recursos, com sessões de até 12 horas no uso gratuito e placa de vídeo sujeita a disponibilidade: research.google.com/colaboratory/faq.html

- Pyodide 314.0.8: traz scikit-learn 1.8.0 e NLTK 3.9.4; não traz gensim, spaCy nem PyTorch. Conferido na lista de pacotes da própria versão.

- “Não” faz parte da lista de stopwords em português do NLTK: conferido no arquivo do projeto nltk_data.

- Modelos para o português: BERTimbau, Albertina e NorBERTo, este baseado em ModernBERT e publicado em 2026: aclanthology.org/2026.propor-1.18

A conferir antes da produção: licença de cada modelo e base, e o tamanho de um BERT pequeno no celular.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram propostos em 29/12/2026 e incluídos na lista a pedido do autor. O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
