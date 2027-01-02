> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 56, na trilha Produto e design. Veja a [decisão 0064](../../decisoes/0064-bat-a11y-56o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção. O teste com pessoas com deficiência, previsto no texto, ainda não foi feito.

# Bat.a11y

*Listen. Feel. Open the way.*

Um jogo para aprender a criar sites e aplicativos que todo mundo consegue usar.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

Na Gruta do Eco, as portas são bonitas e muita gente não consegue abrir. Algumas não têm maçaneta para quem usa teclado, outras só avisam pela cor. A morcega Bat se guia pelo som e mostra ao jogador a mesma página de muitas formas: ouvida, ampliada, sem mouse, sem cor, com pressa e com cansaço. A tarefa é abrir caminho sem criar uma porta dos fundos.

**Área —** Acessibilidade digital para web, com noções de aplicativos

**Posicionamento —** Studio, trilha Produto e design, depois de Parrot.copy

**Mascote e direção de arte —** Morcego. Papel em relevo: formas gravadas, dobradas e recortadas, que se percebem pela sombra e pelo toque.

**Público —** Pessoas de desenvolvimento, design, conteúdo, testes e produto; quem recebeu a tarefa de “deixar acessível” e não sabe por onde começar.

**Entrada —** HTML básico. Um teste curto de entrada, sem cadeado, indica o Silk.web a quem precisar. Quem não programa pode seguir uma rota de avaliação, com as mesmas missões e outra forma de responder.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Em fevereiro de 2026, a análise anual da WebAIM encontrou falhas detectáveis em 95,9% de um milhão de páginas iniciais, com média de 56,1 erros por página. Os mais comuns são simples: contraste baixo, imagem sem texto alternativo e campo sem rótulo. O Morpho.ux apresenta o tema em um módulo; aqui ele vira prática completa, com código, leitor de tela e teste. O “a11y” do nome é a abreviação usada na área: a, onze letras, y.

## Limites de escopo

Não certifica sites, não dá parecer jurídico e não substitui o teste com pessoas com deficiência. Simulações servem para achar barreiras no produto, e não para “sentir como é” ter uma deficiência. Documentos, jogos e hardware são citados e encaminhados.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Reconhecer barreiras visuais, motoras, auditivas, cognitivas e situacionais.

- Escolher o elemento HTML correto antes de recorrer a atributos especiais.

- Garantir teclado, foco, ordem, rótulo, contraste, ampliação e mensagens.

- Usar um leitor de tela para tarefas básicas e interpretar o que ele anuncia.

- Avaliar uma página com ferramenta, inspeção e pessoas, sabendo o limite de cada uma.

- Priorizar correções pelo impacto e evitar que a barreira volte.

## Universo narrativo

A gruta é um serviço enorme, com salas de compra, notícia, vídeo e matrícula. Quatro atos: Eco (01–03), perceber e estruturar; Passagem (04–06), alcançar e preencher; Salão (07–09), entender, ouvir e interagir; Saída (10–12), avaliar, sustentar e entregar. Uma sala corrigida fica aberta para os moradores nos mundos seguintes.

## Personagens

**Bat, mascote e guia —** Morcega frugívora pequena, de orelhas grandes e asas que se dobram como papel. Enxerga, ao contrário do que dizem, e usa o eco para se guiar. É direta e detesta pena. Pergunta: “dá para terminar a tarefa, ou só para entrar?”.

**Íris —** Coruja cega de nascença, programadora, que usa leitor de tela em velocidade alta. Especialista, e não lição de vida.

**Caio —** Jabuti com tremor nas patas, que navega por teclado e por voz. Faz compras e reclama do frete.

**Mel —** Preá com dislexia e TDAH, que coordena a equipe. Mostra barreiras que nenhuma ferramenta aponta.

**Lume —** Mariposa que projeta as fachadas da gruta e aprende que beleza e acesso não brigam.

## Direção de arte

Papel grosso em camadas, com relevo seco, dobra, recorte e sombra suave de luz lateral. A cor vem do próprio papel, e não de brilho. Texturas diferentes marcam regiões. Quando houver braile, ele estará correto, em tamanho e espaçamento reais, e com tradução ao lado: nunca como enfeite.

O relevo branco sobre branco é bonito e tem pouco contraste. Por isso existe uma regra: relevo é cenário; toda informação, texto e controle usa tinta escura sobre papel liso, com contraste conferido.

O mapa é uma planta da gruta em relevo, com versão em lista desde o primeiro dia. Paleta: papel cru, azul-noite, terracota, verde-musgo e amarelo-claro.

**A arte ensina —** A mesma forma pode ser vista, tocada e descrita. Um caminho com mais de um sinal continua claro quando um deles falta. O jogo avisa que a tela não tem relevo de verdade e que a descrição precisa fazer esse trabalho.

**Diferença para os vizinhos —** Finch.stat usa papel ilustrado e recortes de caderno; Koala.app é feltro; Bear.price é glacê em relevo. Aqui o papel é liso, sem desenho impresso, e a forma vem da sombra.

**A espécie —** Morcegos espalham sementes, polinizam plantas e comem insetos. Uma página desfaz o mito de que são cegos e explica o que fazer ao encontrar um: não tocar e chamar o serviço de saúde ou de zoonoses do município.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Morpho.ux —** Experiência completa, com um módulo de acessibilidade. Quem já fez pula o começo pelo diagnóstico.

**Parrot.copy (proposta) —** Como escrever rótulo, erro e texto alternativo. Bat garante que cheguem à pessoa.

**Silk.web e Armadillo.ts —** HTML, CSS, JavaScript e componentes.

**Gecko.test e Termite.cicd —** Testes automáticos e verificação contínua, com encaminhamento.

**Koala.app —** Aplicativos móveis, em que os mesmos princípios valem com outras ferramentas.

# 3. Mecânicas e ciclo de jogo

## Interação central

A mesma página aparece em quatro passagens: visual, teclado, leitura (o que um leitor de tela anunciaria) e ampliada. O jogador precisa terminar uma tarefa em cada uma, encontra a barreira e corrige o código ou escreve a correção esperada. As quatro mudam ao mesmo tempo.

A passagem de leitura é uma aproximação em texto e voz opcional, e o jogo diz isso. Em três missões, quem puder usa o leitor de tela do próprio aparelho, com guia de comandos e uma saída fácil; há alternativa equivalente.

## Ciclo de uma missão

**1.** Receber uma tarefa real: comprar, matricular, assistir.

**2.** Prever onde ela vai travar em cada passagem.

**3.** Percorrer sem corrigir nada e registrar a barreira.

**4.** Corrigir do jeito mais simples possível.

**5.** Repetir a tarefa inteira e conferir se nada piorou para outra pessoa.

## Tipos de atividade

**Percorrer —** Terminar a tarefa sem mouse, sem ver ou com zoom.

**Corrigir —** Mudar HTML, CSS ou comportamento.

**Descrever —** Decidir se a imagem precisa de texto e qual.

**Avaliar —** Relacionar barreira, critério, impacto e correção.

**Priorizar —** Escolher o que resolver primeiro com pouco tempo.

## Feedback e progressão

O retorno separa quatro situações: barreira continua, correção criou outra, código passa na ferramenta e falha na tarefa, e prioridade sem relação com o impacto. A primeira vitória vem em até dois minutos: percorrer uma página só com a tecla Tab e achar onde o foco some.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Folhas de papel para montar e dobrar cenas próprias, com descrição escrita pelo jogador, e uma lista de verificação pessoal, exportável. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Echo

**Conteúdo —** Pessoas, barreiras, modelo social, situações permanentes, temporárias e passageiras; tecnologias assistivas.

**Missão —** Descobrir por que cinco moradores não terminam a mesma compra.

**Aceite —** Barreira atribuída ao produto, e não à pessoa.

## 02. Folds

**Conteúdo —** HTML semântico, títulos, regiões, listas, idioma, nome da página e ordem de leitura.

**Missão —** Dar estrutura a uma página feita só de caixas.

**Aceite —** Página compreensível sem estilo e por títulos.

## 03. Ink

**Conteúdo —** Contraste, cor como único sinal, tamanho, espaçamento, ampliação, refluxo, modo escuro.

**Missão —** Tornar o quadro de horários legível a 400%.

**Aceite —** Contraste medido; nada cortado ou escondido.

## 04. Handrail

**Conteúdo —** Teclado, foco visível, ordem, atalhos, armadilha de foco, pular conteúdo, tamanho do alvo, alternativa ao arrastar.

**Missão —** Comprar um ingresso sem mouse.

**Aceite —** Tarefa completa, com foco sempre visível.

## 05. Tags

**Conteúdo —** Imagens informativas, decorativas e complexas; ícones, botões e links com nome; gráficos.

**Missão —** Decidir o que dizer de vinte imagens.

**Aceite —** Texto adequado ao contexto; decoração ignorada.

## 06. Counter

**Conteúdo —** Rótulo, instrução, grupo, erro, preenchimento automático, tempo, autenticação e revisão.

**Missão —** Terminar a matrícula com um erro no caminho.

**Aceite —** Erro anunciado, ligado ao campo e corrigível.

# 5. Currículo e mundos 07–12

## 07. Echoes

**Conteúdo —** Áudio, vídeo, legenda, transcrição, audiodescrição, Libras, movimento, piscar e reprodução automática.

**Missão —** Abrir a aula em vídeo para todos.

**Aceite —** Alternativas equivalentes; controle nas mãos da pessoa.

## 08. Machinery

**Conteúdo —** Nome, papel e estado; quando usar ARIA; abas, menu, janela, avisos dinâmicos e página que muda sem recarregar.

**Missão —** Consertar um menu que só o mouse abre.

**Aceite —** Elemento nativo preferido; estado anunciado corretamente.

## 09. Quiet

**Conteúdo —** Carga cognitiva, linguagem, previsibilidade, distração, ajuda, prazo e memória.

**Missão —** Simplificar o pagamento para um dia ruim.

**Aceite —** Passos reduzidos sem esconder informação.

## 10. Lantern

**Conteúdo —** Avaliação: ferramenta, inspeção, tecnologia assistiva e pessoas; critérios, níveis, amostra, relato e ética.

**Missão —** Descobrir o que a nota 100 da ferramenta não viu.

**Aceite —** Achados com evidência, impacto e limite do método.

## 11. Keystone

**Conteúdo —** Lei, normas, sistema de componentes, testes automáticos, política, compras e canal de retorno.

**Missão —** Impedir que a barreira volte na próxima entrega.

**Aceite —** Prevenção em mais de uma etapa, com responsável.

## 12. Open Cave

**Conteúdo —** Projeto final: avaliar e corrigir um serviço completo.

**Missão —** Reabrir a gruta.

**Aceite —** Tarefas concluídas em todas as passagens, com relatório e limites.

# 6. Missão de referência e projeto final

## O botão que não existia

A loja tem um botão bonito de finalizar compra. Com o mouse, funciona. Caio aperta Tab muitas vezes e nunca chega nele. Íris nem fica sabendo que ele existe como botão.

```html
<div class="botao" onclick="finalizar()">Finalizar compra</div>
```

**1.** Prever o que acontece com Tab, com Enter e na passagem de leitura.

**2.** Percorrer: o foco pula do cupom para o rodapé, e a leitura anuncia só um texto solto.

**3.** Descartar o conserto por partes. Acrescentar `tabindex` faz o foco chegar, mas Enter e Espaço continuam sem funcionar. Acrescentar `role="button"` muda o anúncio, e não o comportamento.

**4.** Usar o elemento que já faz tudo isso:

```html
<button type="button" class="botao" onclick="finalizar()">
  Finalizar compra
</button>
```

**5.** Conferir foco visível e contraste. Texto cinza #999999 sobre branco tem contraste de 2,85 para 1, abaixo do mínimo de 4,5 para 1 em texto comum. O cinza #767676 chega a 4,54.

**Critério de conclusão —** A compra termina por teclado e por leitura, o foco é visível, o contraste passa e o jogador explica por que o elemento nativo é melhor que três remendos.

**Transferência —** O botão agora é correto, mas o pagamento falha e a única pista é uma borda vermelha em um campo. Trocar elementos não resolve: é preciso dizer o erro em texto, ligá-lo ao campo e fazer com que seja anunciado.

## Projeto final: A gruta aberta

Escolher um serviço fictício fornecido ou um site próprio, com autorização. Definir três tarefas essenciais, avaliar nas quatro passagens, corrigir pelo menos seis barreiras de tipos diferentes e entregar relatório com evidência, impacto, critério, correção e o que ainda não foi testado. Na rota sem código, o jogador escreve correções que outra pessoa consiga executar. No meio do projeto, entra um componente novo de terceiros, inacessível.

## Rubrica de avaliação (proposta)

- Tarefas concluídas nas quatro passagens (35%).

- Correções simples, corretas e sem efeito colateral (25%).

- Avaliação com evidência e prioridade (25%).

- Prevenção, linguagem respeitosa e limites (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a planta da gruta, as quatro passagens, a bancada de código, o caderno de achados e a oficina de papel. No celular, uma passagem por vez, com troca por botão.

## Acessibilidade e localização

Este jogo precisa ser o mais acessível da coleção, porque é o próprio assunto. Todas as missões podem ser concluídas com leitor de tela, só com teclado, com voz e com ampliação de 400%. Missões de contraste têm valores numéricos, para que uma pessoa cega também as resolva. Sons têm texto, e vídeos próprios têm legenda, transcrição e, no lançamento, Libras nas aulas principais.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Páginas de treino isoladas no navegador, com HTML real e sem servidor. A passagem de leitura é calculada a partir da estrutura da página e comparada com leitores de tela de verdade durante a produção, com as diferenças documentadas. Uma ferramenta aberta de verificação automática aponta parte das falhas, e o jogo mostra o que ela não enxerga.

O editor de código é a peça mais arriscada: editores ricos costumam ser difíceis com leitor de tela. Testar com usuários antes de escolher; a alternativa é um campo de texto simples.

## Etapas do produto

**MVP —** Mundos 01–04 e as quatro passagens.

**Expansão —** Mundos 05–09, com imagem, formulário, mídia e componentes; depois 10–12, com avaliação, prevenção e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Pessoas com deficiência participam, com pagamento sempre que houver verba, da criação e do teste, e não só da conferência final.

- Cada missão é concluída com pelo menos dois leitores de tela, em computador e celular.

- Personagens e textos são revisados por pessoas com as deficiências representadas.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Ensinar lista de regras em vez de tarefa; simulação virar imitação; o próprio jogo falhar; arte em relevo perder contraste. Mitigar avaliando a tarefa concluída, enquadrando a barreira no produto, auditoria a cada lote e a regra de separar relevo de informação.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

WCAG 2.2 e guias do W3C, ABNT NBR 17225, Lei Brasileira de Inclusão, eMAG, WebAIM, documentação dos leitores de tela e organizações de pessoas com deficiência.

Conferido em 29/12/2026:

- Falhas em um milhão de páginas iniciais, fevereiro de 2026 (contraste baixo em 83,9%, imagem sem alternativa em 53,1%, campo sem rótulo em 51%): webaim.org/projects/million

- ABNT NBR 17225, de março de 2025, com requisitos e recomendações para a web: teletime.com.br

- WCAG 3 ainda é rascunho incompleto, sem data firme, e não substituirá de imediato a WCAG 2: w3.org/WAI/WCAG3. O curso usa a WCAG 2.2.

- Contrastes da missão de referência conferidos por cálculo.

A conferir antes da produção: situação da regulamentação da acessibilidade digital na Lei Brasileira de Inclusão e orientação de saúde sobre morcegos.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram aprovados pelo autor em 29/12/2026. O nome precisa de pesquisa de marca, e “a11y” precisa de explicação falada, porque um leitor de tela pode soletrá-lo; a descrição ao lado do nome resolve parte disso. Falta o autor confirmar a rota sem código e o custo de Libras e de testes com pessoas com deficiência. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
