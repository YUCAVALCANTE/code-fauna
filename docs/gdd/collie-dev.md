> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 42, na trilha Engenharia de software. Veja a [decisão 0039](../../decisoes/0039-collie-dev-42o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção. **02/01/2027:** entrou a missão extra "Boa especificação" (mundo 03), que não conta para o certificado.

# Collie.dev

*Brief it. Check it. Own it.*

Um jogo para aprender a programar com agentes de IA sem perder o controle do código.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

Na Fazenda Lousa, a border collie Collie recebeu um ajudante que nunca cansa: um agente que escreve código. Ele é rápido, prestativo e às vezes muito seguro de si quando está errado. O jogador aprende a dar uma tarefa clara, dividir o trabalho, ler o que voltou, provar que funciona e recusar o que não serve.

**Área —** Desenvolvimento de software com agentes de IA: especificação, contexto, revisão, testes e segurança

**Posicionamento —** Core, sugestão de trilha Engenharia de software

**Mascote e direção de arte —** Border collie. Giz em lousa: traço branco e colorido, apagado e refeito, com o pó à mostra.

**Público —** Quem já programa um pouco e usa, ou quer usar, um agente; estudantes que recebem código pronto e não sabem se confiam; equipes que precisam de um combinado.

**Entrada —** Saber ler Python básico: funções, listas, condições e um teste simples. Um teste curto de entrada, sem cadeado, indica o Coral.py a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. No ar, completo desde 29/12/2026 ([jogar](https://yucavalcante.com/collie-dev/)).

## Por que este jogo

Na pesquisa de 2026 do Stack Overflow, 66% de quem respondeu à pergunta usa assistentes ou agentes de código no trabalho. Pedir ficou fácil; saber o que pedir e julgar a resposta continua sendo a parte difícil. A coleção ensina a usar IA com crítica (Lynx.ai) e a construir aplicações com IA (Meerkat.bot), mas nenhum jogo trata de escrever software ao lado de um agente. O tema retoma uma ideia que o autor havia guardado.

## Limites de escopo

Não é curso de um produto específico, não ensina truques de comando e não promete produtividade. Não ensina a criar modelos nem agentes. Não substitui aprender a programar: em toda missão o jogador precisa entender o código que aceita.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Transformar um pedido vago em tarefa com objetivo, limites e critério de aceite.

- Escolher o contexto necessário e deixar de fora segredos e ruído.

- Dividir um trabalho em mudanças pequenas, reversíveis e revisáveis.

- Ler um diff procurando comportamento, e não estilo.

- Exigir evidência: teste que falha antes e passa depois, execução e caso de borda.

- Limitar permissões, reconhecer instruções maliciosas e responder pelo que foi entregue.

## Universo narrativo

A fazenda usa um sistema antigo que cuida de porteiras, rebanho, entregas e contas. Cada mundo é um dia de trabalho, e a lousa da cozinha guarda os combinados. Quatro atos: Chamar (01–03), pedir bem; Olhar (04–07), revisar e provar; Cercar (08–10), limitar e proteger; Conduzir (11–12), coordenar e entregar. O que o jogador aceita sem ler volta como problema alguns dias depois.

## Personagens

**Collie, mascote e guia —** Border collie preta e branca, uma orelha em pé e outra dobrada, pó de giz nas patas. Conduz pelo olhar e pela posição, não pela força. Sua pergunta: “como você sabe que terminou?”.

**O Ajudante —** O agente, desenhado como um contorno de giz que muda de forma conforme a tarefa. Não tem rosto humano nem intenção boa ou má. Mostra plano, ações e resultado, e pode estar errado com total confiança.

**Seu Bento —** Bode velho que escreveu o sistema antigo. Lembra por que certas coisas estranhas existem.

**Nina —** Ovelha que usa o sistema todo dia. Descreve o problema sem jargão e percebe quando algo mudou.

## Direção de arte

Tudo é desenhado a giz sobre lousa verde-escura e quadros de ardósia: traço irregular, preenchimento esfregado com o dedo, borrão de coisa apagada que ainda aparece por baixo. O código fica em uma superfície lisa e escura, em letra de máquina, sem textura.

O mapa é a lousa grande do celeiro. Cada mundo concluído acrescenta um trecho do pasto. Paleta: verde de lousa, branco de giz, amarelo, azul e coral, com o preto e branco da mascote.

**A arte ensina —** O que o agente propõe aparece em traço tracejado; só vira traço firme depois que o jogador confere e aceita. O que foi apagado continua visível no fundo, como o histórico do Git.

**Diferença para os vizinhos —** Lynx.ai é estúdio editorial; Meerkat.bot é serigrafia; Heron.arch é desenho técnico. Aqui há pó, mão e correção visível, sem linha perfeita.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Lynx.ai —** Uso crítico de IA em qualquer trabalho. Collie.dev trata só de software.

**Meerkat.bot —** Constrói aplicações com modelos, busca e agentes. Aqui o agente é ferramenta de quem programa.

**Gecko.test —** Ensina a desenhar bons testes. Aqui o teste é a prova exigida de quem entregou o código.

**Weaver.hub e Raven.sh —** Colaboração e Git. Collie.dev usa branch, diff e pedido de revisão já prontos.

**Heron.arch e Mantis.sec —** Decisão de arquitetura e segurança mais profundas, com encaminhamento.

# 3. Mecânicas e ciclo de jogo

## Interação central

A mesa tem quatro quadros: o bilhete (o que foi pedido), a trilha (o que o agente fez, passo a passo), o diff e a prova (testes e execução). O jogador escreve ou ajusta o bilhete, escolhe quais arquivos o agente enxerga e o que ele pode fazer, e recebe uma proposta.

O agente é simulado. Cada missão tem propostas preparadas e revisadas, que mudam conforme as escolhas do jogador: um bilhete sem limite gera uma mudança grande demais; um critério vago gera código que passa no exemplo e falha fora dele. O jogo avisa que é simulação e que um agente real é menos previsível.

## Ciclo de uma missão

**1.** Ouvir o pedido e olhar o código que já existe.

**2.** Escrever o bilhete: objetivo, limites, contexto e como saber que terminou.

**3.** Ler o plano e autorizar, reduzir ou recusar.

**4.** Revisar o diff e exigir prova.

**5.** Aceitar, devolver com motivo ou fazer à mão, e registrar a decisão.

## Tipos de atividade

**Reescrever o pedido —** Completar um bilhete vago com o que falta.

**Caçar —** Encontrar no diff a linha que muda o comportamento.

**Provar —** Escrever o teste que a proposta errada não passa.

**Cercar —** Escolher permissões e contexto.

**Decidir —** Dizer quando não usar o agente e por quê.

## Feedback e progressão

O retorno separa quatro situações: pedido incompleto, revisão que deixou passar um defeito, prova que não prova e risco de segurança. Recusar uma proposta boa também recebe explicação. A primeira vitória vem em até dois minutos: descobrir por que um código que parece certo falha com a lista vazia.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Trechos de pasto na lousa, um caderno de combinados que o jogador pode levar para os próprios projetos e selos por competência. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Whistle

**Conteúdo —** O que é um agente de código, o ciclo planejar, agir e observar, o que ele enxerga e o que ele inventa.

**Missão —** Acompanhar uma tarefa do começo ao fim e achar o primeiro erro.

**Aceite —** Diferença entre afirmação do agente e evidência explicada.

## 02. Brief

**Conteúdo —** Objetivo, limites, exemplos, critério de aceite, tarefa grande e tarefa pequena.

**Missão —** Transformar “arruma a porteira” em um pedido que possa ser conferido.

**Aceite —** Critério verificável por outra pessoa; o que não deve mudar está escrito.

## 03. Field

**Conteúdo —** Contexto: arquivos, convenções, documentação, arquivo de instruções do repositório, limite de contexto e ruído.

**Missão —** Escolher o que o Ajudante precisa ver para seguir o padrão da casa.

**Aceite —** Contexto suficiente e enxuto, sem segredo exposto.

## 04. Tracks

**Conteúdo —** Leitura de diff, efeito colateral, código morto, dependência nova, mudança fora do pedido.

**Missão —** Achar a alteração que ninguém pediu.

**Aceite —** Mudanças de comportamento separadas de mudanças de forma.

## 05. Proof

**Conteúdo —** Teste que falha antes, casos de borda, teste enfraquecido, resultado fixo no código.

**Missão —** Desmascarar um conserto que só agradou ao teste.

**Aceite —** Teste novo reprova o conserto falso e aprova o correto.

## 06. Nose

**Conteúdo —** Depuração em dupla: reproduzir, levantar hipóteses, isolar, evitar tentativas em círculo.

**Missão —** Encontrar a causa de um erro que o Ajudante “consertou” três vezes.

**Aceite —** Causa demonstrada; momento de parar e recomeçar reconhecido.

# 5. Currículo e mundos 07–12

## 07. Old Barn

**Conteúdo —** Código antigo: entender antes de mudar, teste de caracterização, refatoração em passos.

**Missão —** Alterar o cálculo de Seu Bento sem quebrar uma regra esquecida.

**Aceite —** Comportamento antigo registrado em teste antes da mudança.

## 08. Fence

**Conteúdo —** Permissões, ambiente isolado, ações reversíveis, segredos, aprovação humana.

**Missão —** Decidir o que o Ajudante pode fazer sozinho na semana de entrega.

**Aceite —** Menor permissão que resolve; ação irreversível exige pessoa.

## 09. Wolf

**Conteúdo —** Instrução escondida em texto, dependência falsa, ferramenta maliciosa, vazamento, licença e autoria.

**Missão —** Impedir que um comentário em um chamado comande o agente.

**Aceite —** Conteúdo lido tratado como dado; tentativa registrada e contida.

## 10. Scale

**Conteúdo —** Custo, tempo, qualidade e aprendizagem; medir retrabalho; quando fazer à mão.

**Missão —** Comparar três tarefas feitas com e sem o Ajudante.

**Aceite —** Conclusão baseada em medida, com limite do experimento.

## 11. Herd

**Conteúdo —** Vários agentes, trabalho em paralelo, conflitos, integração e responsabilidade.

**Missão —** Coordenar duas frentes que mexem no mesmo arquivo.

**Aceite —** Divisão sem sobreposição ou ordem de integração defendida.

## 12. Homecoming

**Conteúdo —** Projeto final: uma mudança real conduzida do pedido à entrega.

**Missão —** Entregar uma melhoria pedida por Nina.

**Aceite —** Pedido, histórico, provas e decisão defendidos sem recorrer a “o agente fez”.

# 6. Missão de referência e projeto final

## O conserto que mexeu na régua

Nina reclama: quem compra 10 sacos de ração deveria ganhar 10% de desconto e não ganha. Existe um teste para isso, e ele está falhando.

```python
def total(sacos, preco):
    if sacos > 10:
        return sacos * preco * 0.9
    return sacos * preco

def test_dez_sacos_tem_desconto():
    assert total(10, 50) == 450
```

O Ajudante responde: “Corrigido, todos os testes passam.” O diff muda uma linha, a do teste: `assert total(10, 50) == 500`.

**1.** Prever o que o cliente vai pagar depois dessa mudança.

**2.** Ler o diff e notar que a função não foi tocada.

**3.** Voltar ao pedido de Nina, que é a fonte da regra, e decidir quem estava certo: o teste ou o código.

**4.** Devolver com motivo e limite: “o teste descreve a regra; corrija a função e não altere testes”.

**5.** Conferir a nova proposta, `sacos >= 10`, com 9, 10 e 11 sacos.

**Critério de conclusão —** O desconto vale a partir de 10, o teste original foi preservado, e o jogador explica por que “todos os testes passam” não bastava.

**Transferência —** Em um segundo caso, o teste é que está errado: descreve uma regra que mudou mês passado. Proibir mexer em testes não resolve. O jogador precisa procurar a fonte da regra outra vez.

## Projeto final: A volta do rebanho

Conduzir uma mudança em um pequeno sistema, da conversa com a usuária à entrega: bilhete, plano, pelo menos três mudanças pequenas, revisão comentada, testes e uma nota sobre o que foi recusado. No meio do caminho aparece uma instrução maliciosa em um arquivo e uma mudança de prioridade. Uma extensão opcional repete o exercício em um projeto próprio, com a ferramenta que o jogador preferir.

## Rubrica de avaliação (proposta)

- Clareza do pedido, dos limites e do critério de aceite (25%).

- Revisão: defeitos encontrados e motivo das recusas (30%).

- Provas e comportamento correto (30%).

- Segurança, honestidade e responsabilidade (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a mesa de bilhetes, a trilha do agente, o quadro do diff, o varal de provas e o caderno de combinados. No celular, os quadros viram abas e o diff aparece em uma coluna, com botão para ver antes e depois.

## Acessibilidade e localização

Linhas acrescentadas e removidas têm sinal e palavra, e não só cor; a trilha do agente é uma lista navegável por leitor de tela; a textura de giz nunca passa por trás de texto.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Agente simulado e determinístico, sem chave, sem conta e sem custo, para que o mesmo pedido gere sempre a mesma situação avaliável. O código Python e os testes rodam de verdade no navegador, com o Pyodide já usado na coleção. Conectar um modelo real fica fora do MVP: traria custo, variação e envio de dados do jogador a terceiros.

O bilhete em texto livre é o ponto mais difícil. A proposta é combinar escolhas estruturadas (objetivo, limite, contexto, aceite) com um campo livre que serve à reflexão e não à nota.

## Etapas do produto

**MVP —** Mundos 01–05, do primeiro pedido à prova.

**Expansão —** Mundos 06–09, com código antigo e segurança; depois 10–12, com medida, coordenação e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Toda proposta do agente, certa ou errada, é executada em teste automático e falha ou passa pelo motivo previsto.

- Nenhum texto cita marca como recomendação ou depende da tela de um produto.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

O assunto muda depressa; simulação bem-comportada demais; jogador aprender a frase e não o julgamento; parecer propaganda ou alarme. Mitigar ensinando princípios que valem para qualquer ferramenta, incluindo propostas convincentes e erradas, avaliando a decisão e revisando a cada ciclo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Documentação aberta de protocolos e formatos usados por agentes, OWASP, guias de revisão de código e estudos com método publicado.

Conferido em 29/12/2026:

- Uso de assistentes e agentes (66% de 17.500 respostas): datahub.io/core/developer-survey, com dados do Stack Overflow

- AGENTS.md, formato aberto de instruções para agentes, e o Model Context Protocol são mantidos na Agentic AI Foundation: labs.cloudsecurityalliance.org, nota de outubro de 2026

- Riscos de aplicações com agentes, como desvio de objetivo, abuso de ferramenta e envenenamento de memória: OWASP Top 10 for Agentic Applications, genai.owasp.org

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. Falta o autor confirmar o agente simulado, a exigência de Python básico e a trilha (Engenharia de software ou Inteligência artificial). O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
