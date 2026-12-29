> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 47, na trilha Dados. Veja a [decisão 0046](../../decisoes/0046-platypus-bio-47o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Platypus.bio

*Read it. Align it. Question it.*

Um jogo para aprender DNA e bioinformática.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

O Museu do Riacho recebeu caixas de lâminas sem etiqueta e milhões de letras A, C, G e T. O ornitorrinco Platypus, que já confundiu muito especialista, ajuda o jogador a transformar essas letras em respostas: de que organismo veio, o que mudou, o que a mudança pode significar e, principalmente, o que ainda não dá para afirmar.

**Área —** Biologia molecular essencial, bioinformática e análise de sequências com Python

**Posicionamento —** Core, sugestão de trilha Dados

**Mascote e direção de arte —** Ornitorrinco (Ornithorhynchus anatinus). Lâminas de microscópio: cenas montadas com cortes coloridos, vidro, luz por baixo e etiquetas à mão.

**Público —** Estudantes de biologia e saúde que querem programar, pessoas de programação e dados curiosas por genética e professores de ensino médio e superior.

**Entrada —** Dois caminhos de entrada: quem sabe Python recebe apoio em biologia, e quem sabe biologia recebe apoio em Python. Os dois se encontram no mundo 04.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Bioinformática junta duas áreas que costumam ser ensinadas longe uma da outra e aparece entre os campos de tecnologia em crescimento. A coleção não tem nada de ciências da vida. O tema também é útil no dia a dia, para ler com calma notícia sobre teste genético, ancestralidade ou vacina.

## Limites de escopo

Não faz diagnóstico, não interpreta exame de ninguém e não aceita envio de DNA pessoal. Não ensina técnica de laboratório, edição de organismos nem desenho de sequências, e não trabalha com agentes perigosos. Toda variante humana usada é fictícia ou de base pública, tratada só como exemplo.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Explicar o caminho de DNA a proteína e suas exceções principais.

- Ler e tratar arquivos de sequência com Python.

- Avaliar qualidade de leitura antes de concluir.

- Alinhar e comparar sequências, entendendo pontuação e acaso.

- Distinguir variante, efeito possível e doença.

- Trabalhar com privacidade, consentimento e origem dos dados.

## Universo narrativo

O museu tem salas de lâminas, um rio nos fundos e um porão de caixas antigas. Cada sala traz um caso. Quatro atos: Letras (01–03), entender a mensagem; Leituras (04–06), lidar com dado imperfeito; Parentes (07–09), comparar; Cuidado (10–12), interpretar, proteger e entregar.

## Personagens

**Platypus, mascote e guia —** Ornitorrinco castanho, de bico largo e macio, patas com membranas e cauda achatada. Põe ovos, produz leite e percebe sinais elétricos na água; lembra a todos que a natureza não segue as nossas gavetas. Pergunta: “isso é o dado ou é a sua interpretação?”.

**Doutora Equidna —** Curadora do museu, parente do ornitorrinco. Exige origem, método e data em cada etiqueta.

**Tato —** Girino apressado que lê manchete e tira conclusão.

**Dona Lontra —** Moradora do rio que cedeu amostras. Lembra que atrás do dado existe alguém com direito de decidir.

## Direção de arte

Cenas feitas como lâminas: formas translúcidas coradas em rosa, violeta, azul e verde, sobrepostas entre vidros, com bolha de ar, borda de corte, régua de escala e etiqueta manuscrita. A luz vem de baixo. Personagens são formas orgânicas com textura de tecido vegetal.

O mapa é um armário de lâminas. Mundo não visitado é uma lâmina sem corante; concluído, revela as estruturas. Texto e código ficam em papel claro opaco, fora do vidro.

**A arte ensina —** O corante revela uma coisa e esconde outra, como todo método de análise. A mudança de aumento mostra que gene, célula e organismo são escalas diferentes. O jogo avisa que letras de DNA não são visíveis no microscópio de luz.

**Diferença para os vizinhos —** Finch.stat é caderno naturalista em papel; Sepia.lab é laboratório retrofuturista; Axolotl.dl é aquário luminoso. Aqui há vidro, corante, transparência e escala.

**A espécie —** O ornitorrinco tem dez cromossomos sexuais, contra dois na nossa espécie. Vive no leste da Austrália e na Tasmânia e sofre com a perda de rios. Uma página conta isso com fonte.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Coral.py —** Python geral. Aqui se usa texto, dicionário, laço e arquivo para sequências.

**Finch.stat —** Probabilidade e testes. Aqui aparecem acaso, múltiplas comparações e incerteza, com encaminhamento.

**Octopus.alg —** Programação dinâmica e busca. O mundo 06 usa a ideia em alinhamento, sem repetir o curso.

**Raccoon.ml e Axolotl.dl —** Modelos preditivos. Aqui se lê a saída de um modelo com cautela.

**Elephant.gov —** Governança e consentimento em maior profundidade.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada mostra a mesma informação em três aumentos: o organismo, a molécula e as letras. O jogador move o foco, escreve pequenos programas e vê o resultado nas três escalas. Mudar uma letra recalcula a proteína; mudar a qualidade apaga letras em que não se deve confiar.

Cada caso tem uma ficha com três campos obrigatórios: o que foi observado, o que foi inferido e o que falta saber.

## Ciclo de uma missão

**1.** Ler a pergunta e a origem da amostra.

**2.** Prever o resultado e o que poderia enganar.

**3.** Tratar ou comparar as sequências com código.

**4.** Conferir qualidade, controle e acaso.

**5.** Preencher a ficha e testar a conclusão em outra amostra.

## Tipos de atividade

**Traduzir —** Passar de DNA a proteína à mão e por código.

**Limpar —** Decidir quais leituras servem.

**Comparar —** Alinhar e justificar a pontuação.

**Desconfiar —** Encontrar contaminação, erro ou conclusão exagerada.

**Explicar —** Escrever para um leigo sem alarmar nem prometer.

## Feedback e progressão

O retorno separa quatro situações: erro de código, erro de biologia, dado de baixa qualidade e conclusão maior que a evidência. A primeira vitória vem em até dois minutos: completar a segunda fita de um trecho de DNA.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Lâminas para a coleção do jogador, com corantes escolhidos por ele, e selos por competência. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Letters

**Conteúdo —** Célula, cromossomo, gene, DNA, bases, fita complementar e sentido de leitura.

**Missão —** Completar a etiqueta rasgada de uma lâmina.

**Aceite —** Complemento reverso correto e explicado.

## 02. Message

**Conteúdo —** Transcrição, tradução, códon, quadro de leitura, início, parada, íntron e éxon.

**Missão —** Encontrar a proteína escondida em um trecho.

**Aceite —** Quadro correto escolhido; limite do modelo simples citado.

## 03. Slip

**Conteúdo —** Substituição, inserção, deleção; efeito silencioso, de troca, de parada e de quadro.

**Missão —** Comparar três mudanças de uma letra.

**Aceite —** Efeito previsto na sequência, sem chamá-lo de doença.

## 04. Notebook

**Conteúdo —** Python para sequências: textos, dicionários, funções, FASTA e metadados.

**Missão —** Organizar uma caixa de sequências sem perder a origem.

**Aceite —** Programa trata letra desconhecida e arquivo vazio.

## 05. Blur

**Conteúdo —** Sequenciamento, leituras, FASTQ, qualidade, cobertura, duplicata, contaminação.

**Missão —** Decidir se uma mudança é real ou erro de leitura.

**Aceite —** Decisão usa qualidade, quantidade e distribuição.

## 06. Side by Side

**Conteúdo —** Alinhamento global e local, pontuação, lacunas, programação dinâmica visual.

**Missão —** Alinhar duas versões do mesmo gene.

**Aceite —** Efeito da pontuação sobre o resultado explicado.

# 5. Currículo e mundos 07–12

## 07. Archive

**Conteúdo —** Busca em bases públicas, identificadores, anotação, valor esperado ao acaso, versões.

**Missão —** Descobrir de quem é uma sequência sem nome.

**Aceite —** Melhor resultado distinguido de resultado certo.

## 08. Relatives

**Conteúdo —** Alinhamento múltiplo, distância, árvore, ancestral comum, confiança dos ramos.

**Missão —** Colocar o ornitorrinco na árvore dos mamíferos.

**Aceite —** Árvore lida por parentesco, e não por ordem na página.

## 09. Activity

**Conteúdo —** Expressão gênica, tabela de contagens, normalização, réplicas, múltiplos testes.

**Missão —** Descobrir o que muda no bico quando a água esfria.

**Aceite —** Diferença avaliada com réplicas e correção para muitos testes.

## 10. Meaning

**Conteúdo —** Variantes, coordenadas, versão do genoma, frequência em populações, evidência e classificação.

**Missão —** Rever a etiqueta “causa doença” de uma variante.

**Aceite —** Incerteza mantida quando a evidência não basta.

## 11. Consent

**Conteúdo —** Privacidade genética, parentes, consentimento, viés de representação, biossegurança, LGPD.

**Missão —** Decidir o que o museu pode publicar.

**Aceite —** Uso permitido, risco de reidentificação e direito de saída considerados.

## 12. Exhibit

**Conteúdo —** Projeto final: uma investigação reprodutível com dados públicos.

**Missão —** Montar a exposição de um caso completo.

**Aceite —** Dados, código, qualidade, conclusão e limites reproduzíveis por outra pessoa.

# 6. Missão de referência e projeto final

## A mudança que era só uma letra borrada

Duas posições do mesmo gene parecem ter trocado de letra. Tato já escreveu “duas mutações descobertas”.

- Posição A: 8 leituras, 2 com a letra nova, as duas com qualidade 8 e no mesmo sentido.

- Posição B: 40 leituras, 19 com a letra nova, qualidade perto de 35, nos dois sentidos.

**1.** Prever em qual delas confiar.

**2.** Converter a qualidade em chance de erro: a escala é 10 elevado a −Q/10. Qualidade 8 dá cerca de 16% de erro; qualidade 35, cerca de 0,03%.

**3.** Perceber que, na posição A, duas letras erradas em oito não surpreendem. Na posição B, 19 erros independentes seriam praticamente impossíveis.

**4.** Anotar o que a posição B permite dizer: há duas versões da letra, em proporção próxima à metade, compatível com uma cópia de cada. Falta saber o efeito.

**5.** Reescrever a manchete de Tato.

**Critério de conclusão —** A posição A fica como inconclusiva, a B como variante observada, e nenhuma das duas é chamada de doença.

**Transferência —** Em outra amostra, a letra nova aparece em muitas leituras de boa qualidade, mas todas são cópias idênticas do mesmo fragmento. Qualidade alta não basta: a evidência é uma só, repetida.

## Projeto final: A lâmina que faltava

Escolher uma pergunta com dados públicos fornecidos e verificados: identificar uma espécie de peixe em rótulo de mercado, comparar um gene entre animais ou rever a evidência de uma variante fictícia. Entregar dados com origem, código que outra pessoa consiga rodar, controle de qualidade, resultado, limites e um texto curto para o público do museu.

## Rubrica de avaliação (proposta)

- Biologia correta e pergunta bem definida (25%).

- Código, qualidade dos dados e reprodução (30%).

- Interpretação proporcional à evidência (30%).

- Origem, privacidade e comunicação (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o microscópio, a mesa de sequências, o arquivo, o caderno de casos e a coleção. No celular, sequências longas quebram em blocos numerados, sem rolagem lateral obrigatória.

## Acessibilidade e localização

As quatro bases têm letra e textura, além de cor; alinhamentos têm leitura linha a linha e resumo das diferenças; a troca de aumento funciona por botão.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção. Existe pacote do Biopython para esse ambiente; falta medir o peso no celular. Os primeiros mundos usam Python puro, para que o jogador escreva a própria tradução antes de usar a biblioteca. Dados pequenos, escolhidos e versionados junto com o jogo; nenhuma missão depende de site externo no ar.

## Etapas do produto

**MVP —** Mundos 01–05, da letra à qualidade da leitura.

**Expansão —** Mundos 06–09, com comparação e expressão; depois 10–12, com interpretação, consentimento e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Biólogo ou geneticista revisa todos os mundos; profissional de genética médica revisa o 10 e o 11.

- Toda resposta computacional é comparada com ferramenta reconhecida.

- Nenhum dado permite identificar uma pessoa.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Virar aula de decorar nomes; alguém interpretar o próprio exame pelo jogo; dado humano mal usado; biologia simplificada demais. Mitigar com casos, avisos no ponto certo, dados fictícios, revisão por especialista e nota sobre exceções em cada mundo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

NCBI, Ensembl, documentação do Biopython, diretrizes de classificação de variantes, LGPD, Lei 14.874/2024 sobre pesquisa com seres humanos e artigos do genoma do ornitorrinco.

Conferido em 29/12/2026:

- Pacote do Biopython para Pyodide: anaconda.org/channels/pyodide/packages/biopython

A conferir antes da produção: diretriz vigente de classificação de variantes, regras brasileiras para dado genético, situação de conservação e números de cromossomos na fonte primária.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. Falta o autor confirmar a dupla entrada (por Python ou por biologia), que dá mais trabalho mas amplia o público. O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
