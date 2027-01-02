> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 54, na trilha Inteligência artificial. Veja a [decisão 0062](../../decisoes/0062-magpie-rec-54o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Magpie.rec

*Listen. Suggest. Leave room.*

Um jogo para aprender sistemas de recomendação: filtragem colaborativa, Apriori, SVD, ALS, BPR e modelos de duas torres.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

A loja Lado B tem discos demais e fregueses indecisos. A pega Magpie tem fama de só gostar do que brilha, e a loja sofre do mesmo mal: recomenda sempre os mesmos sucessos. O jogador constrói o “você também pode gostar”, do balcão às notas de milhares de ouvintes, e descobre que acertar o óbvio é fácil; difícil é ser útil, justo e dar espaço ao que ninguém conhece.

**Área —** Sistemas de recomendação e ordenação personalizada em Python

**Algoritmos e ferramentas pelo nome —** Mais populares, regras de associação e Apriori, filtragem por conteúdo, filtragem colaborativa por usuário e por item, KNN, similaridade de cosseno, fatoração de matrizes, SVD, ALS, BPR, máquinas de fatoração, modelo de duas torres (two-tower), recomendação sequencial (SASRec), bandits, Thompson Sampling; medidas precision@k, recall@k, NDCG e MAP; Surprise e implicit.

**Posicionamento —** Core, trilha Inteligência artificial

**Mascote e direção de arte —** Pega-rabuda (Pica pica). Capas de disco de vinil: composição quadrada, tipografia grande, cor forte e desgaste de uso.

**Público —** Pessoas de dados, produto, comércio, mídia e back-end; estudantes de computação; quem quer entender por que aparece o que aparece na própria tela.

**Entrada —** Python básico, médias e tabelas. Um teste curto de entrada, sem cadeado, indica o Coral.py a quem precisar. Raccoon.ml ajuda do mundo 06 em diante.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Recomendação está em loja, música, vídeo, notícia e vaga de emprego, e a coleção quase só a cita. É um dos usos de IA que mais mexem com o dia a dia e um dos menos explicados. O tema junta algoritmo, produto e responsabilidade, e permite aprender com algo que todo mundo já viveu.

## Limites de escopo

Não ensina a prender a atenção das pessoas nem a burlar plataformas. Não revela nem finge conhecer o funcionamento interno de empresas. Publicidade segmentada é citada como fronteira. Artistas, discos e ouvintes são fictícios.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Distinguir nota, clique, compra e silêncio como sinais.

- Construir uma lista popular, uma por conteúdo e uma colaborativa, e saber quando usar cada uma.

- Explicar fatoração de matrizes sem decorar a fórmula.

- Avaliar ordenação com medidas certas e sem vazar o futuro.

- Lidar com quem acabou de chegar e com item novo.

- Medir diversidade, concentração, bolha e tratamento desigual.

## Universo narrativo

A loja cresce de um balcão a uma cidade inteira de ouvintes. Quatro atos, como um disco: Lado A (01–03), conhecer; Faixa (04–06), aprender com muitos; Lado B (07–10), servir bem e com cuidado; Bis (11–12), experimentar e entregar. O que a loja mostra hoje vira o dado de amanhã.

## Personagens

**Magpie, mascote e guia —** Pega de plumagem preta e branca, brilho azul-esverdeado e cauda comprida. Curiosa e muito desconfiada do que é novo. Pergunta: “ela gostou, ou só estava na vitrine?”.

**Vera Vinil —** Texugo dona da loja, que recomenda de memória e acerta muito com quem conhece.

**Juca —** Camundongo que gosta de um gênero só, até ouvir outro.

**A Banda da Garagem —** Trio de sapos que nunca aparece na lista. Mostra o lado de quem é recomendado.

## Direção de arte

Capas quadradas de disco, com fotografia recortada, blocos de cor, letras grandes, círculo do selo, plástico gasto e canto amassado. Cada mundo tem uma capa e um encarte. Nada imita capa ou logotipo real.

O mapa é a caixa de discos, folheada com os dedos. Mundo novo está em envelope branco; em andamento, só com a capa; concluído, com o disco à mostra. Paleta por mundo, com três cores, sobre preto de vinil.

**A arte ensina —** Os discos da frente da caixa são os que todos veem, e os do fundo só vendem se alguém os mostrar: é o efeito da posição. O jogo avisa que vender muito na frente não prova que o disco é melhor.

**Diferença para os vizinhos —** Cheetah.go (proposta) é cartaz art déco; Lynx.ai é estúdio editorial; Meerkat.bot é serigrafia. Aqui há objeto quadrado, gasto e folheável, com linguagem de música.

**A espécie —** A fama de colecionar brilho não se confirmou: em um estudo de 2014, as pegas tocaram objetos brilhantes duas vezes em 64 testes e mostraram receio do que era novo. O mito vira lição: uma crença repetida também recomenda errado.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Raccoon.ml —** Aprendizado de máquina em geral. **Starling.vec (proposta)** acha vizinhos rápido em muitos vetores; aqui eles viram sugestão.

**Rat.rl (proposta) —** Aprendizado por reforço. O mundo 10 usa um bandit simples e encaminha.

**Chameleon.product —** Objetivo e experimento de produto.

**Elephant.gov e Lynx.ai —** Governança e uso crítico de IA.

**Mole.sql —** Consultas que alimentam o sistema.

# 3. Mecânicas e ciclo de jogo

## Interação central

O jogador monta a vitrine de um freguês com dez lugares. Três painéis mostram a consequência: o que ele escolheu, o que a loja aprendeu e quem nunca apareceu. Ao avançar uma semana, os cliques gerados pela própria vitrine voltam como dados.

Uma lista popular serve sempre de referência. Todo método precisa vencê-la em alguma coisa que importe e mostrar o que piorou.

## Ciclo de uma missão

**1.** Conhecer o freguês e o objetivo da vitrine.

**2.** Prever o que o método vai sugerir.

**3.** Construir ou ajustar.

**4.** Avaliar com dados do passado e com uma semana simulada.

**5.** Conferir quem ficou de fora e decidir.

## Tipos de atividade

**Calcular vizinhos —** Medir gostos parecidos à mão e em código.

**Montar a vitrine —** Equilibrar acerto, novidade e variedade.

**Auditar —** Descobrir por que algo foi sugerido.

**Começar do zero —** Atender quem não tem histórico.

**Explicar —** Dizer ao freguês o motivo da sugestão, sem inventar.

## Feedback e progressão

O retorno separa quatro situações: conta errada, sinal mal interpretado, avaliação enganosa e vitrine que prejudica alguém. A primeira vitória vem em até dois minutos: sugerir um disco a partir de outro.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Fotos, letras e selos para criar capas próprias, e uma coletânea pessoal com os métodos aprendidos. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Counter

**Conteúdo —** Item, usuário, contexto, sinal explícito e implícito, lista popular, objetivo.

**Missão —** Montar a primeira vitrine.

**Aceite —** Silêncio não tratado como “não gostou”.

## 02. Pairs

**Conteúdo —** Regras de associação, suporte, confiança, lift, Apriori.

**Missão —** Descobrir o que combina de verdade no caixa.

**Aceite —** Coincidência com o mais vendido descartada.

## 03. Liner Notes

**Conteúdo —** Filtragem por conteúdo, atributos, TF-IDF, perfil e excesso de semelhança.

**Missão —** Sugerir um disco pela descrição.

**Aceite —** Limite da repetição mostrado.

## 04. Neighbours

**Conteúdo —** Filtragem colaborativa por usuário e por item, KNN, cosseno, nota média.

**Missão —** Encontrar ouvintes com gosto parecido.

**Aceite —** Diferença de rigor entre pessoas corrigida.

## 05. Hidden Grooves

**Conteúdo —** Fatoração de matrizes, fatores latentes, SVD, ALS, regularização.

**Missão —** Preencher a tabela cheia de buracos.

**Aceite —** Fator interpretado com cautela.

## 06. Order

**Conteúdo —** Ordenar em vez de prever nota, BPR, negativos, precision@k, recall@k, NDCG, corte no tempo.

**Missão —** Decidir os dez lugares da vitrine.

**Aceite —** Medida ligada à posição; futuro não usado.

# 5. Currículo e mundos 07–12

## 07. First Visit

**Conteúdo —** Início frio de pessoa e item, perguntas, conteúdo, sistema híbrido.

**Missão —** Atender quem entrou agora e lançar a Banda da Garagem.

**Aceite —** Plano para os dois casos.

## 08. Two Towers

**Conteúdo —** Busca de candidatos e ordenação, duas torres, sequência, SASRec, vizinhos aproximados, tempo de resposta.

**Missão —** Atender a cidade inteira em um piscar.

**Aceite —** Etapas separadas, com o que cada uma perde.

## 09. Echo Chamber

**Conteúdo —** Popularidade, posição, bolha, diversidade, novidade, justiça para quem cria, retorno dos próprios dados.

**Missão —** Descobrir por que a loja ficou igual em seis semanas.

**Aceite —** Concentração medida e correção testada.

## 10. Test Press

**Conteúdo —** Experimento, bandits, Thompson Sampling, limite do teste com dados antigos.

**Missão —** Testar uma vitrine sem estragar o sábado.

**Aceite —** Conclusão proporcional ao teste.

## 11. Consent

**Conteúdo —** Privacidade, preferência sensível, explicação, controle, criança, manipulação e lei.

**Missão —** Dar ao Juca o botão que falta.

**Aceite —** Motivo verdadeiro e opção de corrigir ou sair.

## 12. Encore

**Conteúdo —** Projeto final: um recomendador completo e honesto.

**Missão —** Lançar a nova vitrine da Lado B.

**Aceite —** Comparação com a lista popular, impacto e limites defendidos.

# 6. Missão de referência e projeto final

## Quem compra café também leva pão

O armazém ao lado pede ajuda. Em 1.000 compras, o sistema encontrou: “82% de quem leva café também leva pão. Vamos sugerir pão a quem compra café!”

- Pão aparece em 800 compras; café, em 100; os dois juntos, em 82.

- Filtro de papel aparece em 60 compras; café e filtro juntos, em 48.

**1.** Prever qual sugestão é mais útil: pão ou filtro.

**2.** Calcular a confiança: pão, 82 em 100, ou 82%; filtro, 48 em 100, ou 48%. O pão parece vencer.

**3.** Comparar com quem compra qualquer coisa: 80% levam pão de todo jeito, e só 6% levam filtro.

**4.** Calcular o lift: 82% ÷ 80% = 1,03 para o pão; 48% ÷ 6% = 8 para o filtro. O café quase não muda a chance do pão e multiplica por oito a do filtro.

**5.** Escolher a sugestão e dizer o que ainda falta saber, porque comprar junto não prova que sugerir faz vender.

**Critério de conclusão —** O jogador explica por que a maior porcentagem não era a melhor sugestão e usa a chance de base na comparação.

**Transferência —** Um recomendador novo tem ótimo resultado nos dados antigos e a loja não vende um disco a mais. O lift não explica: os testes premiam prever o que a pessoa compraria sozinha, e os dados só existem para o que já estava na vitrine.

## Projeto final: A vitrine nova

Construir um recomendador para um catálogo fictício ou de licença aberta: lista popular, dois métodos de famílias diferentes, plano para início frio, avaliação por posição com corte no tempo, medida de variedade e de concentração e uma explicação verdadeira para cada sugestão. No meio, o dono pede para empurrar um produto de margem maior, e o jogador decide como responder.

## Rubrica de avaliação (proposta)

- Sinais, dados e métodos corretos (30%).

- Avaliação e comparação com a lista popular (30%).

- Início frio, variedade e impacto em pessoas e criadores (25%).

- Explicação, privacidade e decisão (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a caixa de discos, a vitrine, a mesa de vizinhos, a sala de escuta (avaliação) e o balcão. No celular, a vitrine rola na vertical, com a posição sempre indicada.

## Acessibilidade e localização

Capas têm título e descrição; a vitrine é uma lista numerada; a matriz de gostos tem leitura por pessoa ou por disco; música é opcional e nunca necessária.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção: contagem, vizinhos, fatoração e BPR em versões curtas, escritas com NumPy para serem lidas. Surprise e implicit, nomes comuns na área, aparecem no caderno, porque nenhum dos dois está na lista de pacotes conferida. Duas torres e SASRec são mostrados com vetores já treinados.

A semana simulada usa ouvintes com regras visíveis, para que se possa comparar com o que eles gostariam de verdade. O conjunto MovieLens, famoso no tema, proíbe redistribuir sem permissão; por isso o jogo cria a própria base e apenas indica onde baixá-lo.

**Caderno no Google Colab —** Os mundos 05, 06 e 08 oferecem cadernos com Surprise, implicit e um modelo de duas torres pequeno. O caderno abre pelo botão “Abrir no Google Colab” ou é baixado como .ipynb, para quem prefere o próprio computador ou não quer conta Google. É um complemento: missões, projeto final e certificado não dependem dele, e o progresso não é enviado ao Google. O jogo avisa antes de sair da página que o serviço é de outra empresa, que o uso gratuito tem limites variáveis e que o trabalho precisa ser salvo. O caderno usa a base fictícia do jogo e apenas indica a página oficial do MovieLens, sem copiá-lo.

## Etapas do produto

**MVP —** Mundos 01–04, do balcão aos vizinhos.

**Expansão —** Mundos 05–08, com fatoração, ordenação e escala; depois 09–12, com impacto, experimento e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Todo método é comparado com a lista popular no mesmo corte.

- A base própria tem ficha com origem, regras de geração e limites.

- Nenhum artista, capa ou usuário real aparece.

- Cada caderno roda do começo ao fim em uma sessão nova do Colab gratuito, com versões fixadas, e é testado de novo a cada revisão do jogo.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Ensinar vício em vez de utilidade; dados simulados fáceis demais; muita fórmula na fatoração; parecer crítica a uma empresa específica. Mitigar com o mundo 09, ruído e gosto que muda, desenho antes da conta e exemplos fictícios.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Artigos originais dos métodos, documentação de Surprise e implicit, GroupLens, conferência RecSys, LGPD e legislação sobre crianças no ambiente digital.

Conferido em 29/12/2026:

- Google Colab: gratuito, sem garantia de recursos, com sessões de até 12 horas no uso gratuito e placa de vídeo sujeita a disponibilidade: research.google.com/colaboratory/faq.html

- MovieLens 100K: proibida a redistribuição e o uso comercial sem permissão: files.grouplens.org/datasets/movielens/ml-100k-README.txt

- Pegas e objetos brilhantes: Universidade de Exeter, 2014, news-archive.exeter.ac.uk

- Pyodide 314.0.8 traz NumPy e scikit-learn, e não traz o Surprise nem o implicit.

- As contas da missão de referência foram conferidas por cálculo.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram propostos em 29/12/2026 e incluídos na lista a pedido do autor. Falta o autor confirmar o cenário de loja de discos. Fazer o Starling.vec antes ajudaria o mundo 08. O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
