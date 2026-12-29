> **Nota (29/12/2026):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 43, na trilha Infraestrutura, segurança e dispositivos. Veja a [decisão 0040](../../decisoes/0040-eel-grid-43o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Eel.grid

*Sense it. Store it. Share it.*

Um jogo para aprender energia elétrica, da tomada de casa à rede inteligente.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

Em Igapó Claro, uma vila ribeirinha fictícia, a luz falta quando todos chegam em casa. O jogador entra como aprendiz da oficina de energia e, com o poraquê Eel, descobre para onde vai cada quilowatt-hora, monta painéis e baterias em simulação e termina operando uma pequena rede que se equilibra sozinha.

**Área —** Energia elétrica, geração solar, armazenamento e redes inteligentes

**Posicionamento —** Core, sugestão de trilha Infra, segurança e dispositivos

**Mascote e direção de arte —** Poraquê (Electrophorus voltai). Arte cinética: esculturas de discos, hastes e fios que se movem com a energia.

**Público —** Quem quer entender a própria conta de luz, estudantes de cursos técnicos, engenharia e computação, e quem pensa em trabalhar com energia.

**Entrada —** Nenhum pré-requisito. A matemática usada é multiplicação, porcentagem e leitura de gráfico, retomada quando aparece.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Energia limpa e redes inteligentes estão entre as frentes de tecnologia em alta, e nenhum jogo da coleção trata delas. O assunto também resolve uma dúvida de todo mês: por que a conta veio assim. O Firefly.ino ensina circuitos pequenos com Arduino; aqui o tamanho é a casa, o bairro e a rede.

## Limites de escopo

Não forma eletricista, não ensina a executar instalação e não substitui projeto assinado por profissional habilitado. Nenhuma missão pede para abrir quadro, tomada ou aparelho de verdade: tudo que envolve tensão da rede acontece apenas na simulação. Não recomenda marcas nem promete economia.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Distinguir tensão, corrente, potência e energia, e estimar o consumo de um aparelho.

- Ler uma conta de luz e explicar cada parcela.

- Reconhecer sobrecarga, curto e choque, e dizer para que servem disjuntor, DR e aterramento.

- Dimensionar, em estimativa, um sistema solar com e sem bateria e explicar as premissas.

- Explicar por que geração e consumo precisam se equilibrar a cada instante.

- Programar regras simples de controle e avaliar uma previsão de demanda.

## Universo narrativo

Igapó Claro tem casas, uma escola, uma fábrica de gelo e um posto de saúde. A história tem quatro atos: Casa (01–04), entender e proteger; Sol (05–07), gerar e guardar; Rede (08–10), equilibrar e prever; Vila (11–12), resistir à falha e entregar. As decisões de um ato continuam valendo no seguinte: a casa mal dimensionada do começo pesa na rede do fim.

## Personagens

**Eel, mascote e guia —** Poraquê comprido, castanho-escuro, de ventre alaranjado e olhos pequenos. Enxerga pouco e percebe o mundo por descargas fracas, por isso vive perguntando “o que você mediu?”. Nunca é tratado como arma nem como tomada.

**Dona Ciça —** Ariranha, encarregada da fábrica de gelo. Precisa que tudo funcione na hora do calor e discute cada custo.

**Tuim —** Periquito pequeno e apressado que liga tudo ao mesmo tempo. Traz as hipóteses erradas que o jogador testa.

**Mestra Jaçanã —** Ave que anda sobre as folhas sem afundar. Cuida da segurança e pode interromper qualquer manobra.

## Direção de arte

Cada cena é uma escultura cinética montada em um espaço real: discos de metal pintado, hastes finas, contrapesos, fios e sombras projetadas na parede. A potência aparece como velocidade, a energia guardada como peso erguido, a perda como atrito e calor. Quando a rede desequilibra, a escultura inteira oscila.

O mapa é um grande móbile. Mundo não visitado fica parado e em cinza; ao ser concluído, começa a girar e projeta sua cor. Paleta: água escura de igapó, laranja do ventre do poraquê, amarelo, branco e aço.

**A arte ensina —** O móbile só fica no lugar enquanto os dois lados se compensam, como geração e consumo. O jogo avisa onde a comparação falha: na rede real o equilíbrio é acompanhado pela frequência, em frações de segundo.

**Diferença para os vizinhos —** Firefly.ino usa neon orgânico em dioramas; Nautilus.math usa arte generativa na tela. Aqui há objeto físico, com peso, eixo e sombra, sem neon e sem raio decorativo.

**A espécie —** Electrophorus voltai foi descrito em 2019; um exemplar registrou 860 volts, a maior descarga medida em um animal, com corrente de cerca de 1 ampere e duração muito curta. O jogo usa isso para explicar por que tensão sozinha não conta a história toda, sem sugerir que o choque seja seguro.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Firefly.ino —** Componentes, sensores e código em placa. Eel.grid recebe os sensores prontos e trabalha com o que eles medem.

**Penguin.money e Fox.fin —** Orçamento e valor do dinheiro no tempo. Aqui há apenas retorno simples, com encaminhamento para eles.

**Finch.stat e Raccoon.ml —** Estatística e modelos. A previsão de demanda usa médias e comparação de erro, sem repetir o curso.

**Mantis.sec —** Segurança digital. O mundo 11 mostra por que um medidor conectado também precisa de proteção e encaminha.

# 3. Mecânicas e ciclo de jogo

## Interação central

A bancada é uma maquete viva com três visões da mesma situação: a planta (casa ou vila), o gráfico ao longo do dia e o painel de números. Mover um consumo de horário, trocar um aparelho, acrescentar painel ou bateria muda as três ao mesmo tempo. O tempo pode ser parado, avançado e repetido.

A partir do mundo 10 surge um quarto painel, com regras em blocos que também podem ser lidas como código curto: “se a bateria estiver acima de 80% e a tarifa for alta, usar a bateria”.

## Ciclo de uma missão

**1.** Ler o pedido e observar o gráfico do dia.

**2.** Estimar o resultado antes de simular.

**3.** Mudar uma coisa e rodar o dia inteiro.

**4.** Comparar estimativa e resultado, procurando a parcela que explica a diferença.

**5.** Testar em outro dia, com nuvem, calor ou falha, e justificar a escolha.

## Tipos de atividade

**Estimar —** Calcular ordem de grandeza antes de ver o resultado.

**Diagnosticar —** Achar a causa de uma conta alta, de um disjuntor que desarma ou de uma queda.

**Dimensionar —** Escolher tamanho de sistema com premissas declaradas.

**Operar —** Manter a vila atendida durante um dia difícil.

**Explicar —** Traduzir a decisão para um morador, sem jargão.

## Feedback e progressão

O retorno separa três casos: conta errada, premissa errada e decisão insegura. Decisão insegura interrompe a simulação, mostra o risco e nunca vira piada. A primeira vitória vem em até dois minutos: descobrir qual aparelho da casa mais pesa no mês.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Peças para a escultura do jogador, que gira com o que ele aprendeu, e selos por competência demonstrada. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. Spark

**Conteúdo —** Tensão, corrente, resistência, potência; watt e quilowatt-hora; leitura de etiqueta de aparelho.

**Missão —** Descobrir o aparelho que mais pesa na casa da Dona Ciça.

**Aceite —** Potência e energia distinguidas; estimativa com unidades corretas.

## 02. Bill

**Conteúdo —** Partes da conta: energia, uso da rede, tributos, iluminação pública, bandeiras; consumo mínimo.

**Missão —** Explicar por que a conta subiu se o consumo ficou igual.

**Aceite —** Causa identificada na própria conta, sem culpar o aparelho errado.

## 03. Shield

**Conteúdo —** Curto, sobrecarga, choque, fuga de corrente; disjuntor, DR, DPS e aterramento.

**Missão —** Dizer qual proteção atua em cada acidente simulado.

**Aceite —** Função de cada dispositivo correta; trocar o disjuntor por um maior reconhecido como erro grave.

## 04. Circuit

**Conteúdo —** Circuitos da casa, soma de cargas, fator de uso, queda de tensão em conceito.

**Missão —** Distribuir chuveiro, forno e ar sem desarmar tudo.

**Aceite —** Cargas separadas com justificativa; limite do que só o profissional decide.

## 05. Sun

**Conteúdo —** Irradiação, painel, inversor, orientação, sombra, perdas; potência de pico e geração diária.

**Missão —** Estimar a geração do telhado da escola em mês bom e ruim.

**Aceite —** Faixa de resultado, e não um número único, com premissas declaradas.

## 06. Exchange

**Conteúdo —** Autoconsumo, energia injetada, créditos e regras brasileiras de geração distribuída.

**Missão —** Comparar duas casas com o mesmo painel e hábitos diferentes.

**Aceite —** Diferença explicada pelo horário de uso; regra e data usadas citadas.

# 5. Currículo e mundos 07–12

## 07. Reservoir

**Conteúdo —** Baterias: capacidade, potência, profundidade de descarga, eficiência, ciclos, segurança e fim de vida.

**Missão —** Manter a geladeira de vacinas do posto ligada durante a noite.

**Aceite —** Capacidade e potência dimensionadas separadamente, com margem.

## 08. Balance

**Conteúdo —** Geração e consumo a cada instante, frequência, inércia, fontes despacháveis e variáveis.

**Missão —** Segurar o móbile da vila quando uma nuvem cobre os painéis.

**Aceite —** Explicação do desequilíbrio e de duas formas de resposta.

## 09. Rush

**Conteúdo —** Curva de carga, pico, tarifa por horário, resposta da demanda, eficiência.

**Missão —** Baixar o pico das 19 h sem desligar o essencial.

**Aceite —** Pico reduzido com efeito sobre as pessoas descrito.

## 10. Forecast

**Conteúdo —** Medidores inteligentes, séries de consumo, previsão simples, regras de controle.

**Missão —** Programar a bateria a partir da previsão do dia seguinte.

**Aceite —** Previsão comparada com um palpite ingênuo; regra testada em dia fora do comum.

## 11. Island

**Conteúdo —** Microrrede, operação isolada, prioridade de cargas, retorno da energia, segurança digital e privacidade do medidor.

**Missão —** Atravessar uma noite com a linha principal caída.

**Aceite —** Serviços essenciais atendidos; risco de energizar a rede durante o reparo explicado.

## 12. Village

**Conteúdo —** Projeto final: plano de energia para uma comunidade.

**Missão —** Entregar o plano e defendê-lo diante dos moradores.

**Aceite —** Plano com números, limites, custo, risco e alternativa rejeitada.

# 6. Missão de referência e projeto final

## O painel que não zerou a conta

A família do Tuim consumiu 300 kWh no mês e o painel gerou 360 kWh. “Gerou mais do que gastou, então a conta é zero.” Não foi.

**1.** Prever o valor e registrar a hipótese.

**2.** Separar no gráfico o que foi usado na hora: 108 kWh. O restante gerado, 252 kWh, foi para a rede.

**3.** Calcular o que a casa buscou na rede à noite: 300 − 108 = 192 kWh. Esses 192 são compensados com parte dos 252 injetados, e sobram 60 kWh de crédito.

**4.** Aplicar a regra de 2027 para sistemas sujeitos à transição da Lei 14.300: 75% da parcela conhecida como Fio B incide sobre a energia compensada. Com Fio B didático de R$ 0,25 por kWh, são 0,75 × 0,25 × 192 = R$ 36,00.

**5.** Mudar a máquina de lavar e a bomba para o meio do dia, simular outra vez e explicar a queda.

A conta da missão é simplificada de propósito: deixa de fora consumo mínimo, tributos, iluminação pública, bandeira e encargos novos. A tela diz isso, e o jogador precisa citar ao menos uma dessas ausências.

**Critério de conclusão —** O jogador distingue energia usada na hora, injetada e compensada, e mostra que o horário do consumo muda o resultado.

**Transferência —** Um comércio que só abre de dia recebe proposta de bateria cara. O jogador decide se ela ajuda, com os mesmos conceitos e uma curva de consumo diferente.

## Projeto final: A vila acesa

Escolher uma comunidade (vila, escola, sítio ou condomínio), levantar as cargas, definir prioridades, propor geração, armazenamento e regras de operação e provar o plano em três dias: comum, nublado e com queda da linha. O resultado é um relatório curto, com premissas editáveis, que pode ser exportado.

## Rubrica de avaliação (proposta)

- Cálculos, unidades e premissas (30%).

- Segurança e atendimento do essencial (30%).

- Comportamento nos três dias de teste (25%).

- Clareza da explicação para quem não é da área (15%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são a casa, o telhado, a sala da rede, o caderno de medidas e a oficina livre, em que o jogador monta sua escultura e sua vila. No celular, planta, gráfico e números viram abas com o mesmo estado.

## Acessibilidade e localização

Toda curva tem tabela e resumo em texto; o movimento da escultura tem equivalente numérico; não há clarão, relâmpago nem piscar rápido.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Simulador próprio, leve, executado no navegador, sem conta e sem servidor. O modelo trabalha com balanço de energia por hora e, nos mundos 08 e 11, com um modelo didático de equilíbrio. Tarifas, irradiação e regras ficam em um arquivo de parâmetros com fonte e data, separado das missões, para que uma mudança de regra não obrigue a reescrever o curso. As contas ficam cobertas por testes automáticos.

## Etapas do produto

**MVP —** Mundos 01–04, com planta, gráfico e conta de luz.

**Expansão —** Mundos 05–07, com sol e bateria; depois 08–12, com rede, controle e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Toda conta é conferida por teste automático, com unidade e faixa plausível.

- Um eletricista ou engenheiro eletricista revisa os mundos 03, 04, 07 e 11 antes da publicação.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Alguém repetir em casa o que viu no jogo; regra tarifária envelhecer; excesso de fórmulas; simulação parecer promessa de economia. Mitigar com avisos no ponto da ação, parâmetros datados, gráfico antes da fórmula e resultados em faixa.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

ANEEL, Empresa de Pesquisa Energética, Operador Nacional do Sistema, Inmetro, normas da ABNT e atlas solar brasileiro.

Conferido em 29/12/2026:

- Transição do Fio B (60% em 2026, 75% em 2027, 90% em 2028; depois, regra a definir): canalsolar.com.br/tarifacao-fio-b-lei-14-300

- Resolução Normativa ANEEL 1.176/2026, que cria um encargo capaz de reduzir descontos da geração distribuída a partir de 2027. Lida apenas em notícia; confirmar no texto oficial antes de entrar no jogo.

- Revisão da NBR 5410: em setembro de 2025 a edição de 2004 ainda era a vigente e a nova era prevista para o fim de 2026. Conferir se saiu: osetoreletrico.com.br

- Poraquê: agencia.fapesp.br/31422

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte vêm da lista de ideias de 27/12/2026. “Eel” também é o nome de uma biblioteca de Python; pesquisar marca antes de página pública. Falta decidir se as regras tarifárias da versão em inglês continuam sendo as brasileiras, o que este documento recomenda. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
