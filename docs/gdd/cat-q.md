> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 45, na trilha Fundamentos computacionais. Veja a [decisão 0047](../../decisoes/0047-cat-q-45o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Cat.q

*Prepare. Interfere. Measure.*

Um jogo para aprender computação quântica sem mágica.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

No Observatório Listrado, uma gata frajola atravessa salas em que a pergunta muda a resposta. Não há gato sofrendo em caixa nem promessa de milagre: há circuitos pequenos, probabilidades e uma ideia que surpreende, a de que possibilidades podem se cancelar. O jogador monta circuitos, prevê, mede muitas vezes e aprende o que um computador quântico faz, o que não faz e por que a criptografia já está mudando.

**Área —** Computação quântica, com introdução à criptografia pós-quântica

**Posicionamento —** Core, sugestão de trilha Fundamentos

**Mascote e direção de arte —** Gata doméstica frajola, preta e branca. Op art: padrões geométricos que parecem se mover, ondular e trocar figura e fundo.

**Público —** Curiosos, estudantes de computação e exatas, quem trabalha com segurança e quer separar fato de propaganda.

**Entrada —** Porcentagem e lógica básica (E, OU, NÃO). Python só é usado do mundo 05 em diante, com modelos prontos. Um teste curto, sem cadeado, indica o Nautilus.math e o Coral.py a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

É um dos assuntos mais citados e menos explicados da tecnologia. Costuma ser apresentado por metáforas que ensinam errado, como “testa todas as respostas ao mesmo tempo”. Ao mesmo tempo, já tem consequência prática: padrões de criptografia resistentes a ataques quânticos foram publicados em 2024, e sistemas precisam migrar.

## Limites de escopo

Não substitui um curso de mecânica quântica, não ensina a construir hardware e não prevê datas. Matrizes e números complexos aparecem em doses pequenas, com desenho antes. Não há uso místico, terapêutico ou de autoajuda da palavra quântico.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Explicar qubit, superposição, fase, interferência, medida e emaranhamento sem metáfora enganosa.

- Ler e montar circuitos pequenos e prever resultados.

- Distinguir probabilidade de amplitude e resultado único de estatística.

- Descrever o que os algoritmos conhecidos ganham e em que condições.

- Reconhecer ruído, correção de erros e o limite das máquinas atuais.

- Explicar o risco para a criptografia e montar um plano simples de migração.

## Universo narrativo

O observatório tem corredores listrados, portas giratórias e um arquivo de cartas cifradas. Quatro atos: Listra (01–03), um qubit; Par (04–06), vários qubits; Padrão (07–09), algoritmos e máquinas; Carta (10–12), segurança, crítica e entrega.

## Personagens

**Cat, mascote e guia —** Gata frajola de olhos verdes, metade do corpo desenhada por listras. Curiosa, independente e cética. Entra e sai da caixa quando quer; a caixa é só o lugar preferido dela. Pergunta: “você mediu ou imaginou?”.

**Professora Coruja —** Defende a conta simples e o experimento repetido.

**Lagartixa —** Repórter apressada, autora de manchetes como “computador quântico resolve tudo”.

**O Eco —** Som que se repete e às vezes se anula nos corredores. É a imagem da interferência, e não uma pessoa.

## Direção de arte

Op art em preto e branco, com uma ou duas cores por mundo: listras, círculos concêntricos e tabuleiros deformados que sugerem volume. Dois padrões sobrepostos criam um terceiro, visível só no encontro. Tudo é criação própria, sem copiar obras de artistas conhecidos.

A arte tem um limite firme, porque esses padrões podem causar enjoo, dor de cabeça ou crise em pessoas sensíveis. O padrão de fábrica é calmo: listras largas, contraste moderado, imagem parada e pequena na tela. A versão intensa só aparece por escolha, com aviso.

O mapa é uma planta do observatório em que cada sala concluída ganha seu padrão.

**A arte ensina —** Quando duas grades se encontram, surgem faixas claras e escuras: soma e cancelamento. O jogo avisa que o desenho ilustra a interferência e que o cálculo é feito com amplitudes.

**Diferença para os vizinhos —** Nautilus.math é arte generativa orgânica; Tern.net é minimalismo geométrico calmo; Cheetah.go (proposta) é art déco figurativo. Aqui a ilusão vem da repetição.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Nautilus.math —** Vetores, matrizes e probabilidade. Aqui aparecem no tamanho necessário.

**Octopus.alg —** Complexidade e busca clássica. Aqui se compara com elas.

**Bison.sys —** Bits, portas e máquina clássica, ponto de partida do mundo 01.

**Mantis.sec —** Criptografia e segurança de hoje. O mundo 10 trata da transição e encaminha.

**Finch.stat —** Amostras e variação dos resultados.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada mostra um circuito com poucas linhas. O jogador coloca portas, escolhe onde medir e quantas vezes repetir. Três visões mudam juntas: o circuito, as setas das amplitudes e o histograma das medidas. As setas só existem no simulador, e o jogo repete isso: em um aparelho real só se vê o resultado das medidas.

Antes de rodar, o jogador desenha o histograma que espera. A comparação entre o desenho e o resultado é o centro de cada missão.

## Ciclo de uma missão

**1.** Ler a pergunta e a condição inicial.

**2.** Desenhar o histograma esperado.

**3.** Montar ou alterar o circuito.

**4.** Medir uma vez, depois mil, e comparar.

**5.** Explicar por onde a probabilidade se somou ou se cancelou, e testar com ruído.

## Tipos de atividade

**Prever —** Desenhar resultados antes de medir.

**Montar —** Criar o circuito que produz um padrão pedido.

**Consertar —** Achar a porta ou a medida no lugar errado.

**Comparar —** Dizer quando um método clássico basta.

**Checar a manchete —** Reescrever uma notícia com o que a fonte sustenta.

## Feedback e progressão

O retorno separa quatro situações: circuito diferente do pedido, previsão que ignorou a fase, amostra pequena demais e afirmação exagerada. A primeira vitória vem em até dois minutos: produzir uma moeda honesta com uma porta.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Padrões para a sala do jogador, sempre com versão calma, e selos por competência. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Stripe

**Conteúdo —** Bit, probabilidade, qubit, estado, medida, repetição.

**Missão —** Criar uma moeda honesta e provar que é honesta.

**Aceite —** Uma medida distinguida de muitas; estado não confundido com resultado.

## 02. Turn

**Conteúdo —** Portas de um qubit, inverter, dividir, circuito como sequência, ordem das portas.

**Missão —** Levar o estado ao ponto pedido em poucas portas.

**Aceite —** Efeito previsto antes de rodar.

## 03. Echo

**Conteúdo —** Amplitude, sinal, fase, interferência.

**Missão —** Descobrir por que duas divisões iguais devolvem certeza.

**Aceite —** Cancelamento mostrado no cálculo e no histograma.

## 04. Pair

**Conteúdo —** Dois qubits, porta controlada, emaranhamento, correlação.

**Missão —** Fazer duas medidas sempre combinarem sem mandar recado.

**Aceite —** Correlação separada de comunicação mais rápida que a luz.

## 05. Script

**Conteúdo —** Circuitos em Python, simulador, contagem de resultados, crescimento do estado.

**Missão —** Escrever em código o circuito montado à mão.

**Aceite —** Mesmo resultado estatístico; limite do simulador explicado.

## 06. Courier

**Conteúdo —** Impossibilidade de copiar, teletransporte de estado, distribuição de chaves em conceito.

**Missão —** Entregar um estado com ajuda de dois bits comuns.

**Aceite —** Papel do canal comum identificado.

# 5. Currículo e mundos 07–12

## 07. Hint

**Conteúdo —** Oráculo, primeiras vantagens, busca de Grover com poucos itens.

**Missão —** Achar uma porta entre quatro.

**Aceite —** Vantagem descrita em número de perguntas, sem exagero.

## 08. Rhythm

**Conteúdo —** Período, transformada de Fourier e ideia do algoritmo de Shor.

**Missão —** Encontrar o ritmo escondido em uma sequência.

**Aceite —** Ligação entre período e fatoração explicada em palavras.

## 09. Noise

**Conteúdo —** Erro, perda de coerência, qubit físico e lógico, correção, tipos de máquina.

**Missão —** Recuperar um resultado borrado.

**Aceite —** Anúncio avaliado por medida relevante, e não só por contagem de qubits.

## 10. Letters

**Conteúdo —** Criptografia atual, risco futuro, guardar hoje para abrir depois, padrões pós-quânticos, inventário e migração.

**Missão —** Decidir que cartas do arquivo trocar primeiro.

**Aceite —** Prioridade pelo tempo de segredo; padrão citado com fonte.

## 11. Headline

**Conteúdo —** Química, otimização, aprendizado de máquina, vantagem demonstrada, promessas e carreiras.

**Missão —** Corrigir as manchetes da Lagartixa.

**Aceite —** Fato, hipótese e propaganda separados.

## 12. Observatory

**Conteúdo —** Projeto final: um circuito ou um plano de migração, explicado para leigos.

**Missão —** Abrir o observatório ao público.

**Aceite —** Resultado reproduzível, limite declarado e linguagem honesta.

# 6. Missão de referência e projeto final

## A moeda jogada duas vezes

A porta H transforma o estado 0 em uma moeda honesta: metade das medidas dá 0, metade dá 1. A Lagartixa conclui: “com duas portas H fica duas vezes mais aleatório”.

**1.** Desenhar o histograma esperado para H seguida de H.

**2.** Rodar mil vezes: sai 0 em todas.

**3.** Descartar a ideia de moeda comum, porque jogar outra vez uma moeda não desfaz a primeira jogada.

**4.** Seguir os caminhos. Há dois caminhos que terminam em 1, com amplitudes +½ e −½, que se cancelam. Os dois que terminam em 0 valem +½ e +½, somam 1, e a probabilidade é 1.

**5.** Colocar uma medida entre as duas portas e prever de novo. Agora o resultado volta a ser metade e metade, porque a medida desfez a condição para o cancelamento.

**Critério de conclusão —** O jogador prevê os dois casos e explica a diferença usando sinal e cancelamento, sem dizer que a gata “estava nos dois lugares” como explicação.

**Transferência —** Entre as duas portas H entra uma porta Z, que troca o sinal de uma das possibilidades. Medida logo depois dela, a moeda continua honesta, como se nada tivesse acontecido. No fim do circuito completo, porém, o resultado é sempre 1.

## Projeto final: Noite aberta no observatório

Escolher um caminho. No **circuito**, resolver um problema pequeno, prever, simular com e sem ruído e comparar com a solução clássica. Na **carta**, inventariar os usos de criptografia de uma organização fictícia, priorizar e propor uma migração em etapas. Nos dois, apresentar para um público leigo sem metáfora enganosa e responder a três perguntas difíceis.

## Rubrica de avaliação (proposta)

- Conceitos e previsões corretos (35%).

- Experimento ou plano bem feito (30%).

- Limites, ruído e comparação com o clássico (20%).

- Comunicação honesta para leigos (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a mesa de circuitos, a sala das setas, o contador de medidas, o arquivo de cartas e a redação da Lagartixa. No celular, o circuito corre na vertical.

## Acessibilidade e localização

O modo calmo é o padrão, com aviso sobre padrões visuais na primeira tela e botão de troca sempre visível. Nada pisca. Circuitos têm leitura em texto, passo a passo; amplitudes têm valor, sinal e desenho. A versão intensa dos padrões precisa de revisão técnica de segurança visual antes de existir.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Simulador próprio de poucos qubits, no navegador, sem conta e sem servidor. Com até dez qubits são 1.024 amplitudes, o que cabe em celular simples. A semente aleatória é registrada para que a correção seja reproduzível.

A linguagem do código segue a forma do Qiskit, por ser aberta e bem documentada, com um conjunto pequeno de funções compatíveis. O projeto exportado roda no Qiskit completo no computador. Usar máquina real é extensão opcional, fora da avaliação.

## Etapas do produto

**MVP —** Mundos 01–04, de um qubit ao par emaranhado.

**Expansão —** Mundos 05–09, com código, algoritmos e ruído; depois 10–12, com criptografia, crítica e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Um profissional de física ou computação quântica revisa todos os textos e metáforas.

- Todo circuito é comparado com o resultado exato e com um simulador reconhecido.

- A arte passa por análise de contraste, frequência e área dos padrões.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Arte causar mal-estar; metáfora errada; matemática assustar; notícias envelhecerem. Mitigar com modo calmo de fábrica, revisão por especialista, desenho antes do símbolo e notícias datadas em um só mundo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

NIST, documentação do Qiskit, artigos originais dos algoritmos, diretrizes de acessibilidade sobre padrões e movimento e recomendações brasileiras de segurança.

Conferido em 29/12/2026:

- Padrões pós-quânticos do NIST: FIPS 203, 204 e 205 finais desde 13 de agosto de 2024. O FIPS 206 e o HQC ainda não eram finais na consulta, feita em página que resume o processo; confirmar em csrc.nist.gov

- Go 1.27 já traz ML-DSA na biblioteca padrão, exemplo de adoção prática: go.dev/doc/go1.27

- Qiskit 2.6, de 22 de outubro de 2026: ibm.com/quantum/blog/qiskit-2-6-release-summary

- As contas da missão de referência foram conferidas por cálculo: H seguida de H devolve 0, e H, Z, H devolve 1.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. Falta o autor confirmar a mascote como gata doméstica frajola e o cuidado com a intensidade da arte. O nome é curto e comum, o que dificulta busca e marca; pesquisar antes de página pública. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
