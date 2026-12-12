**PROJETO EDUCACIONAL / VERSÃO 1.0**

Coral.py

## Game Design Document

Da primeira linha de Python à construção de um modelo de aprendizagem de máquina.

<img src="img/coral-py/media/image1.png" style="width:6.65in;height:2.66in" />

*Ilustração conceitual original em pixel art; não é captura da aplicação publicada.*

Yury Cavalcante \| Autor do projeto

Dezembro de 2026 • Documentação conceitual do produto existente

Jogo gratuito e open source, em português e inglês. Uma experiência de aprendizagem progressiva, com a cobra-coral como guia.

Projeto publicado: https://yucavalcante.com/coral-py/  
Repositório: https://github.com/YUCAVALCANTE/coral-py

**01 / GAME DESIGN**

# Visão e propósito

Coral.py é um jogo educacional que transforma o aprendizado de Python em uma sequência de pequenas conquistas. Sua proposta é reduzir a distância entre o primeiro contato com programação e a aplicação de técnicas de análise de dados.

## Problema e oportunidade

A iniciação à programação frequentemente exige que o estudante lide ao mesmo tempo com sintaxe, raciocínio lógico, ferramentas e terminologia. O Coral.py organiza a aprendizagem em unidades menores, com explicações breves, exemplos, prática e retorno sobre as respostas. O acesso pelo navegador reduz a necessidade de preparação prévia do ambiente.

## Identidade e proposta de valor

| **Dimensão**         | **Definição**                                                                            |
|----------------------|------------------------------------------------------------------------------------------|
| Público              | Pessoas sem experiência em Python e estudantes que desejam revisar fundamentos ou dados. |
| Formato              | Jogo educacional individual, progressivo, com exercícios e desafios práticos.            |
| Direção artística    | Pixel art 8-bit e cobra-coral como guia.                                                 |
| Acesso               | Gratuito, bilíngue, com opção de jogar sem conta.                                        |
| Escopo publicado     | 16 mundos, 33 lições e desafios de fechamento dos mundos.                                |
| Resultado pretendido | Construir autonomia inicial em Python e aplicar conhecimentos em problemas de dados.     |

## Limite da promessa

O jogo oferece uma trilha introdutória e aplicada. Concluir o percurso não equivale à certificação profissional em ciência de dados, nem garante domínio de todos os tópicos de Python.

**02 / GAME DESIGN**

# Direção criativa e universo

A cobra-coral é o elemento de reconhecimento do produto. O nome une a referência animal à extensão tradicional de arquivos Python, consolidando uma identidade curta e internacional.

## Linguagem visual

A estética 8-bit aproxima a experiência de jogos clássicos e transforma a evolução curricular em uma jornada por mundos. A documentação preserva o estilo já declarado no projeto; não presume uma narrativa ficcional, personagens secundários, combates ou cenários específicos que não tenham sido confirmados.

## Pilares artísticos propostos

| **Pilar** | **Aplicação**                                                                                 |
|-----------|-----------------------------------------------------------------------------------------------|
| Pixel art | Formas simples e silhuetas reconhecíveis; consistência entre ícones e elementos de progresso. |
| Contraste | Texto, botões e resultados legíveis, sem depender exclusivamente de cor.                      |
| Feedback  | Acertos, erros e conclusão devem ter estados reconhecíveis e explicação textual.              |
| Mascote   | Guia que incentiva a descoberta, sem substituir as explicações de programação.                |

## Paleta editorial de referência

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr class="odd">
<td>Floresta<br />
#20382F</td>
<td>Coral<br />
#D84F42</td>
<td>Areia<br />
#F5D894</td>
<td>Folha<br />
#55734B</td>
<td>Carvão<br />
#28282B</td>
</tr>
</tbody>
</table>

*Paleta proposta para esta documentação, não uma auditoria dos estilos atuais do jogo.*

## Tom de voz

Clareza antes de jargão. Orientações curtas, exemplos contextualizados e explicações que ajudem o estudante a entender o motivo de uma resposta, em vez de apenas indicar acerto ou erro.

**03 / GAME DESIGN**

# Jornada e mecânicas

O ciclo de interação combina leitura, resolução, feedback e aplicação. A progressão curricular é complementada por revisão espaçada e por um teste de nivelamento.

| **Etapa**       | **Experiência do jogador**                                         |
|-----------------|--------------------------------------------------------------------|
| 1\. Descobrir   | Ler um cartão conceitual e observar um exemplo.                    |
| 2\. Praticar    | Responder escolhendo, digitando, montando ou preenchendo lacunas.  |
| 3\. Compreender | Consultar a explicação que acompanha a resposta.                   |
| 4\. Aplicar     | Resolver o desafio de encerramento do mundo com Python executável. |
| 5\. Consolidar  | Voltar às perguntas anteriores por meio da área Treinar.           |

## Quatro formatos de exercício

| **Formato** | **Competência mobilizada**                                        |
|-------------|-------------------------------------------------------------------|
| Escolha     | Reconhecer sintaxe, prever comportamento e comparar alternativas. |
| Digitação   | Produzir um resultado sem depender de opções visíveis.            |
| Montagem    | Ordenar blocos em uma estrutura de código coerente.               |
| Lacuna      | Recuperar elementos de sintaxe ou operações específicas.          |

## Nivelamento e autonomia

O teste de nivelamento permite que pessoas com conhecimento prévio não precisem necessariamente começar do início. A revisão espaçada busca reforçar conteúdos previamente vistos; não se presume que ela comprove domínio por si só.

**04 / GAME DESIGN**

# Mapa curricular: fundamentos

Os nomes e a sequência abaixo correspondem aos arquivos do índice publicado. Os objetivos de aprendizagem são uma interpretação conceitual dos temas, não novos níveis anunciados.

| **Mundo** | **Tema**         | **Objetivo de aprendizagem**                               |
|-----------|------------------|------------------------------------------------------------|
| 01        | Primeiros passos | Entender saída de dados, textos, operações e comentários.  |
| 02        | Tipos            | Reconhecer tipos de dados e suas diferenças.               |
| 03        | Variáveis        | Armazenar e reutilizar valores.                            |
| 04        | Decisões         | Aplicar raciocínio condicional.                            |
| 05        | Listas           | Organizar coleções e manipular elementos.                  |
| 06        | Dicionários      | Relacionar chaves e valores.                               |
| 07        | Funções          | Decompor tarefas e reutilizar comportamento.               |
| 08        | Erros e classes  | Introduzir tratamento de erros e organização de objetos.   |
| 09        | Pacotes          | Reconhecer bibliotecas e ampliar capacidades da linguagem. |

## Intenção pedagógica

Os primeiros mundos desenvolvem fundamentos que serão reutilizados nas aplicações de dados. Em particular, decisões, funções e coleções formam a ponte entre a escrita de instruções isoladas e o tratamento de problemas mais amplos.

## Marco de aprendizagem proposto

Ao terminar essa etapa, o estudante deve conseguir ler um programa curto, prever sua saída, localizar erros simples e combinar conceitos já aprendidos para resolver uma tarefa.

**05 / GAME DESIGN**

# Mapa curricular: dados e modelos

A segunda parte amplia a aplicação de Python para análise, visualização e introdução à aprendizagem de máquina.

| **Mundo** | **Tema**          | **Objetivo de aprendizagem**                                  |
|-----------|-------------------|---------------------------------------------------------------|
| 10        | NumPy             | Manipular dados numéricos e operações sobre arrays.           |
| 11        | pandas            | Ler, filtrar, agrupar e resumir tabelas.                      |
| 12        | Matplotlib        | Construir e interpretar visualizações.                        |
| 13        | Seaborn           | Explorar representações estatísticas.                         |
| 14        | Polars            | Conhecer outra abordagem de processamento tabular.            |
| 15        | Séries temporais  | Raciocinar sobre observações organizadas no tempo.            |
| 16        | Árvore de decisão | Compreender como um modelo de classificação escolhe divisões. |

## Dados reais e exemplos didáticos

O README identifica Comex Stat e ANAC como fontes de dados reais utilizadas no percurso. O mundo pandas inclui indicadores de voos e atrasos. O mundo final utiliza também exemplos didáticos de voos para ilustrar a árvore; exemplos simplificados não devem ser confundidos com uma avaliação empírica de um modelo real.

## O projeto final

O módulo de árvores de decisão introduz a impureza de Gini, a escolha de cortes, o crescimento recursivo e as condições de parada. A comparação com uma biblioteca pronta aproxima o estudante da prática sem ocultar a lógica do algoritmo. Não constitui uma trilha completa de machine learning.

**06 / GAME DESIGN**

# Missões de referência

Três exemplos baseados no conteúdo publicado demonstram a evolução da complexidade e o vínculo entre a explicação e o desafio.

## Missão 01 — Primeiro programa

O jogador aprende a exibir texto e resultados de operações. Os exercícios distinguem números de texto e trabalham a composição de instruções. O desafio final solicita duas linhas de saída: uma saudação e o resultado de uma multiplicação.

Evidência de aprendizagem: produzir a saída esperada e entender a diferença entre uma expressão numérica e uma string.

## Missão 11 — Investigar dados de voos

A unidade pandas apresenta DataFrames, leitura de arquivos, filtros e agrupamentos. A aplicação com indicadores da ANAC aproxima o estudante de questões como identificar registros e organizar informações de atraso por aeroporto ou período.

Evidência de aprendizagem: selecionar os dados relevantes e interpretar corretamente o resultado de uma agregação.

## Missão 16 — Entender uma árvore de decisão

O estudante investiga como um grupo de exemplos pode ser separado por uma pergunta binária. O índice de Gini quantifica a mistura de classes; a divisão escolhida minimiza a impureza ponderada dos grupos resultantes. O conteúdo apresenta ainda o crescimento recursivo e a profundidade máxima.

Evidência de aprendizagem: explicar por que um corte é preferível a outro e implementar o cálculo de Gini solicitado no desafio.

*Fontes: mundos 01-primeiros-passos.json, 11-pandas.json e 16-arvore-de-decisao.json do repositório.*

**07 / GAME DESIGN**

# Aprendizagem e acessibilidade

A experiência deve preservar a autonomia do estudante: errar é uma oportunidade de investigar e revisar, e não um motivo para interromper a aprendizagem.

## Recursos documentados

| **Recurso**       | **Papel na experiência**                                                   |
|-------------------|----------------------------------------------------------------------------|
| Treinar           | Revisão espaçada de perguntas já apresentadas.                             |
| Nivelamento       | Possibilidade de começar em um ponto compatível com conhecimentos prévios. |
| Modo sem conta    | Redução de barreiras de entrada.                                           |
| Conta opcional    | Sincronização do progresso com login Google ou GitHub.                     |
| Offline           | Continuidade de uso após a primeira visita, conforme descrito no README.   |
| Fonte alternativa | Opção de fonte legível.                                                    |
| Certificado       | Reconhecimento da conclusão da trilha.                                     |

## Critérios de avaliação propostos

Para validar a eficácia educacional, recomenda-se combinar acurácia na primeira tentativa, desempenho em revisão posterior, resolução de desafios sem pistas e capacidade de aplicar o conceito em um contexto diferente. O número de lições concluídas deve ser interpretado como engajamento, não como evidência suficiente de domínio.

## Acessibilidade a validar

Navegação por teclado, foco visível, leitura por tecnologia assistiva, ampliação de texto, contraste e mensagens de erro compreensíveis. Essas são recomendações de validação, não uma declaração de conformidade já demonstrada.

**08 / GAME DESIGN**

# Posicionamento e evolução

O Coral.py constitui a referência de uma possível coleção de jogos educativos, mantendo independência em relação aos demais projetos.

| **Projeto** | **Papel na coleção**                                                                                            |
|-------------|-----------------------------------------------------------------------------------------------------------------|
| Coral.py    | Programação em Python e aplicações iniciais em dados. Projeto publicado.                                        |
| Silk.web    | Criação para a web com HTML, CSS e JavaScript. Proposta conceitual.                                             |
| Hermit.rs   | Rust e raciocínio sobre sistemas. Proposta conceitual.                                                          |
| Sepia.lab   | Pensamento computacional, ciência de dados e IA, sem dependência inicial de uma linguagem. Proposta conceitual. |

## Diretrizes para evolução

Preservar a sequência de aprendizagem existente, avaliar quais tópicos exigem reforço e ampliar os exercícios de transferência de conhecimento. Novos mundos devem ter objetivos claros e integrar-se à jornada sem duplicar conteúdos por conveniência.

## Indicadores propostos

Retenção de conhecimento, abandono por mundo, taxa de conclusão de desafios, recorrência voluntária de revisão e acessibilidade percebida. A avaliação deve respeitar a privacidade e evitar transformar o tempo de tela em objetivo educacional.

## Governança e comunidade

O repositório informa licenças MIT para o código e CC BY 4.0 para o conteúdo das lições, com abertura a contribuições. A experiência publicada é independente da Python Software Foundation. Recomenda-se manter revisão editorial e pedagógica de cada nova contribuição.

**09 / GAME DESIGN**

# Fontes e decisões em aberto

Este GDD é uma documentação conceitual retrospectiva, baseada no projeto publicado. Não substitui o README técnico, a política de privacidade, nem uma auditoria independente da aplicação.

## Fontes primárias

1\. Coral.py — README e descrição dos recursos.  
https://github.com/YUCAVALCANTE/coral-py/blob/main/README.md

2\. Índice curricular — sequência oficial dos 16 mundos.  
https://github.com/YUCAVALCANTE/coral-py/blob/main/conteudo/indice.json

3\. Conteúdo curricular — mundos 01, 11 e 16.  
https://github.com/YUCAVALCANTE/coral-py/tree/main/conteudo/mundos

4\. Aplicação publicada — endereço indicado pelo README.  
https://yucavalcante.com/coral-py/

## Status das decisões

| **Confirmado na documentação publicada**                                            | **Proposta / não verificado**                                            |
|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| Gratuidade, idiomas, identidade 8-bit, mascote, 16 mundos e 33 lições.              | Paleta editorial deste GDD e marcos de competência.                      |
| Exercícios, desafios, revisão espaçada, nivelamento, acesso opcional e certificado. | Métricas de eficácia, testes com usuários e auditoria de acessibilidade. |
| Fontes de dados e licenças conforme README.                                         | Integração futura com Code Fauna e evolução de produto.                  |

Consulta ao repositório realizada em 11 de dezembro de 2026. A aplicação não foi testada diretamente nesta elaboração; características existentes são registradas conforme a documentação e os arquivos consultados.
