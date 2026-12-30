> **Nota (30/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 49, na trilha Dados. Veja a [decisão 0050](../../decisoes/0050-peacock-r-49o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Peacock.r

*Load it. Tidy it. Tell it.*

Um jogo para aprender R e contar histórias com dados.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

No Ateliê Ocelo, cada folha de papel marmorizado sai diferente, e os cadernos de anotação também: datas trocadas, nomes repetidos, números que são texto. O pavão Peacock gosta de aparecer, mas aprendeu que cor sem dado é só enfeite. O jogador aprende R para arrumar os cadernos, comparar, desenhar gráficos e publicar um relatório que outra pessoa consiga refazer.

**Área —** Linguagem R, análise de dados, visualização e relatórios reproduzíveis

**Posicionamento —** Core, sugestão de trilha Dados

**Mascote e direção de arte —** Pavão-azul (Pavo cristatus). Papel marmorizado: tintas flutuando sobre água, penteadas e transferidas para a folha.

**Público —** Estudantes e profissionais de saúde, ciências sociais, biologia, economia e pesquisa; quem usa planilha e quer ir além; quem sabe Python e precisa ler R.

**Entrada —** Nenhuma programação anterior. Ajuda ter usado uma planilha.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

R é muito usado em pesquisa, saúde e estatística, áreas em que a pessoa aprende a programar por causa de uma pergunta, e não o contrário. A coleção ensina Python (Coral.py), estatística (Finch.stat) e raciocínio visual sem código (Bowerbird.viz). Falta a linguagem que junta os três. Uma comparação com um mapa de estudos de IA enviado pelo autor já havia apontado R como ausência.

## Limites de escopo

Não repete um curso de estatística, não ensina a criar pacotes para publicação nem aplicações web completas. Não disputa qual linguagem é melhor. Aprendizado de máquina é apenas citado.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Usar vetores, tabelas, listas e funções de R, prevendo conversões automáticas.

- Importar, conferir e arrumar dados sem alterar o original.

- Filtrar, resumir e juntar tabelas, conferindo o número de linhas.

- Construir gráficos em camadas e justificar cada escolha.

- Ajustar e interpretar um modelo simples com cautela.

- Entregar um relatório que roda do começo ao fim em outro computador.

## Universo narrativo

O ateliê vende papéis, dá oficinas e guarda décadas de cadernos. Cada mundo parte de um caderno real para o ateliê e termina com uma decisão. Quatro atos: Tinta (01–03), a linguagem; Banho (04–07), arrumar e juntar; Pente (08–09), desenhar e comparar; Folha (10–12), automatizar, relatar e publicar.

## Personagens

**Peacock, mascote e guia —** Pavão-azul de cauda longa, quase sempre fechada. Só abre a cauda quando o gráfico está pronto e tem fonte. É vaidoso, bem-humorado e aceita correção. Pergunta: “bonito, mas mostra o quê?”.

**Dona Pavoa —** Mestra do ateliê, de plumagem discreta. Lê o caderno antes de qualquer cor e encontra o que falta.

**Galinhola —** Aprendiz que copia comandos sem saber o que fazem.

**Avô Faisão —** Fez trinta anos de cadernos à mão, com códigos próprios que ninguém documentou.

## Direção de arte

Papel marmorizado: veios, pedras, ondas e penas formadas por tinta sobre água, com cores que se encostam sem se misturar. Existe um padrão tradicional chamado justamente pavão, com olhos parecidos com os da cauda; ele aparece uma vez, no mundo final. Textos, tabelas e gráficos ficam sobre papel liso.

O mapa é um livro de amostras. Mundo não visitado é folha branca; em andamento, a tinta está na água; concluído, a folha está impressa. Paleta: azul-pavão, verde, ouro velho, vinho e marfim.

**A arte ensina —** Cada passagem do pente muda o padrão e parte do estado anterior, como as etapas de uma análise. A folha impressa não volta para a água: por isso o original é guardado. O jogo avisa que, ao contrário da marmorização, uma análise bem escrita produz sempre o mesmo resultado.

**Diferença para os vizinhos —** Rhino.class é batique, com cera e trama de tecido; Finch.stat é caderno naturalista; Bowerbird.viz são objetos fotografados. Aqui há veio fluido, papel e encadernação.

**Respeito à origem —** A arte do papel marmorizado tem tradição forte na Turquia, com o nome ebru, reconhecida pela UNESCO, além de escolas no Japão e na Europa. O jogo credita e cria padrões próprios.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Coral.py —** Programação geral com Python. Uma tabela de equivalências ajuda quem vem de lá.

**Finch.stat —** Conceitos de estatística. Peacock.r executa a análise e encaminha para o conceito.

**Bowerbird.viz —** Raciocínio de visualização sem código. Aqui o gráfico é escrito.

**Squirrel.sheet —** Planilhas. O mundo 04 recebe uma planilha bagunçada e mostra por que mudar de ferramenta.

**Mole.sql e Turtle.geo —** Junções em banco e mapas, com encaminhamento.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada tem três partes: o código, a tabela e a folha. Cada linha de código executada mostra o que mudou na tabela, com destaque para linhas que surgiram, sumiram ou mudaram de tipo. No gráfico, cada camada pode ser ligada e desligada.

Um selo de reprodução acompanha a missão: ele só acende quando tudo roda do zero, na ordem escrita, a partir do arquivo original.

## Ciclo de uma missão

**1.** Ler a pergunta e olhar a tabela antes de calcular.

**2.** Prever o número de linhas e a ordem de grandeza.

**3.** Escrever um passo e observar o que mudou.

**4.** Conferir com uma conta independente ou um gráfico.

**5.** Rodar do zero e escrever a resposta em uma frase.

## Tipos de atividade

**Prever —** Dizer tipo, tamanho ou valor antes de executar.

**Arrumar —** Transformar um caderno em tabela sem perder informação.

**Desenhar —** Montar um gráfico camada por camada.

**Desconfiar —** Encontrar o passo que produziu um número bonito e falso.

**Relatar —** Ligar resultado, incerteza e decisão.

## Feedback e progressão

O retorno separa quatro situações: erro de sintaxe, aviso que merece atenção, resultado errado sem aviso e conclusão exagerada. Avisos de R são ensinados como informação, e não escondidos. A primeira vitória vem em até dois minutos: descobrir o papel mais vendido.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Tintas e pentes para criar folhas próprias na oficina livre, que podem servir de capa ao relatório final. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Drop

**Conteúdo —** Console, objetos, vetores, operações em conjunto, funções e ajuda.

**Missão —** Somar as vendas da semana sem escrever um laço.

**Aceite —** Operação sobre o vetor inteiro prevista e explicada.

## 02. Ink

**Conteúdo —** Tipos, conversão automática, texto, fator, data, valor ausente.

**Missão —** Descobrir por que a média de folhas saiu absurda.

**Aceite —** Tipo conferido antes da conta; ausente tratado de propósito.

## 03. Drawer

**Conteúdo —** Listas, tabelas, seleção de linhas e colunas, estrutura do objeto.

**Missão —** Encontrar o pedido perdido no caderno do Avô Faisão.

**Aceite —** Seleção correta, inclusive quando nada é encontrado.

## 04. Ledger

**Conteúdo —** Projeto, caminhos, importação de CSV e planilha, codificação, separador decimal.

**Missão —** Abrir um arquivo com vírgula decimal e acentos quebrados.

**Aceite —** Original intacto e importação documentada.

## 05. Comb

**Conteúdo —** Filtrar, escolher, criar, ordenar, agrupar e resumir, com encadeamento de passos.

**Missão —** Descobrir qual oficina dá prejuízo.

**Aceite —** Resumo conferido com o total geral.

## 06. Tidy

**Conteúdo —** Formato longo e largo, separar e unir colunas, duplicatas, dicionário de dados.

**Missão —** Transformar meses espalhados em colunas em uma tabela usável.

**Aceite —** Uma observação por linha; nenhuma informação perdida.

# 5. Currículo e mundos 07–12

## 07. Join

**Conteúdo —** Junções, chaves, linhas sem par, multiplicação de linhas.

**Missão —** Juntar vendas e clientes sem inventar dinheiro.

**Aceite —** Número de linhas e soma previstos e conferidos.

## 08. Plume

**Conteúdo —** Gramática de gráficos: dados, mapeamento, geometria, escala, facetas, tema e exportação.

**Missão —** Mostrar a queda das vendas sem enganar.

**Aceite —** Gráfico legível sem cor, com escala, unidade e fonte.

## 09. Pattern

**Conteúdo —** Resumo, distribuição, comparação de grupos, intervalo, regressão simples e resíduos.

**Missão —** Verificar se o papel mais grosso dura mais.

**Aceite —** Efeito e incerteza relatados; causa não afirmada sem base.

## 10. Rhythm

**Conteúdo —** Funções próprias, repetição, condições, mensagens de erro, testes simples.

**Missão —** Gerar o resumo das doze lojas sem copiar e colar.

**Aceite —** Função testada com loja vazia e nome repetido.

## 11. Binding

**Conteúdo —** Relatório com código e texto, parâmetros, versões de pacotes, dados pessoais, licença.

**Missão —** Entregar um relatório que rode no computador da Dona Pavoa.

**Aceite —** Reprodução do zero e dados pessoais removidos.

## 12. Peacock Leaf

**Conteúdo —** Projeto final: da pergunta ao relatório publicado.

**Missão —** Abrir a cauda com uma história bem contada.

**Aceite —** Relatório reproduzível, honesto e útil para uma decisão.

# 6. Missão de referência e projeto final

## A média que encolheu

O caderno traz a quantidade de folhas de quatro pedidos: 12, 8, 30 e 8. A média é 14,5. Galinhola rodou a análise e obteve 2,25, sem nenhum erro na tela.

```r
folhas <- factor(c("12", "8", "30", "8"))
mean(as.numeric(folhas))
#> [1] 2.25
```

**1.** Estimar a média de cabeça e perceber que 2,25 é impossível: o menor pedido tem 8 folhas.

**2.** Olhar a estrutura do objeto e descobrir que é um fator, e não um número.

**3.** Ver o que `as.numeric` devolveu: 1, 3, 2, 3. São as posições das categorias, ordenadas como texto: "12", "30", "8".

**4.** Converter pelo texto, com `as.numeric(as.character(folhas))`, e chegar a 14,5.

**5.** Voltar à origem: por que a coluna virou categoria? Corrigir na importação e registrar.

**Critério de conclusão —** A média está certa, a causa foi corrigida no início do processo e o jogador deixou uma conferência que acusaria o problema se ele voltasse.

**Transferência —** Em outro caso, os tipos estão certos, mas o faturamento dobra depois de juntar vendas e clientes. Um cliente está cadastrado duas vezes. Conferir tipos não ajuda; é preciso conferir chaves e número de linhas.

## Projeto final: A folha do pavão

Escolher uma pergunta e um conjunto de dados público fornecido, ou trazer o próprio, sem dados pessoais. Entregar importação, limpeza documentada, resumo, pelo menos dois gráficos com funções diferentes, uma comparação com incerteza e um texto de uma página para quem vai decidir. Outra pessoa, ou o verificador do jogo, precisa conseguir rodar tudo do zero. O projeto é exportado com dados, código e relatório.

## Rubrica de avaliação (proposta)

- Limpeza, tipos e junções conferidos (30%).

- Análise e interpretação proporcionais aos dados (30%).

- Gráficos claros e honestos (20%).

- Reprodução, organização e texto (20%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o tanque (código), a tabela, a folha (gráfico), o livro de amostras e o varal de relatórios. No celular, tabela larga vira cartões por linha e o editor tem barra de símbolos de R.

## Acessibilidade e localização

Todo gráfico tem descrição e tabela equivalente; as paletas são conferidas para daltonismo; o padrão marmorizado nunca fica sob texto; mudanças na tabela são anunciadas em palavras.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

R de verdade no navegador, com o projeto aberto webR, sem conta e sem servidor. A versão 0.6.0, de junho de 2026, traz R 4.6.0. Falta medir o download e o tempo em celular simples, em especial com os pacotes de tabelas e gráficos. Se pesar demais, os primeiros mundos usam apenas o R básico e os pacotes são carregados quando necessários.

Os pacotes escolhidos ficam com versão fixa e cópia própria, para que uma missão não mude sozinha.

## Etapas do produto

**MVP —** Mundos 01–05, do primeiro vetor ao resumo por grupo.

**Expansão —** Mundos 06–09, com arrumação, junção, gráfico e comparação; depois 10–12, com funções, relatório e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Toda resposta é executada na versão adotada de R, e o exemplo também é conferido em R no computador.

- Exercícios aceitam o R básico e os pacotes quando o resultado é o mesmo, salvo quando a missão ensina uma ferramenta específica.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Download pesado; decorar comandos; gráfico bonito valer mais que o certo; repetir Finch.stat. Mitigar com teste do motor primeiro, previsão antes de executar, rubrica que pontua a conferência e encaminhamento para o conceito.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Projeto R, documentação do webR, documentação dos pacotes de tabelas, gráficos e relatórios, UNESCO para o ebru e bases públicas brasileiras com licença conhecida.

Conferido em 29/12/2026:

- webR 0.6.0 com R 4.6.0: opensource.posit.co/blog/2026-06-18_webr-0-6-0

A conferir antes da produção: licenças do webR e dos pacotes distribuídos junto, e o exemplo da missão de referência, que ainda não foi executado em R neste documento.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. “Peacock” também é nome de um serviço de vídeo dos Estados Unidos; pesquisar marca antes de página pública. Falta decidir se o curso começa pelo R básico, como proposto, ou direto pelos pacotes mais usados. Rhino.class já tem um pavão-verde como personagem; aqui o pavão é o azul, e os desenhos precisam ser claramente diferentes. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
