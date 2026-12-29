> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 44, na trilha Dados. Veja a [decisão 0042](../../decisoes/0042-starling-vec-44o-jogo.md). Na construção, o foco passou a ser explicar o que é um banco de dados vetorial e como ele procura, com fontes públicas. O mundo 12 ganhou o nome Revoada (Murmuration, em inglês), e o acervo são 624 definições dos glossários da própria coleção. O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Starling.vec

*Measure less. Miss little. Know why.*

Um jogo para aprender bancos de dados vetoriais.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

No fim da tarde, milhares de estorninhos desenham uma nuvem no céu, e nenhum deles precisa olhar o bando inteiro. No Observatório Revoada, cada ave é um texto transformado em números, e alguém pergunta: quais são os mais parecidos com este? O jogador ajuda o estorninho Starling a responder sem medir tudo, a descobrir a forma escondida nos dados e a dizer quanto se perdeu no atalho.

**Área —** Bancos de dados vetoriais, busca por semelhança, espaços métricos e dimensionalidade intrínseca

**Posicionamento —** Core, trilha Dados

**Mascote e direção de arte —** Estorninho (Sturnus vulgaris). Sumi-ê: pintura japonesa com tinta preta, água, pincel e muito espaço vazio.

**Público —** Pessoas de dados, back-end e IA que usam busca vetorial como caixa-preta; estudantes de banco de dados e computação; quem gosta de ver a ideia antes da fórmula.

**Entrada —** Python básico e noção de tabela e distância no plano. Um teste curto de entrada, sem cadeado, indica o Coral.py e o Nautilus.math a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Busca por significado, recomendação e assistentes de IA dependem de achar vizinhos em espaços com centenas de dimensões. Na coleção, o Meerkat.bot ensina a usar essa busca para montar um assistente, e o Pangolin.db a apresenta como um tipo de banco entre outros. Nenhum explica por que ela funciona, quando falha e quanto custa.

## Limites de escopo

Não ensina a treinar modelos de representação, não compara fornecedores e não forma administrador de um produto. A matemática é a necessária para prever e medir. Os experimentos são próprios, pequenos e reproduzíveis.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Explicar o que um vetor representa e o que ele não garante sobre significado.

- Escolher uma medida de distância e reconhecer quando ela é uma métrica.

- Mostrar o que muda quando o número de dimensões cresce.

- Distinguir dimensões declaradas de dimensionalidade intrínseca e estimá-la com cautela.

- Comparar busca exata, por espaço métrico, por grupos, por grafo e por vetores comprimidos.

- Medir acerto, tempo, memória e trabalho, e defender uma configuração.

## Universo narrativo

O observatório recebe um bando novo a cada estação: primeiro poucas aves, depois milhares, com textos, imagens e consultas. Quatro atos: Traço (01–03), representar e medir; Névoa (04–06), a forma escondida; Voo (07–10), encontrar sem olhar tudo; Papel (11–12), operar e entregar. Um atalho escolhido cedo continua em uso e pode cobrar seu preço mais tarde.

## Personagens

**Starling, mascote e guia —** Estorninho pequeno, de plumagem escura com pontos claros e brilho discreto. Conhece só os vizinhos dele e desconfia de quem diz ver o bando inteiro. Pergunta: “perto, medido como?”.

**Mestra Garça —** Pinta com poucos traços e mede tudo antes de tirar. Defende a busca exata como referência, mesmo quando é lenta.

**Tico —** Andorinha que quer sempre o caminho mais rápido e não percebe o que ficou para trás.

**A Névoa —** O efeito de muitas dimensões: tudo parece à mesma distância. Não é vilã; às vezes some quando se olha do ângulo certo.

## Direção de arte

Tinta preta diluída sobre papel absorvente: pincelada única, borda que se espalha, vazio como parte da imagem. O bando é feito de toques de pincel que, juntos, formam uma massa em movimento. Um só vermelho, usado com parcimônia, marca a consulta e os vizinhos encontrados. Texto, código e gráfico ficam em papel liso.

O mapa é um rolo horizontal que se abre. Mundo novo é papel em branco; em andamento, tinta clara; concluído, a paisagem completa. Paleta: preto em várias diluições, papel cru e vermelho de carimbo.

**A arte ensina —** Poucos traços sugerem uma ave inteira, como uma representação menor pode guardar o essencial. O vazio mostra onde não é preciso procurar. O jogo avisa que o desenho tem duas dimensões e que todo mapa de um espaço de 384 distorce alguma distância.

**Diferença para os vizinhos —** Turtle.geo usa o preto sólido da xilogravura; Cat.q (proposta) usa preto e branco geométrico; Finch.stat é ilustração naturalista. Aqui há diluição, gesto e vazio.

**Respeito à origem —** O sumi-ê tem história própria no Leste Asiático. O jogo credita a tradição, cria pinturas próprias, não imita assinatura nem usa escrita japonesa como enfeite.

**A espécie —** Um estudo de campo publicado em 2008 observou que cada estorninho interage em média com seis a sete vizinhos mais próximos, e não com todos dentro de uma distância fixa. É a inspiração do jogo, com um aviso: aves coordenam voo, e não fazem consulta em banco de dados. O estorninho é nativo da Europa e da Ásia e virou espécie invasora em outros lugares, o que uma página também conta.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Meerkat.bot —** No mundo 05, usa representação e busca semântica para montar um assistente. Starling.vec explica a busca por dentro e devolve o jogador para lá.

**Pangolin.db (proposta) —** Compara tipos de banco, com um mundo sobre semelhança. Aqui esse mundo vira um curso.

**Nautilus.math —** Vetores e matrizes. **Finch.stat** cobre amostra e variação.

**Raccoon.ml e Axolotl.dl —** Agrupamento, redução de dimensão e criação das representações. Aqui elas chegam prontas.

**Octopus.alg e Mole.sql —** Estruturas de dados e bancos relacionais.

# 3. Mecânicas e ciclo de jogo

## Interação central

A tela tem o bando, a régua e o caderno. O jogador escolhe uma consulta, uma medida e um método, e vê cada comparação como um traço de tinta: traço feito é trabalho gasto. No fim, o bando mostra os vizinhos verdadeiros e os que o atalho perdeu.

Nos mundos com muitas dimensões, o desenho deixa de ser prova. O caderno passa a mandar: histograma de distâncias, número de comparações e acerto. O jogador precisa prever a medida antes de ver a pintura.

## Ciclo de uma missão

**1.** Ler a consulta e dizer o que conta como parecido.

**2.** Prever trabalho e acerto.

**3.** Programar ou ajustar uma parte do método.

**4.** Comparar com a busca exata.

**5.** Trocar os dados, explicar o que mudou e escolher a configuração.

## Tipos de atividade

**Medir —** Calcular e comparar distâncias.

**Prever —** Dizer o que será descartado antes de rodar.

**Construir —** Escrever uma versão pequena de cada índice.

**Estimar a forma —** Descobrir quantas direções os dados realmente usam.

**Defender —** Escolher entre rapidez, memória e acerto para um caso.

## Feedback e progressão

O retorno separa quatro situações: medida errada, conta certa sobre dado inadequado, atalho que perde demais e conclusão tirada só do desenho. A primeira vitória vem em até dois minutos: achar o vizinho mais próximo de uma ave no papel.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Pincéis, papéis e carimbos para a oficina livre, em que os dados do jogador viram uma pintura, e um caderno de experimentos exportável. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. First Stroke

**Conteúdo —** Vetor, coordenada, objeto e representação; textos e imagens como números; vizinho mais próximo.

**Missão —** Encontrar os textos parecidos em um bando de vinte.

**Aceite —** Proximidade distinguida de verdade ou qualidade.

## 02. Rulers

**Conteúdo —** Distância euclidiana, Manhattan, produto interno, cosseno, normalização.

**Missão —** Descobrir por que duas réguas dão respostas diferentes.

**Aceite —** Medida justificada pelo dado; efeito do tamanho do vetor previsto.

## 03. Meaning

**Conteúdo —** De onde vêm as representações, modelo, idioma, tamanho do trecho, viés e mudança de versão.

**Missão —** Explicar um vizinho absurdo.

**Aceite —** Erro atribuído à representação, ao texto ou à medida.

## 04. Fog

**Conteúdo —** Volume, espaços vazios, concentração de distâncias e intuição que falha.

**Missão —** Mostrar o que acontece com o bando de 2 a 384 dimensões.

**Aceite —** Efeito medido em histograma, e não só no desenho.

## 05. Folded Paper

**Conteúdo —** Dimensionalidade intrínseca, hipótese da variedade, estimativas global e local, ruído.

**Missão —** Descobrir quantas direções uma folha amassada usa.

**Aceite —** Estimativa com faixa e limite do método.

## 06. Shadow

**Conteúdo —** Projeção, componentes principais, projeção aleatória e mapas em duas dimensões.

**Missão —** Reduzir o vetor e medir o que se perdeu.

**Aceite —** Vizinhança comparada antes e depois; mapa bonito não usado como prova.

# 5. Currículo e mundos 07–12

## 07. Triangle

**Conteúdo —** Espaços métricos, desigualdade triangular, referências, poda e árvores.

**Missão —** Responder sem medir a maior parte do bando.

**Aceite —** Resposta exata com menos distâncias, e motivo do descarte explicado.

## 08. Regions

**Conteúdo —** Agrupar para buscar, número de grupos, quantos visitar, borda entre regiões.

**Missão —** Achar o vizinho que mora do outro lado da linha.

**Aceite —** Curva entre acerto e trabalho construída.

## 09. Paths

**Conteúdo —** Grafos de vizinhança, camadas, entrada, construção, ordem de inserção e becos.

**Missão —** Atravessar o bando em poucos saltos.

**Aceite —** Parâmetros ligados a acerto, memória e tempo.

## 10. Light Ink

**Conteúdo —** Compressão de vetores, precisão menor, códigos, reordenação com o vetor completo.

**Missão —** Guardar o bando em um quarto do papel.

**Aceite —** Economia calculada e perda recuperada em parte.

## 11. Seasons

**Conteúdo —** Filtro, inserção, remoção, atualização, avaliação, consultas difíceis, custo, privacidade e licença dos textos.

**Missão —** Manter a busca boa depois de trocar metade do bando.

**Aceite —** Queda detectada por conjunto de teste, e não por reclamação.

## 12. Murmuration

**Conteúdo —** Projeto final: busca em textos reais, do vetor à decisão.

**Missão —** Entregar uma busca e provar que ela serve.

**Aceite —** Referência exata, comparação, limite e escolha defendidos.

# 6. Missão de referência e projeto final

## A névoa que não estava lá

A Mestra Garça ensina um atalho. Se já sabemos a distância de cada ave até uma referência, a desigualdade triangular permite descartar aves sem medi-las: quando |d(consulta, referência) − d(ave, referência)| é maior que a distância do pior vizinho já aceito, aquela ave não pode entrar.

**1.** Fazer um caso à mão. A consulta está a 10 da referência e já há um vizinho a distância 2. As aves estão a 3; 7,5; 9; 10,5; 11; 14; 18 e 20 da referência. Só as que estão a 9; 10,5 e 11 precisam ser medidas; cinco das oito foram descartadas com segurança.

**2.** Prever o que acontece com 2.000 pontos sorteados em 2 e em 384 dimensões, com oito referências e dez vizinhos.

**3.** Rodar e anotar:

- Em 2 dimensões, cerca de 99% dos pontos são descartados.

- Em 384 dimensões, menos de 1% é descartado. O vizinho mais próximo fica a cerca de 90% da distância mediana: quase tudo parece igualmente longe.

**4.** Descartar a conclusão fácil de que “com 384 dimensões não tem jeito”. O terceiro bando também tem 384 números por ave, mas foi criado sobre uma folha de 2 dimensões. Nele, o atalho volta a descartar cerca de 99%.

**5.** Explicar: o que atrapalha é a quantidade de direções que os dados usam de fato, e não a quantidade de colunas.

**Critério de conclusão —** O jogador prevê o comportamento de um quarto bando pela forma dos dados, confirma medindo e reconhece que dados reais costumam ficar entre os dois extremos.

**Transferência —** Com a medida de cosseno, o atalho perde um vizinho verdadeiro. A dimensão não é a culpada: 1 menos o cosseno não obedece à desigualdade triangular. Entre 0°, 60° e 120°, dois passos de 0,5 somam 1, e o caminho direto vale 1,5. Normalizar os vetores e usar a distância euclidiana mantém a mesma ordem de vizinhos e devolve a garantia.

## Projeto final: O bando de textos

Montar uma busca sobre uma coleção de textos reais com licença aberta. O jogador define o que é um bom resultado, cria a referência exata em uma amostra, estima a dimensionalidade intrínseca, compara pelo menos dois métodos, desenha a curva entre acerto e trabalho e escolhe uma configuração para um limite de memória ou de tempo. No meio do projeto entram textos de outro assunto, e a configuração precisa ser reavaliada.

## Rubrica de avaliação (proposta)

- Medida, representação e leitura da forma dos dados (30%).

- Métodos de busca corretos e comparados com a referência exata (30%).

- Experimento justo, reproduzível e com custo medido (25%).

- Decisão, limites e clareza da explicação (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o céu (o bando), a mesa de réguas, o caderno de experimentos, a oficina de índices e a sala de textos. No celular, o céu e o caderno alternam em abas, e o bando usa menos pontos.

## Acessibilidade e localização

O bando tem descrição do que mudou e tabela dos vizinhos com distância; pontos são exploráveis por teclado, um vizinho por vez; o vermelho da consulta vem sempre com forma e rótulo; a tinta diluída nunca é usada em texto; o bando fica parado no modo de movimento reduzido.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção e NumPy, sem conta e sem servidor. Os índices são versões didáticas pequenas, escritas para serem lidas. O número de distâncias calculadas é a medida principal, porque não muda de um aparelho para outro; tempo aparece só como complemento.

As representações de texto vêm prontas em arquivos leves, criadas antes com um modelo aberto e registrado, para que ninguém baixe um modelo no celular. O projeto exportado mostra como repetir o experimento em um banco vetorial de verdade, no computador.

## Etapas do produto

**MVP —** Mundos 01–05 e a missão da névoa, com o bando e o caderno.

**Expansão —** Mundos 06–10, com projeção e índices; depois 11 e 12, com operação e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Todo método é comparado com a busca exata, em dados com forma conhecida e em textos reais.

- Todo experimento tem semente registrada e resultado dentro de uma faixa testada em mais de uma execução.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Matemática afastar iniciantes; desenho em duas dimensões ensinar intuição errada; repetir Meerkat.bot. Mitigar com caso à mão antes da fórmula, caderno acima do desenho e fronteira revista a cada mundo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Literatura sobre busca em espaços métricos e dimensionalidade intrínseca, documentação de bibliotecas e bancos vetoriais abertos, conjuntos públicos de avaliação e referências sobre sumi-ê.

Conferido em 29/12/2026:

- Vizinhos do estorninho, média de 6,5: Ballerini e colegas, 2008, pmc.ncbi.nlm.nih.gov/articles/PMC2234121

- O acerto do índice em grafo HNSW depende da dimensionalidade intrínseca, e a ordem de inserção mudou o resultado em até 12 pontos percentuais: arxiv.org/abs/2405.17813

- Os números da missão de referência vêm de um experimento feito para este documento, com semente fixa.

A conferir antes da produção: licença dos textos usados e versões dos bancos vetoriais citados.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram aprovados pelo autor em 29/12/2026. O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
