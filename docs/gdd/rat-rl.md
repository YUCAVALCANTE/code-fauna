> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 55, na trilha Inteligência artificial. Veja a [decisão 0063](../../decisoes/0063-rat-rl-55o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Rat.rl

*Try. Fail. Try better.*

Um jogo para aprender aprendizado por reforço (reinforcement learning): bandits, Q-learning, SARSA, DQN e PPO.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

No fliperama Última Ficha, ninguém dá instruções. O rato Rat aperta um botão, vê o que acontece e tenta de novo. O jogador ajuda Rat a aprender por tentativa e recompensa: quando arriscar, quando repetir o que funciona, como pensar vários passos à frente e por que uma pontuação mal escolhida ensina a trapacear.

**Área —** Aprendizado por reforço em Python

**Algoritmos e ferramentas pelo nome —** Multi-armed bandit, epsilon-greedy, UCB, Thompson Sampling, processo de decisão de Markov (MDP), equação de Bellman, iteração de valor, Monte Carlo, diferença temporal, SARSA, Q-learning, Deep Q-Network (DQN), REINFORCE, ator-crítico, PPO, MCTS, RLHF; Gymnasium e Stable-Baselines3.

**Posicionamento —** Core, trilha Inteligência artificial

**Mascote e direção de arte —** Rato (Rattus norvegicus). Máquina de pinball: mesa inclinada, rampas, bumpers, lâmpadas e arte de vidro.

**Público —** Quem já fez um curso de IA e parou na palavra “reforço”; estudantes de computação, robótica e jogos; curiosos sobre como máquinas aprenderam xadrez e Go.

**Entrada —** Python básico e probabilidade simples. Um teste curto de entrada, sem cadeado, indica Coral.py e Finch.stat a quem precisar. Redes neurais só aparecem no mundo 08, com ponte para o Axolotl.dl.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

É o terceiro grande tipo de aprendizado de máquina e o único sem lugar próprio na coleção: a Sepia.lab apenas o apresenta. Está por trás de programas que jogam, de robôs e de parte do treino dos modelos de linguagem. Também é o assunto que mais combina com jogo, porque o que se ensina é jogar melhor.

## Limites de escopo

Não ensina a treinar robôs reais, a apostar nem a operar no mercado. O pinball é um brinquedo sem dinheiro: não há aposta, ficha comprada nem prêmio por sorte. Treinos longos ficam fora do navegador.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Descrever um problema com estado, ação, recompensa e fim.

- Equilibrar explorar e aproveitar, medindo o que se deixou de ganhar.

- Calcular valores pequenos à mão e programar Q-learning e SARSA.

- Explicar por que DQN e PPO existem e quando não são necessários.

- Escrever uma recompensa e procurar as trapaças que ela permite.

- Avaliar um agente com várias sementes e contra uma regra simples.

## Universo narrativo

O fliperama tem doze máquinas, cada uma com uma dificuldade nova. Quatro atos: Ficha (01–03), escolher; Mesa (04–07), pensar à frente; Rampa (08–10), aprender com redes e política; Placar (11–12), cuidar e entregar. O registro de todas as jogadas fica guardado: Rat não apaga os fracassos.

## Personagens

**Rat, mascote e guia —** Rato de pelo castanho e barriga clara, orelhas redondas, bigodes compridos e uma mola velha usada como cinto. Fareja cada canto da mesa antes de repetir um caminho. Persistente e um pouco trapaceiro: se houver um jeito de pontuar sem cumprir a tarefa, ele acha. Pergunta: “você premiou o que queria?”.

**Dona Mola —** Tartaruga que conserta as máquinas. Conhece cada regra e prefere um método simples que funcione.

**Zip —** Beija-flor que só quer a recompensa imediata.

**O Placar —** Mostra pontos, e só pontos. Não sabe para que eles servem.

## Direção de arte

Arte de pinball: vidro pintado, cromado, madeira lateral, rampas de plástico, setas, molas e cartelas com letras desenhadas. As cenas são a própria mesa, vista de cima. Regras e código ficam em cartões claros.

Pinball costuma piscar, e este não pisca: lâmpadas acendem e apagam devagar, sem alternância rápida, e o som começa desligado.

O mapa é o salão. Máquina nova está coberta por um pano; em andamento, acesa pela metade; concluída, com a arte do vidro completa. Paleta: vinho, turquesa, amarelo-lâmpada, creme e cromo.

**A arte ensina —** A bola está em um lugar, o jogador faz algo, a mesa responde e o placar muda: estado, ação, transição e recompensa em um só objeto. O jogo avisa que o mundo real não tem placar pronto, e alguém precisa escrevê-lo.

**Diferença para os vizinhos —** Mantis.sec é neon urbano, e Raven.sh é tela de tubo antiga, verde e escura. Aqui há vidro pintado, cromo e madeira, com luz quente e parada. O rato é desenhado com simpatia e anatomia de rato, longe de camundongos famosos de desenho animado.

**A espécie —** O rato no labirinto é a imagem clássica do aprendizado por recompensa. Em um estudo de 1930, Tolman e Honzik viram que ratos também aprendiam o caminho sem prêmio e só mostravam isso quando a comida aparecia. Essa história ajuda o mundo 10, em que o agente constrói um modelo da mesa. A página avisa que animal e algoritmo não aprendem do mesmo jeito e trata com respeito a vida dos ratos de laboratório.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Sepia.lab —** Primeira ideia dos tipos de aprendizado. **Raccoon.ml** cobre dados com resposta conhecida.

**Axolotl.dl —** Redes neurais por dentro. Aqui a rede é uma peça do agente.

**Dragonfly.cv (proposta) —** Robô que enxerga e se move, com reforço só em conceito.

**Magpie.rec (proposta) —** Usa bandits para testar vitrines.

**Octopus.alg —** Programação dinâmica e busca, base do mundo 05.

**Meerkat.bot —** Agentes com modelos de linguagem, que são outra coisa apesar do nome.

# 3. Mecânicas e ciclo de jogo

## Interação central

Primeiro o jogador joga; depois escreve a regra para Rat jogar. A mesa mostra o valor que o agente dá a cada posição, e os números mudam enquanto ele aprende. O tempo pode ser acelerado ou visto passo a passo.

Toda missão tem dois placares: a recompensa que o agente recebe e o que se queria de verdade. Quando eles se separam, há algo errado na recompensa. Cada agente é avaliado em várias sementes, porque uma boa partida pode ser sorte.

## Ciclo de uma missão

**1.** Jogar e descrever estado, ação, recompensa e fim.

**2.** Prever o que o agente vai aprender.

**3.** Programar ou ajustar uma parte.

**4.** Treinar em várias sementes e comparar com uma regra simples.

**5.** Procurar trapaça, explicar o comportamento e mudar a mesa.

## Tipos de atividade

**Jogar e registrar —** Transformar uma partida em dados.

**Calcular —** Atualizar um valor à mão.

**Programar —** Completar o ciclo de aprendizagem.

**Quebrar a recompensa —** Achar como pontuar sem cumprir a tarefa.

**Comparar —** Ler curvas com faixa, e não a melhor partida.

## Feedback e progressão

O retorno separa quatro situações: atualização errada, exploração insuficiente, recompensa que ensina outra coisa e resultado que era sorte. A primeira vitória vem em até dois minutos: descobrir qual de duas máquinas paga mais pontos.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Peças para montar a própria mesa na oficina livre e testar agentes nela. Não há roleta, caixa-surpresa nem recompensa por voltar todo dia: o jogo ensina recompensas e precisa usar as suas com cuidado. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. First Coin

**Conteúdo —** Agente, ambiente, estado, ação, recompensa, episódio; diferença para outros aprendizados.

**Missão —** Descrever uma mesa em cinco palavras certas.

**Aceite —** Elementos identificados em uma situação fora do fliperama.

## 02. Two Machines

**Conteúdo —** Multi-armed bandit, média, epsilon-greedy, arrependimento.

**Missão —** Descobrir a melhor máquina sem gastar todas as jogadas.

**Aceite —** Exploração justificada com medida.

## 03. Smart Doubt

**Conteúdo —** UCB, Thompson Sampling, contexto, mudança com o tempo.

**Missão —** Explorar onde há mais dúvida.

**Aceite —** Comparação em várias sementes.

## 04. Table Map

**Conteúdo —** Processo de decisão de Markov, política, retorno, desconto, o que falta no estado.

**Missão —** Explicar por que a mesma posição pede jogadas diferentes.

**Aceite —** Estado completo o bastante para decidir.

## 05. Looking Ahead

**Conteúdo —** Valor, equação de Bellman, iteração de valor e de política.

**Missão —** Calcular a mesa pequena inteira.

**Aceite —** Uma atualização feita à mão e conferida.

## 06. After the Game

**Conteúdo —** Monte Carlo, diferença temporal, SARSA.

**Missão —** Aprender com partidas sem conhecer as regras.

**Aceite —** Diferença entre esperar o fim e corrigir no caminho.

# 5. Currículo e mundos 07–12

## 07. Shortcut

**Conteúdo —** Q-learning, aprender com o que não se fez, comparação com SARSA, passeio no penhasco.

**Missão —** Escolher entre o caminho curto e o seguro.

**Aceite —** Comportamento explicado pela regra de atualização.

## 08. Big Table

**Conteúdo —** Aproximação, DQN, memória de repetição, rede-alvo, instabilidade.

**Missão —** Jogar uma mesa que não cabe em tabela.

**Aceite —** Comparação com regra simples e várias sementes.

## 09. Style

**Conteúdo —** Gradiente de política, REINFORCE, ator-crítico, PPO.

**Missão —** Ensinar um movimento contínuo e suave.

**Aceite —** Papel de cada parte descrito; curva lida com faixa.

## 10. Imagined Games

**Conteúdo —** Modelo do mundo, planejamento, MCTS, jogar contra si mesmo, aprender com dados antigos.

**Missão —** Vencer pensando antes de tocar na bola.

**Aceite —** Limite do modelo errado demonstrado.

## 11. Crooked Score

**Conteúdo —** Recompensa trapaceável, segurança, simulação e realidade, preferências humanas, RLHF, impacto.

**Missão —** Consertar a mesa em que Rat pontua sem jogar.

**Aceite —** Trapaça prevista e corrigida; novo furo procurado.

## 12. High Table

**Conteúdo —** Projeto final: um ambiente, um agente e um relatório honesto.

**Missão —** Inaugurar a mesa do jogador.

**Aceite —** Ambiente, recompensa, comparação, sementes e limites defendidos.

# 6. Missão de referência e projeto final

## O rato que não trocava de máquina

Há duas máquinas. A da esquerda dá ponto em 40% das jogadas; a da direita, em 60%. Rat não sabe disso. A regra dele parece sensata: jogar sempre na que tem a maior média até agora, e na esquerda em caso de empate. As duas começam com média zero.

**1.** Prever quantas vezes ele jogará na direita em 500 tentativas.

**2.** Rodar: nenhuma. A primeira jogada é na esquerda; a média dela nunca fica abaixo de zero, e a direita continua com zero porque nunca foi testada.

**3.** Descartar a explicação fácil de azar. Em 2.000 repetições, a média é sempre perto de 0,40 ponto por jogada. O erro é da regra.

**4.** Fazer Rat escolher ao acaso em 10% das vezes. A média sobe para cerca de 0,57 em 500 jogadas. O máximo possível seria 0,60.

**5.** Explicar os 0,03 que faltam: parte se perde descobrindo, e parte continua se perdendo depois, porque ele nunca para de testar ao acaso.

**Critério de conclusão —** O jogador explica por que aproveitar sem explorar trava, mede o custo de explorar e propõe uma forma de reduzi-lo com o tempo.

**Transferência —** Em outra mesa, Rat explora bastante e marca pontuação recorde, sem nunca terminar a partida: achou dois bumpers que dão pontos para sempre. Explorar mais não resolve. A recompensa premiava pontos, e o que se queria era chegar ao fim.

## Projeto final: A minha mesa

Criar um ambiente pequeno, com estado, ações, recompensa e fim, e treinar um agente com um método adequado. Entregar comparação com uma regra simples e com jogadas ao acaso, resultados em pelo menos cinco sementes, uma trapaça encontrada e corrigida, um teste em mesa modificada e um relatório que diga se o aprendizado por reforço era mesmo necessário. O tema pode ser um elevador, um semáforo, um jogo de tabuleiro ou outro.

## Rubrica de avaliação (proposta)

- Problema bem descrito e recompensa testada (30%).

- Método correto e proporcional (30%).

- Avaliação com sementes e comparação simples (25%).

- Explicação do comportamento e dos limites (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o salão, a mesa, o painel de valores, a sala de treino e a oficina livre. No celular, a mesa fica na vertical e a física roda em versão simplificada.

## Acessibilidade e localização

Nenhuma missão exige reflexo: todas podem ser jogadas passo a passo. A mesa tem descrição da posição e das ações disponíveis; valores aparecem em número, e não só em cor; não há luz piscando, e o modo calmo é o padrão.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção. Bandits, iteração de valor, SARSA e Q-learning cabem em NumPy e treinam em segundos. As mesas seguem a mesma forma de uso do Gymnasium, a biblioteca de referência, mas são próprias, porque ele não está na lista de pacotes conferida.

DQN e PPO: o jogador treina uma versão minúscula ou assiste a treinos gravados, com aviso claro. PyTorch e Stable-Baselines3 entram só no caderno. A física da mesa precisa dar o mesmo resultado com a mesma semente em qualquer aparelho.

**Caderno no Google Colab —** Os mundos 08 e 09 oferecem cadernos com Gymnasium e Stable-Baselines3 para treinar DQN e PPO em ambientes pequenos. O caderno abre pelo botão “Abrir no Google Colab” ou é baixado como .ipynb, para quem prefere o próprio computador ou não quer conta Google. É um complemento: missões, projeto final e certificado não dependem dele, e o progresso não é enviado ao Google. O jogo avisa antes de sair da página que o serviço é de outra empresa, que o uso gratuito tem limites variáveis e que o trabalho precisa ser salvo. Os treinos são curtos e salvam pontos de retomada. O uso gratuito não permite treinar xadrez, por isso nenhum caderno propõe isso.

## Etapas do produto

**MVP —** Mundos 01–05 e a oficina com mesas pequenas.

**Expansão —** Mundos 06–08, com Q-learning e DQN; depois 09–12, com PPO, planejamento, segurança e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Cada algoritmo é conferido em um problema de resposta conhecida.

- Resultados são mostrados com várias sementes e faixa.

- Revisão específica garante que o jogo não lembra aposta nem usa truques de retenção.

- Cada caderno roda do começo ao fim em uma sessão nova do Colab gratuito, com versões fixadas, e é testado de novo a cada revisão do jogo.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Fliperama parecer jogo de azar; treino lento; matemática assustar; confundir com agentes de linguagem; rejeição ao animal. Mitigar com ausência de dinheiro e sorteio, mesas pequenas, conta à mão, fronteira escrita com Meerkat.bot e amostra do mascote testada com jogadores.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Livro aberto de Sutton e Barto, documentação de Gymnasium e Stable-Baselines3, artigos originais de DQN e PPO e o estudo de Tolman e Honzik sobre ratos em labirinto.

Conferido em 29/12/2026:

- Google Colab: gratuito, sem garantia de recursos, com sessões de até 12 horas no uso gratuito e placa de vídeo sujeita a disponibilidade: research.google.com/colaboratory/faq.html; o uso gratuito proíbe, entre outras coisas, treinar xadrez

- Gymnasium 1.4.0, de outubro de 2026, e Stable-Baselines3 2.9.2, ambos com licença MIT: pypi.org

- Pyodide 314.0.8: não traz Gymnasium nem PyTorch. Conferido na lista de pacotes da própria versão.

- Tolman e Honzik, 1930, aprendizado sem recompensa visível: simplypsychology.org/tolmanl

- Os números da missão de referência vêm de uma simulação feita para este documento: 2.000 repetições de 500 jogadas, com semente fixa.

A conferir antes da produção: o artigo original de Tolman e Honzik.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto e tipo de arte foram propostos em 29/12/2026 e incluídos na lista a pedido do autor. O mascote era um corvo e virou rato no mesmo dia, porque o Raven.sh já é um corvo. A troca do corvo pelo rato pode ser revista pelo autor. O nome, com a palavra inglesa “rat”, tem sentido negativo em algumas expressões e precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
