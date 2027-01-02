> **Nota (02/01/2027):** o jogo foi publicado completo, com os 12 mundos, e entrou no portfólio oficial como o nº 51, na trilha Dados. Veja a [decisão 0059](../../decisoes/0059-groundhog-cast-51o-jogo.md). O que o texto abaixo descreve como proposta ou em aberto é o registro da concepção.

# Groundhog.cast

*Look back. Look ahead. Own the error.*

Um jogo para aprender previsão de séries temporais com ARIMA, suavização exponencial (Holt-Winters) e Prophet.

Game Design Document (GDD) conceitual — 29 de dezembro de 2026

# 1. Visão e proposta de valor

Todo ano a cidade de Seis Semanas se reúne para ouvir a marmota Groundhog adivinhar o fim do inverno, e todo ano ela erra mais do que acerta. Cansada da fama, ela decide aprender a prever direito: olhar o passado, separar o que se repete, dizer a chance de estar errada e comparar com o palpite mais simples possível. O jogador ajuda a cidade a prever vendas, chuva, estoque e movimento.

**Área —** Séries temporais e previsão de demanda em Python

**Algoritmos e ferramentas pelo nome —** Previsão ingênua e ingênua sazonal, média móvel, decomposição STL, suavização exponencial simples, Holt e Holt-Winters (ETS), autocorrelação (ACF e PACF), ARIMA, SARIMA e SARIMAX, Prophet, XGBoost e LightGBM com defasagens, Croston para demanda intermitente, previsão conformal, detecção de anomalia, Chronos e TimesFM; medidas MAE, RMSE, MAPE e MASE; statsmodels e scikit-learn.

**Posicionamento —** Core, trilha Dados

**Mascote e direção de arte —** Marmota (Marmota monax). Livro pop-up das estações: cenas de papel que se levantam ao virar a página.

**Público —** Quem planeja estoque, vendas, equipe, energia ou orçamento; pessoas de dados; estudantes de administração, economia e engenharia.

**Entrada —** Python básico, média e leitura de gráfico. Um teste curto de entrada, sem cadeado, indica Coral.py e Finch.stat a quem precisar.

**Formato —** Jogo educacional individual, gratuito, online, em português e inglês; 12 mundos, missões progressivas, dicas graduais, revisão e projeto final. Proposta em concepção, sem data de lançamento.

## Por que este jogo

Quase toda empresa precisa prever alguma coisa, e muitas fazem isso repetindo o mês passado com um palpite por cima. O Raccoon.ml dedica um mundo à previsão, o suficiente para avisar que o tempo muda as regras. Falta o curso inteiro. Além disso, muita gente procura pelo nome, como “Prophet” ou “ARIMA”, e precisa descobrir quando cada um serve.

## Limites de escopo

Não ensina a prever preço de ação para ganhar dinheiro e explica por que desconfiar de quem promete isso. Não cobre previsão do tempo profissional nem teoria econométrica avançada. Redes neurais para séries aparecem como visão geral.

# 2. Objetivos, narrativa e pilares

## Competências ao concluir

- Enxergar tendência, sazonalidade, calendário, quebra e ruído.

- Criar uma referência simples e só trocar por algo que a supere.

- Validar respeitando a ordem do tempo.

- Ajustar e interpretar suavização exponencial, ARIMA e Prophet.

- Entregar faixa de previsão, e não apenas um número.

- Ligar o erro ao custo e saber quando refazer.

## Universo narrativo

Seis Semanas tem padaria, pista de esqui, farmácia, feira e uma usina pequena. Quatro atos, um por estação: Inverno (01–03), olhar; Primavera (04–06), prever com o simples; Verão (07–09), modelos conhecidos; Outono (10–12), incerteza, operação e entrega. A previsão feita em uma estação é cobrada na seguinte, com o que aconteceu de fato.

## Personagens

**Groundhog, mascote e guia —** Marmota robusta, castanho-grisalha, de dentes grandes e cachecol. Cansou de ser oráculo e carrega um caderno em que anota cada erro. Pergunta: “melhor que repetir o ano passado?”.

**Prefeita Raposa —** Quer um número só, agora, com certeza.

**Seu Alce —** Dono do armazém. Lembra que sobrar e faltar custam diferente.

**A Sombra —** A tradição do palpite, que sempre aparece com uma explicação depois que tudo aconteceu.

## Direção de arte

Livro pop-up: cartões recortados em camadas, dobras em V, abas, discos giratórios e lingueta de puxar, com vincos e sombra real. Cada estação tem sua dupla de páginas. Gráficos ficam em uma folha lisa que sai do livro.

O mapa é o próprio livro. Mundo novo está fechado; em andamento, meio erguido; concluído, em pé. Paleta: branco de neve, verde novo, amarelo, laranja de folha e azul de noite.

**A arte ensina —** As páginas viradas são o passado, e só elas podem ser usadas. Uma aba escondida deixa ver a página seguinte: quem puxa antes da hora está usando o futuro para prever o futuro. O disco giratório mostra o que se repete. O jogo avisa que nem tudo o que girou uma vez vai girar de novo.

**Diferença para os vizinhos —** Bat.a11y (proposta) é papel branco em relevo; Bowerbird.viz são objetos fotografados; Termite.cicd é maquete. Aqui o papel é colorido, dobrado e se abre em cena.

**A espécie —** O Dia da Marmota é celebrado em 2 de fevereiro nos Estados Unidos e no Canadá. Segundo a agência do clima dos Estados Unidos, a marmota mais famosa acerta cerca de 35% das vezes. O jogo usa a tradição com carinho e deixa os animais em paz.

Uma amostra aprovada, com cena, três bichos e uma tela de pergunta, vem antes de qualquer produção em série.

## Pilares da experiência

**Aprender fazendo —** O conceito aparece como problema concreto. A interação gera uma consequência legível e exige correção ou defesa da decisão.

**Domínio e autonomia —** O percurso começa guiado, avança para decisões independentes e termina com um projeto que admite soluções diferentes.

**Aprendizagem sem punição —** O erro é evidência de aprendizagem. Não há vidas perdidas, cobrança, prazo compulsório nem bloqueio permanente, e a revisão continua disponível.

## Fronteiras com os outros jogos

**Raccoon.ml —** Aprendizado de máquina em geral, com um mundo de previsão. Quem o fez pula o começo pelo diagnóstico.

**Finch.stat —** Intervalo, regressão e amostra. Autocorrelação é ensinada aqui.

**Squirrel.sheet e Owl.bi —** Tendência em planilha e painel. O mundo 12 entrega para eles.

**Orca.ml —** Operar modelos em escala. **Fox.fin** cobre projeção de empresa e cenários.

**Sloth.invest (proposta) —** Investir sem tentar adivinhar o mercado.

# 3. Mecânicas e ciclo de jogo

## Interação central

Uma linha do tempo tem uma cortina: à esquerda, o que já se sabe; à direita, o que ainda não aconteceu. O jogador prevê, move a cortina e vê o erro. O mesmo método é testado em várias datas de corte, e não em uma só.

A referência ingênua fica sempre no gráfico. Se o modelo do jogador perde para ela, isso aparece primeiro, antes de qualquer elogio.

## Ciclo de uma missão

**1.** Olhar a série e escrever o que se repete e o que mudou.

**2.** Fazer a previsão mais simples.

**3.** Propor um modelo e prever o erro dele.

**4.** Mover a cortina por várias datas e comparar.

**5.** Entregar faixa, custo do erro e data de revisão.

## Tipos de atividade

**Ler a série —** Separar tendência, estação, feriado e acidente.

**Prever à mão —** Desenhar antes de calcular.

**Ajustar —** Escolher parâmetros com motivo.

**Achar o futuro escondido —** Descobrir informação que não existiria na data.

**Decidir —** Transformar previsão em estoque, equipe ou orçamento.

## Feedback e progressão

O retorno separa quatro situações: futuro usado no treino, modelo pior que o palpite simples, faixa estreita demais e medida errada para o negócio. A primeira vitória vem em até dois minutos: prever a venda de amanhã repetindo a semana passada, e ver que funciona bem.

Soluções diferentes são aceitas quando cumprem o pedido, e todo exercício pode ser refeito do início. A primeira tentativa não determina a nota final.

**Dicas em três degraus —** Pergunta de orientação; pista sobre o conceito; exemplo ou solução explicada. Depois da solução, vem um caso equivalente para confirmar autonomia.

**Revisão —** Conceitos errados voltam em contextos diferentes, separando erro de conceito, erro de operação e necessidade de acessibilidade.

**Recompensas —** Dobras, abas e discos para montar páginas próprias, e um registro público, dentro do jogo, dos próprios erros e acertos. XP sinaliza atividade, não domínio. Não há ranking.

# 4. Currículo e mundos 01–06

## 01. First Fold

**Conteúdo —** Data, frequência, fuso, buraco, duplicata, soma por período.

**Missão —** Arrumar o caderno de vendas da padaria.

**Aceite —** Série regular, com buraco marcado e não inventado.

## 02. Seasons

**Conteúdo —** Tendência, sazonalidade, ciclo, feriado, decomposição clássica e STL.

**Missão —** Descobrir se a feira cresceu ou se só era dezembro.

**Aceite —** Componentes separados e lidos sem exagero.

## 03. Curtain

**Conteúdo —** Previsão ingênua, ingênua sazonal, média móvel, corte no tempo, validação com origem móvel, vazamento.

**Missão —** Construir a referência que todos terão de vencer.

**Aceite —** Nenhuma informação do futuro usada.

## 04. Scales

**Conteúdo —** MAE, RMSE, MAPE, MASE, viés, custo de faltar e de sobrar.

**Missão —** Escolher a régua com o Seu Alce.

**Aceite —** Medida justificada; problema do MAPE perto de zero reconhecido.

## 05. Snowball

**Conteúdo —** Suavização exponencial simples, Holt, Holt-Winters, ETS.

**Missão —** Dar mais peso ao que é recente, sem esquecer a estação.

**Aceite —** Efeito de cada parâmetro previsto antes do ajuste.

## 06. Footprints

**Conteúdo —** Estacionariedade, diferença, autocorrelação, ACF e PACF, passeio aleatório.

**Missão —** Ler as pegadas que o passado deixou.

**Aceite —** Dependência distinguida de coincidência.

# 5. Currículo e mundos 07–12

## 07. ARIMA Lodge

**Conteúdo —** ARIMA, SARIMA, SARIMAX, variáveis externas, resíduos, escolha automática.

**Missão —** Prever a pista de esqui com a neve informada.

**Aceite —** Resíduos conferidos; variável externa disponível na data.

## 08. Prophet Hall

**Conteúdo —** Prophet: tendência com mudanças, sazonalidades, feriados, ajuste e limites.

**Missão —** Tratar Carnaval, Páscoa e promoções.

**Aceite —** Comparação justa com Holt-Winters e com a referência.

## 09. Many Shelves

**Conteúdo —** XGBoost e LightGBM com defasagens, muitas séries, demanda intermitente, Croston, produto novo.

**Missão —** Planejar trezentos itens da farmácia.

**Aceite —** Ganho medido por grupo, inclusive nos itens raros.

## 10. Fan

**Conteúdo —** Faixa de previsão, quantis, cobertura, previsão conformal, cenário.

**Missão —** Convencer a Prefeita a aceitar uma faixa.

**Aceite —** Cobertura conferida: a faixa de 80% acerta perto de 80%.

## 11. Frost

**Conteúdo —** Anomalia, mudança de regime, atualização, monitoramento, hierarquia, modelos prontos como Chronos e TimesFM.

**Missão —** Decidir quando parar de confiar no modelo.

**Aceite —** Regra de alerta definida antes do problema.

## 12. Almanac

**Conteúdo —** Projeto final: uma previsão usada em uma decisão.

**Missão —** Publicar o almanaque da cidade.

**Aceite —** Referência, validação, faixa, custo e revisão defendidos.

# 6. Missão de referência e projeto final

## O modelo que errava só nove

A padaria registrou as vendas por estação durante três anos. O último ano foi 108, 130, 98 e 172. Um consultor traz um modelo caro e anuncia: “erro médio de só 9 pães!”. As vendas reais do ano seguinte foram 112, 135, 102 e 178.

**1.** Perguntar: nove é pouco comparado a quê?

**2.** Calcular o palpite mais simples com estação, que repete o ano anterior: erros de 4, 5, 4 e 6, média de 4,75.

**3.** Calcular outros palpites. Repetir o último valor, 172, dá erro médio de 43,25. Usar a média dos três anos, 122,25, dá 24,75. O palpite simples precisa ser o certo para a série.

**4.** Concluir que o modelo caro erra quase o dobro de uma conta que cabe em um papel.

**5.** Procurar o que ainda dá para melhorar: o palpite ficou abaixo do real nas quatro estações, sinal de crescimento que ele ignora.

**Critério de conclusão —** O jogador compara com a referência sazonal, identifica o viés e propõe um próximo passo que possa vencê-la.

**Transferência —** Outro modelo vence a referência com folga nos testes e fracassa na vida real. As datas tinham sido embaralhadas antes de separar treino e teste, e o modelo treinou com dias posteriores aos que previa. Trocar de algoritmo não resolve.

## Projeto final: O almanaque de Seis Semanas

Escolher uma série pública ou própria e uma decisão que dependa dela. Entregar limpeza, referência, pelo menos dois métodos de famílias diferentes, validação com origem móvel, faixa conferida, custo do erro e regra de revisão. Durante o projeto acontece uma mudança brusca, e o jogador decide se ajusta, refaz ou suspende a previsão.

## Rubrica de avaliação (proposta)

- Leitura da série, limpeza e referência (25%).

- Validação sem futuro e comparação justa (30%).

- Modelo, faixa e diagnóstico (25%).

- Decisão, custo do erro e clareza (20%).

# 7. Experiência, interface e avaliação

## Navegação e telas

Início → mapa dos mundos → missão → bancada → verificação → revisão → registro de progresso. As estações são o livro, a linha do tempo com cortina, a balança de erros, a sala dos modelos e o registro de previsões. No celular, a cortina se move por botões de período.

## Acessibilidade e localização

Cada gráfico tem tabela e resumo falado; previsto e real usam traço e rótulo diferentes, além de cor; a cortina funciona por teclado; páginas que se abrem têm versão parada.

Tudo funciona por teclado e por toque, sem depender de áudio, de cor isolada ou de velocidade. O modo de movimento reduzido vale para todas as animações. Português brasileiro e inglês têm o mesmo conteúdo, com glossário bilíngue; termos técnicos e mensagens originais das ferramentas ficam em inglês, com explicação ao lado.

## Avaliação e certificação

Proposta: concluir as missões essenciais dos 12 mundos e o projeto final com pelo menos 75% na rubrica, sem falha crítica de segurança, de honestidade da evidência ou de conceito. Revisão e nova tentativa são livres. O certificado é de conclusão do curso, não de acreditação profissional.

**Indicadores para validar o design —** Conclusão por mundo, mudança entre diagnóstico e desafio final, erros recorrentes e recuperação, uso de dicas, acessibilidade e abandono. Coletar só o necessário, sem rastreamento intrusivo.

# 8. Escopo de desenvolvimento e validação

## Execução conceitual

Python no navegador, com o Pyodide já usado na coleção. A versão conferida traz statsmodels, scikit-learn, XGBoost e LightGBM, o que cobre Holt-Winters, ARIMA, SARIMAX e os modelos com defasagens. Falta medir peso e tempo no celular.

O Prophet não está nessa lista e depende de um motor de compilação difícil de levar ao navegador. No mundo 08, o jogo usa uma versão didática da mesma ideia (tendência com mudanças, sazonalidade e feriados), diz isso na tela e mostra ao lado o código e os resultados do Prophet real, calculados antes. O Prophet real roda no caderno.

**Caderno no Google Colab —** O mundo 08 termina com um caderno que roda o Prophet real na mesma série do jogo, para comparar com a versão didática. O mundo 11 oferece outro, com Chronos ou TimesFM. O caderno abre pelo botão “Abrir no Google Colab” ou é baixado como .ipynb, para quem prefere o próprio computador ou não quer conta Google. É um complemento: missões, projeto final e certificado não dependem dele, e o progresso não é enviado ao Google. O jogo avisa antes de sair da página que o serviço é de outra empresa, que o uso gratuito tem limites variáveis e que o trabalho precisa ser salvo. Os dados do caderno são os do jogo, e trocar pela própria série é o passo seguinte.

## Etapas do produto

**MVP —** Mundos 01–05, até Holt-Winters.

**Expansão —** Mundos 06–09, com ARIMA, Prophet e muitas séries; depois 10–12, com faixa, operação e projeto final. Cada lote só avança após o piloto do anterior.

## Critérios de pronto

- Cada mundo tem objetivo de aprendizagem, missão, estados de sucesso e erro, dicas e teste independente.

- Toda comparação usa as mesmas datas de corte e inclui a referência ingênua.

- Resultados do Prophet mostrados no jogo têm versão, código e dados registrados.

- Feriados brasileiros móveis conferidos para os anos usados.

- Cada caderno roda do começo ao fim em uma sessão nova do Colab gratuito, com versões fixadas, e é testado de novo a cada revisão do jogo.

- Teclado, leitura no celular e no computador e paridade PT-BR/EN verificados.

- Dados, exemplos e arte com origem e direitos registrados.

- Piloto com pessoas do público, revisão pedagógica e correção do que atrapalhar a conclusão.

## Riscos e mitigação

Decorar siglas; Prophet didático ser confundido com o real; promessa de adivinhar o futuro; peso no celular. Mitigar com referência sempre visível, aviso claro, faixa obrigatória e carregamento por mundo.

# 9. Pesquisa contínua e governança

Obrigação Code Fauna: um ciclo de pesquisa e atualização de conhecimento (CKU) pelo menos a cada dois meses, inclusive após a publicação, para manter o conteúdo confiável e os exemplos reproduzíveis.

## Fontes

Documentação de statsmodels e Prophet, livros abertos sobre previsão, competições de previsão, IBGE e bases públicas brasileiras.

Conferido em 29/12/2026:

- Google Colab: gratuito, sem garantia de recursos, com sessões de até 12 horas no uso gratuito e placa de vídeo sujeita a disponibilidade: research.google.com/colaboratory/faq.html

- Prophet 1.6.0, publicado em 10/12/2026, licença MIT: pypi.org/project/prophet

- Pyodide 314.0.8: traz statsmodels 0.14.6, scikit-learn 1.8.0, XGBoost 2.1.4 e LightGBM 4.6.0; não traz Prophet. Conferido na lista de pacotes da própria versão.

- Estudo de dezembro de 2026 com mil séries semanais do varejo: Chronos-2, TimesFM-2.5, AutoARIMA e N-HiTS ficaram empatados em acerto, com custos muito diferentes: arxiv.org/pdf/2612.08361. Vale para aquele tipo de série, e não para todas.

- Acerto da marmota, cerca de 35%: cnycentral.com, com dados da NOAA

- As contas da missão de referência foram conferidas por cálculo.

## Ciclo bimestral

**1.** Inventariar fontes, dependências, exemplos, links e dúvidas de alunos, com data e responsável.

**2.** Conferir a documentação primária e classificar as mudanças por impacto pedagógico, segurança e urgência.

**3.** Propor ajustes em ementa, missões, textos, traduções ou testes, sem romper objetivos já estabelecidos.

**4.** Validar em ambiente isolado, com testes de regressão e revisão de acessibilidade.

**5.** Registrar decisão, versão, evidências e próxima revisão. Publicar apenas conteúdo verificado.

**Revisão extraordinária —** Não esperar o próximo ciclo diante de falha de segurança, mudança de regra ou licença, incompatibilidade crítica ou erro que comprometa a avaliação.

**Status e decisões abertas —** GDD conceitual escrito a pedido do autor em 29/12/2026. Este documento não altera a coleção: o jogo não tem número, repositório, ementa nem cartão na página. Assunto, mascote e tipo de arte foram propostos em 29/12/2026 e incluídos na lista a pedido do autor. Falta o autor confirmar se era o Prophet a ferramenta do Facebook que ele tentava lembrar. O nome precisa de pesquisa de marca. Slogan, personagens, universo, currículo, rubrica, MVP e certificação são propostas para validação do autor. Este documento não representa produto implementado.
