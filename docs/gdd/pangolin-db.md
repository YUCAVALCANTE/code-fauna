> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 50, na trilha Dados. Veja a [decisão 0058](../../decisoes/0058-pangolin-db-50o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Pangolin.db

*Shape it. Spread it. Trust it.*

Um jogo para aprender bancos de dados NoSQL e escolher o certo para cada problema.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

O Mercado das Pedras cresceu demais para um só livro de registros. Há catálogos que mudam toda semana, carrinhos que somem, rotas entre bancas e milhares de mensagens por minuto. Com o pangolim Pangolin, o jogador monta mosaicos de dados: documentos, chaves, colunas, grafos e vetores, e aprende que cada desenho responde bem a algumas perguntas e mal a outras.

**Área —** Bancos de dados NoSQL, modelagem por acesso e sistemas de dados distribuídos

**Posicionamento —** Core, sugestão de trilha Dados

**Mascote e direção de arte —** Pangolim. Mosaico de pedrinhas: imagens formadas por peças pequenas, com rejunte visível.

**Público —** Quem já conhece SQL básico, estudantes, pessoas de back-end e de dados que precisam escolher ou manter um banco não relacional.

**Entrada —** Consultas simples em SQL e leitura de JSON. Um teste curto de entrada, sem cadeado, indica o Mole.sql a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

O Mole.sql ensina o banco relacional, que segue sendo a primeira escolha para muitos sistemas. Falta na coleção o passo seguinte: o que fazer quando o formato varia, quando o acesso é sempre por uma chave, quando a relação é o próprio dado ou quando uma máquina não basta. O jogo ensina também a responder “aqui o relacional resolve melhor”.

## Limites de escopo

Não forma administrador de um produto, não prepara para prova de certificação e não ensina a operar servidores. Não trata NoSQL como evolução do SQL. Preço e desempenho de fornecedores não são comparados.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Partir das perguntas do sistema para desenhar os dados.

- Modelar documentos, decidindo entre embutir e referenciar.

- Usar chave-valor com expiração e explicar o que pode ser perdido.

- Escolher chave de partição e reconhecer partição sobrecarregada.

- Consultar caminhos em grafos e semelhança em vetores.

- Explicar réplicas, consistência e falhas sem repetir siglas decoradas, e defender a escolha de um banco.

## Universo narrativo

O mercado tem doze praças. No começo há uma banca e um caderno; no fim, várias cidades compram ao mesmo tempo. Quatro atos: Peça (01–03), documentos; Padrão (04–06), chaves, colunas e índices; Desenho (07–08), relações e semelhança; Praça (09–12), distribuir, falhar, escolher e migrar. Escolhas antigas continuam no chão: refazer um mosaico tem custo.

## Personagens

**Pangolin, mascote e guia —** Pangolim de escamas castanhas sobrepostas, focinho comprido e garras de cavar, que anda devagar segurando uma pedrinha entre as mãos. Enrola-se quando ouve “tanto faz”. Pergunta: “quem vai procurar isto, e como?”.

**Dona Suri —** Musaranho dona da banca mais movimentada. Só quer que a página abra rápido.

**Téo —** Calau que voa entre as cidades trazendo notícias atrasadas. Mostra, sem querer, o que é réplica desatualizada.

**Mestre Rejunte —** Cágado que guarda o livro antigo, em tabelas. Defende o relacional com bons argumentos e às vezes tem razão.

## Direção de arte

Tudo é mosaico: pedras, vidros foscos e cerâmica quebrada, em tamanhos levemente diferentes, assentados em rejunte claro. A luz rasante mostra a altura das peças. As figuras são formadas pela direção das pedras, sem contorno desenhado. Áreas de leitura são placas lisas de pedra.

O mapa é o piso do mercado visto de cima. Cada mundo concluído ganha suas peças; antes disso, só se vê o risco no cimento. Paleta: castanho, areia, verde-água, vermelho de telha e azul fosco.

**A arte ensina —** Uma peça é um valor; um desenho é um documento; o mesmo piso pode ser dividido em placas guardadas em lugares diferentes, que são as partições. Peças repetidas em dois desenhos mostram a duplicação proposital. O jogo avisa que, no banco, a cópia precisa ser atualizada, e a pedra não.

**Diferença para os vizinhos —** Centipede.chain usa azulejo quadrado, azul e branco, pintado; Armadillo.ts usa vitral com chumbo e luz atravessando. Aqui as peças são opacas, irregulares e muitas.

**A espécie —** Há oito espécies de pangolim, na África e na Ásia, todas ameaçadas pelo tráfico e com comércio internacional proibido pela CITES. Uma página conta isso com fonte e sem imagem de animal ferido.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Mole.sql —** Tabelas, junções e transações. Pangolin.db compara com elas e não as reensina.

**Beaver.flow —** Transporte e transformação de dados. Aqui o foco é onde e como guardar para uso da aplicação.

**Meerkat.bot —** Usa busca vetorial para responder perguntas. Aqui se entende o índice e seus limites.

**Falcon.cloud e Ant.api —** Serviços e sistemas distribuídos em geral. Aqui só o que afeta o dado.

**Octopus.alg —** Tabelas de espalhamento, árvores e grafos. Aqui essas estruturas aparecem em uso.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada tem três partes: as perguntas do mercado, o mosaico (os dados) e o medidor. O jogador organiza os dados, executa as perguntas e vê quantas peças foram lidas, em quantas placas, e quanto do dado estava desatualizado.

Nos mundos de distribuição, o tempo pode ser parado enquanto mensagens viajam entre cidades. O jogador corta uma ligação e observa o que cada cidade responde.

## Ciclo de uma missão

**1.** Listar as perguntas, com frequência e tolerância a atraso.

**2.** Desenhar os dados e prever o que será lido.

**3.** Executar e comparar com o medidor.

**4.** Provocar crescimento, mudança ou falha.

**5.** Ajustar, registrar o que ficou pior e justificar.

## Tipos de atividade

**Modelar —** Decidir o que fica junto, separado ou repetido.

**Consultar —** Escrever filtros, agregações e caminhos.

**Prever a leitura —** Dizer quantos documentos ou partições serão tocados.

**Quebrar —** Derrubar uma réplica e explicar as respostas.

**Escolher —** Defender um banco, inclusive o relacional.

## Feedback e progressão

O retorno separa quatro situações: resposta errada, resposta certa e cara, resposta certa agora e errada após uma mudança, e escolha sem justificativa. A primeira vitória vem em até dois minutos: montar o cartão de um produto que não cabia na tabela.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Peças para o mosaico do jogador, montado livremente, e um caderno de decisões com cada banco escolhido e o motivo. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Pebble

**Conteúdo —** Dado, registro, tabela e documento; JSON; por que existem bancos diferentes.

**Missão —** Guardar três produtos que não têm os mesmos campos.

**Aceite —** Vantagem e custo do formato flexível descritos.

## 02. Tray

**Conteúdo —** Documentos e coleções: criar, buscar, filtrar, alterar, remover; validação de formato.

**Missão —** Corrigir um catálogo em que preço ora é número, ora é texto.

**Aceite —** Regra de validação criada sem perder dados bons.

## 03. Pattern

**Conteúdo —** Embutir ou referenciar, duplicação, crescimento, atualização em vários lugares.

**Missão —** Desenhar pedidos, clientes e comentários.

**Aceite —** Escolha ligada às perguntas; lista sem limite evitada.

## 04. Index

**Conteúdo —** Índice simples, composto, ordem dos campos, custo de escrita, plano de execução.

**Missão —** Fazer a busca da Dona Suri ler menos peças.

**Aceite —** Leitura reduzida e índice inútil removido.

## 05. Pocket

**Conteúdo —** Chave-valor: expiração, cache, contador, fila, sessão, operação atômica e durabilidade.

**Missão —** Segurar o carrinho por 30 minutos sem deixar preço velho na vitrine.

**Aceite —** O que pode ser perdido está dito; dado velho tem prazo.

## 06. Shelves

**Conteúdo —** Colunas largas: chave de partição, chave de ordenação, série temporal, tabela por consulta.

**Missão —** Guardar as leituras das balanças e ler as últimas 24 horas.

**Aceite —** Consulta lê uma partição de tamanho limitado.

# 5. Currículo e mundos 07–12

## 07. Paths

**Conteúdo —** Grafos: nós, relações, propriedades, caminhos e padrões; comparação com junções.

**Missão —** Achar a rota de fornecedores e um grupo suspeito.

**Aceite —** Caminho correto; caso em que tabela bastava reconhecido.

## 08. Likeness

**Conteúdo —** Busca por texto e por vetores, semelhança, índice aproximado, filtro e avaliação.

**Missão —** Encontrar peças parecidas quando a pessoa não sabe o nome.

**Aceite —** Acerto medido em exemplos; semelhança distinguida de verdade.

## 09. Echo

**Conteúdo —** Réplicas, líder, atraso, quórum, leitura das próprias escritas, conflito.

**Missão —** Entender por que Téo viu um preço que já tinha mudado.

**Aceite —** Sequência de mensagens explicada; garantia adequada escolhida.

## 10. Slabs

**Conteúdo —** Particionamento, distribuição de chaves, partição quente, rebalanceamento, transação entre partições.

**Missão —** Sobreviver ao dia do festival.

**Aceite —** Carga distribuída sem impedir a consulta principal.

## 11. Crack

**Conteúdo —** Cópia de segurança e restauração, migração de formato, permissões, injeção em consultas, privacidade e exclusão.

**Missão —** Recuperar o mercado após uma migração errada.

**Aceite —** Restauração provada, e não suposta; acesso mínimo aplicado.

## 12. Plaza

**Conteúdo —** Projeto final: a camada de dados de um sistema, com escolha justificada.

**Missão —** Desenhar os dados de uma praça nova e atender uma mudança.

**Aceite —** Decisões, medidas, falhas e alternativa relacional documentadas.

# 6. Missão de referência e projeto final

## A praça que travou no festival

Quatro placas dividem o trabalho de receber 12.000 pedidos por minuto. Nos dias comuns tudo funciona. No festival, uma placa fica lotada e três ficam paradas. A chave de partição é a data do pedido.

**1.** Prever quantos pedidos cada placa recebe no festival.

**2.** Ver no medidor: todos têm a mesma data, então 12.000 vão para uma placa e zero para as outras.

**3.** Descartar a explicação fácil de que faltam placas: com oito, sete ficariam paradas.

**4.** Propor outra chave. Com o número do pedido, cada placa recebe perto de 3.000, mas a pergunta “pedidos da banca 12 hoje” passa a procurar em todas.

**5.** Chegar a uma chave que atenda à pergunta principal, como banca e data, e conferir se existe uma banca grande demais. Se houver, dividir só ela em partes e somar na leitura.

**Critério de conclusão —** Nenhuma placa passa do limite no teste, a pergunta principal lê poucas partições e o jogador diz qual consulta ficou mais cara.

**Transferência —** Em outro caso, um documento de produto guarda todos os comentários em uma lista. Ele cresce até esbarrar no limite de tamanho do documento. Trocar a chave não ajuda; o problema agora é o que foi embutido.

## Projeto final: A praça nova

Receber um conjunto de perguntas, volumes e tolerâncias, e entregar modelo, dados de exemplo, consultas, índices, plano de falha e plano de migração. O jogador pode usar um ou dois tipos de banco, e “um banco relacional basta” é resposta válida se for provada. No meio do projeto surge uma pergunta nova, que o desenho não previa.

## Rubrica de avaliação (proposta)

- Modelo coerente com as perguntas (35%).

- Medidas de leitura, crescimento e distribuição (25%).

- Falha, recuperação e privacidade (25%).

- Defesa da escolha e do que ficou pior (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o balcão de perguntas, a oficina do mosaico, o medidor, a sala das cidades (réplicas) e o caderno de decisões. No celular, documentos aparecem como cartões que abrem e fecham.

## Acessibilidade e localização

Documentos e grafos têm versão em lista; placas são identificadas por nome e textura; o caminho das mensagens entre cidades tem linha do tempo em texto.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Motores didáticos próprios, no navegador, para documento, chave-valor, colunas largas, grafo e vetor. Eles implementam só o necessário e dizem isso. A linguagem de consulta de documentos segue de perto a sintaxe mais conhecida do mercado; a de grafos se apoia no padrão ISO GQL. Cada mundo mostra ao lado como a mesma ideia aparece em produtos reais.

A distribuição é uma simulação reproduzível, com mensagens, atraso e falha controlados. O projeto final pode ser exportado com dados e instruções para rodar em bancos reais no computador.

## Etapas do produto

**MVP —** Mundos 01–05, com documentos, índices e chave-valor.

**Expansão —** Mundos 06–08, com colunas, grafos e vetores; depois 09–12, com distribuição e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Toda consulta ensinada é executada também no produto real de referência, com a versão registrada, e a diferença para o motor didático é documentada.

- Toda simulação de falha produz o mesmo resultado com a mesma semente.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Motor didático ensinar comportamento que não existe; curso virar lista de produtos; moda no lugar de critério; licenças mudarem. Mitigar com comparação automática com bancos reais, missões guiadas por perguntas, alternativa relacional sempre presente e revisão de licenças a cada ciclo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Documentação de MongoDB, Redis, Valkey, Apache Cassandra e Neo4j, padrão ISO/IEC 39075 (GQL), artigos clássicos de sistemas distribuídos e CITES para o pangolim.

Conferido em 29/12/2026:

- MongoDB 9.0, disponível desde 29 de setembro de 2026: mongodb.com/company/newsroom

- Redis voltou a ter licença aberta (AGPLv3) na versão 8, e o Valkey segue como projeto separado: infoworld.com e theregister.com

A conferir antes da produção: versões e licenças dos demais produtos, limite de tamanho de documento e situação das oito espécies.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. “Pangolin” também é nome de um projeto aberto de acesso remoto a redes; pesquisar marca antes de página pública. Falta decidir se o motor de documentos segue a sintaxe do MongoDB, que é a mais conhecida, ou uma forma neutra. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
