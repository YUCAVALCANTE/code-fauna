# Certificados com código de validação

Todo curso da Code Fauna pode emitir um certificado com **código único** e **QR code**.
Qualquer pessoa confere o código em **[yucavalcante.com/code-fauna/validar/](https://yucavalcante.com/code-fauna/validar/)**.

- Só emite quem está **logado** na conta Code Fauna e **concluiu o curso**. Jogos sem login precisam ganhar login para emitir.
- Quem decide se o curso foi concluído é o **banco**, lendo o progresso salvo na conta. O navegador não consegue gravar um certificado direto.
- O certificado só sai depois de um **tempo mínimo** entre a primeira gravação do jogo na conta e a emissão, contado pelo relógio do servidor (veja a seção Tempo mínimo).
- O validador mostra só **nome, curso, carga horária e data**. Nada de e-mail ou outros dados da conta.
- Uma conta tem **um certificado por curso**. Emitir de novo devolve o mesmo código. O nome pode ser corrigido 2 vezes, até 7 dias depois da emissão, e o código continua o mesmo. Depois disso, o banco mantém o nome e devolve `nome_mantido: true`; o ajudante avisa a pessoa, e o jogo desenha `cert.nome`.
- Quem apaga a conta apaga também os certificados. Depois disso, o código deixa de validar.

Formato do código: `CF-<SIGLA>-XXXX-XXXX` (ex.: `CF-HRS-7K3Q-92XM`). O alfabeto não tem I, L, O nem U, para ninguém confundir 1/I, 0/O. O validador aceita o código com ou sem traços, em maiúsculas ou minúsculas.

## Peças compartilhadas (já ficam no hub)

| Peça | Onde |
| --- | --- |
| Tabelas `certificado_cursos` e `certificados`, funções `emitir_certificado` e `validar_certificado` | `supabase/certificados.sql` (também no fim do `code-fauna-tudo.sql`) |
| Página do validador | `validar/` → yucavalcante.com/code-fauna/validar/?c=CODIGO |
| Ajudante para os jogos | `js/certificado.js` |
| Gerador de QR code (MIT, Kazuhiko Arase) | `js/vendor/qrcode.js` |

## Integração em cada jogo

### 1. Cadastrar o curso no banco

Cada curso tem uma linha em `certificado_cursos`. Ela diz onde está o progresso e quantos itens fecham o curso:

| Coluna | O que é |
| --- | --- |
| `jogo` | código do jogo (o mesmo das métricas): `py`, `web`, `lab`, `rs`, `sql`, `flow`, `sec`, `net`, `sh`, `math`, `ux` |
| `sigla` | 2 a 4 letras que aparecem no código (ex.: `HRS`) |
| `curso_pt`, `curso_en` | nome do curso como sai no validador |
| `tabela` | tabela de progresso do jogo (ex.: `progresso_rs`) |
| `chave` | campo do JSON `dados` com os itens concluídos, como um objeto `{ id: {...} }` |
| `campo_ok` | se preenchido, só conta itens com esse campo `true` (ex.: `concluida`); vazio conta todas as chaves |
| `minimo` | quantos itens fecham o curso |
| `prova_minimo` | acertos para passar na prova, de 10; 0 = sem prova |
| `minutos_minimos` | tempo mínimo até a emissão, em minutos corridos (sem valor próprio: 120) |

Já cadastrados:

| jogo | sigla | regra |
| --- | --- | --- |
| `rs` (Hermit.rs) | `HRS` | `progresso_rs.dados.feitas` com 77 missões |
| `lab` (Sepia.lab) | `SPL` | `progresso_sepia.dados.missoes` com 20 missões `concluida = true` (18 principais + 2 integradoras) |
| `py` (Coral.py) | `CPY` | `progresso.dados.done` com 48 lições |
| `web` (Silk.web) | `SWB` | `progresso_web.dados.done` com 82 lições |
| `ux` (Morpho.ux) | `MUX` | `progresso_ux.dados.missoes` com 13 missões `concluida = true` (tabela criada pelo `supabase/esquema.sql` do morpho-ux) |
| `sql` (Mole.sql) | `MSQ` | `progresso_sql.dados.missoes` com 19 entradas `concluida = true` (as 18 missões das câmaras + o projeto final) |
| `math` (Nautilus.math) | `NMT` | `progresso_math.dados.missoes` com 21 entradas `concluida = true` (as 20 missões dos dez mundos + o projeto final) (tabela criada pelo `supabase/esquema.sql` do nautilus-math) |
| `stat` (Finch.stat) | `FST` | `progresso_stat.dados.missoes` com 33 itens `concluida = true`: as 32 missões e o projeto final aprovado, guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do finch-stat) |
| `money` (Penguin.money) | `PMN` | `progresso_money.dados.missoes` com 28 missões `concluida = true` (tabela criada pelo `supabase/esquema.sql` do penguin-money) |
| `fin` (Fox.fin) | `FFN` | `progresso_fin.dados.missoes` com 8 missões `concluida = true` (tabela criada pelo `supabase/esquema.sql` do fox-fin) |
| `sheet` (Squirrel.sheet) | `SQS` | `progresso_sheet.dados.licoes` com 20 lições e desafios `concluida = true` (tabela criada pelo `supabase/esquema.sql` do squirrel-sheet) |
| `sh` (Raven.sh) | `RSH` | `progresso_sh.dados.missoes` com 11 missões `concluida = true` (os 10 mundos + o projeto final; tabela criada pelo `supabase/esquema.sql` do raven-sh) |
| `flow` (Beaver.flow) | `BFL` | `progresso_flow.dados.missoes` com 21 missões `concluida = true` (tabela criada pelo `supabase/esquema.sql` do beaver-flow) |
| `sec` (Mantis.sec) | `MSC` | `progresso_sec.dados.missoes` com 21 itens `concluida = true`: as 20 missões dos 10 mundos e o projeto final aprovado, guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do mantis-sec) |
| `net` (Tern.net) | `TNT` | `progresso_net.dados.missoes` com 21 itens `concluida = true`: as 20 missões dos dez mundos e o projeto final aprovado, guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do tern-net) |
| `bi` (Owl.bi) | `OBI` | `progresso_bi.dados.licoes` com 20 lições e desafios `concluida = true` (tabela criada pelo `supabase/esquema.sql` do owl-bi) |
| `gov` (Elephant.gov) | `EGV` | `progresso_gov.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 70), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do elephant-gov) |
| `geo` (Turtle.geo) | `TGE` | `progresso_geo.dados.licoes` com 50 itens `concluida = true`: as 40 lições e as 10 missões, a última delas o projeto final com nota mínima 75 (tabela criada pelo `supabase/esquema.sql` do turtle-geo) |
| `ml` (Raccoon.ml) | `RML` | `progresso_ml.dados.licoes` com 72 itens `concluida = true`: as 54 lições e as 18 missões dos 18 mundos, a última delas o projeto final com nota mínima 75 (tabela criada pelo `supabase/esquema.sql` do raccoon-ml) |
| `dl` (Axolotl.dl) | `AXL` | `progresso_dl.dados.missoes` com 35 itens `concluida = true`: as 34 missões dos 18 mundos e o projeto final aprovado, guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do axolotl-dl) |
| `bot` (Meerkat.bot) | `MKT` | `progresso_bot.dados.licoes` com 60 itens `concluida = true`: as 50 lições, as 9 missões e o projeto final aprovado dos 10 mundos (tabela criada pelo `supabase/esquema.sql` do meerkat-bot). As quatro lições acrescentadas em janeiro de 2027 (GraphRAG, graph engineering, taxonomias e ontologias, e OAuth para agentes) são extras e não contam para os 60 |
| `ts` (Armadillo.ts) | `ATS` | `progresso_ts.dados.licoes` com 50 itens `concluida = true`: as 40 lições e as 10 missões dos 10 mundos, a última delas o projeto final com nota mínima 75 (tabela criada pelo `supabase/esquema.sql` do armadillo-ts) |
| `ino` (Firefly.ino) | `INO` | `progresso_ino.dados.missoes` com 36 itens `concluida = true`: as 36 lições dos 18 mundos, a última delas o projeto final do Mundo 18 (tabela criada pelo `supabase/esquema.sql` do firefly-ino) |
| `cloud` (Falcon.cloud) | `FCL` | `progresso_cloud.dados.missoes` com 25 itens `concluida = true`: as 24 missões dos 12 mundos e o projeto final aprovado (nota mínima 80, sem erro crítico), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do falcon-cloud) |
| `app` (Koala.app) | `KOA` | `progresso_app.dados.missoes` com 38 itens `concluida = true`: as 37 missões dos 12 mundos e o projeto final aprovado (nota mínima 70 de 100), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do koala-app) |
| `test` (Gecko.test) | `GKT` | `progresso_test.dados.missoes` com 25 itens `concluida = true`: as 24 missões dos 12 mundos e o projeto final aprovado (nota mínima 80, com a bancada cumprida), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do gecko-test) |
| `api` (Ant.api) | `ANT` | `progresso_api.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 80), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do ant-api) |
| `mlops` (Orca.ml) | `ORC` | `progresso_mlops.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 conveses e o projeto final aprovado (nota mínima 80, sem opção crítica), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do orca-ml) |
| `digital` (Capybara.digital) | `CAP` | `progresso_digital.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final "Um dia digital em Igará" aprovado pela Jaci (nota mínima 80), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do capybara-digital) |
| `product` (Chameleon.product) | `CHM` | `progresso_product.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final "A decisão do Estúdio Furta-Cor" aprovado (nota mínima 80, sem decisão crítica), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do chameleon-product) |
| `ai` (Lynx.ai) | `LNX` | `progresso_ai.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final "Um fluxo de trabalho com IA que se defende" aprovado pela Dra. Marta (nota mínima 80, sem escolha crítica, com a bateria do pedido, a revisão, a reviravolta e a limitação cumpridas), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do lynx-ai) |
| `a11y` (Bat.a11y) | `BAT` | `progresso_a11y.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, com as três tarefas essenciais funcionando), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do bat-a11y) |
| `ops` (Otter.ops) | `OTR` | `progresso_ops.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final "O atendimento do porto, antes e depois" aprovado pela Mestra Iara (nota mínima 80, com os quatro laboratórios cumpridos: mapa do processo, cronograma, riscos e painel), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do otter-ops) |
| `price` (Bear.price) | `BRP` | `progresso_price.dados.missoes` com 31 itens `concluida = true`: as 30 missões dos 10 mundos e o projeto final aprovado (nota mínima 75, com as quatro bancadas cumpridas), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do bear-price) |
| `invest` (Sloth.invest) | `SLT` | `progresso_invest.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do sloth-invest) |
| `dev` (Collie.dev) | `CLD` | `progresso_dev.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, com os quatro passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do collie-dev) |
| `grid` (Eel.grid) | `EEL` | `progresso_grid.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do eel-grid) |
| `vec` (Starling.vec) | `STV` | `progresso_vec.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do starling-vec) |
| `auto` (Honeybee.auto) | `HNY` | `progresso_auto.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do honeybee-auto) |
| `q` (Cat.q) | `CTQ` | `progresso_q.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do cat-q) |
| `bio` (Platypus.bio) | `PLT` | `progresso_bio.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do platypus-bio) |
| `r` (Peacock.r) | `PCK` | `progresso_r.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do peacock-r) |
| `nosql` (Pangolin.db) | `PNG` | `progresso_nosql.dados.missoes` com 38 itens `concluida = true`: as 37 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do pangolin-db) |
| `cast` (Groundhog.cast) | `GRH` | `progresso_cast.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do groundhog-cast) |
| `nlp` (Lyrebird.nlp) | `LYR` | `progresso_nlp.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, sem falhar nos passos essenciais), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do lyrebird-nlp) |
| `rl` (Rat.rl) | `RAT` | `progresso_rl.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final aprovado (nota mínima 75, com os dois passos essenciais certos), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do rat-rl) |
| `copy` (Parrot.copy) | `PRT` | `progresso_copy.dados.missoes` com 31 itens `concluida = true`: as 30 missões dos 10 mundos e o projeto final aprovado (nota mínima 75, com os passos essenciais certos), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do parrot-copy) |
| `rec` (Magpie.rec) | `MGP` | `progresso_rec.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final "A vitrine nova" aprovado (nota mínima 75, com as decisões essenciais certas), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do magpie-rec) |
| `viz` (Bowerbird.viz) | `BWB` | `progresso_viz.dados.missoes` com 31 itens `concluida = true`: as 30 missões dos 10 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do bowerbird-viz) |
| `hub` (Weaver.hub) | `WVR` | `progresso_hub.dados.missoes` com 41 itens `concluida = true`: as 40 missões dos 10 mundos e o projeto final aprovado (nota mínima 75, com pelo menos 15 de 25 em cada critério), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do weaver-hub) |
| `arch` (Heron.arch) | `HRA` | `progresso_arch.dados.missoes` com 37 itens `concluida = true`: as 36 missões dos 12 mundos e o projeto final do sistema de inscrições aprovado (9 decisões, nota mínima 70), guardado como `projeto-final`. Missão pulada no "Já sei um pouco" não conta (tabela criada pelo `supabase/esquema.sql` do heron-arch) |
| `cicd` (Termite.cicd) | `TRM` | `progresso_cicd.dados.missoes` com 27 itens `concluida = true`: as 26 missões e o projeto final aprovado, guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do termite-cicd) |
| `chain` (Centipede.chain) | `CCH` | `progresso_chain.dados.licoes` com 50 itens `concluida = true`: as 40 lições e os 10 desafios dos 10 mundos (tabela criada pelo `supabase/esquema.sql` do centipede-chain) |
| `risk` (Hedgehog.risk) | `HDG` | `progresso_risk.dados.missoes` com 31 itens `concluida = true`: as 30 missões dos 10 mundos e o projeto final aprovado (nota mínima 75), guardado como `projeto-final` (tabela criada pelo `supabase/esquema.sql` do hedgehog-risk) |

Para um jogo novo, rode no SQL Editor. O exemplo abaixo é do Beaver.flow e usa valores ilustrativos: troque `chave` e `minimo` pelo formato real do progresso do jogo.

```sql
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo)
values ('flow', 'BFL', 'Beaver.flow · Engenharia de dados', 'Beaver.flow · Data engineering', 'progresso_flow', '<chave>', null, <minimo>)
on conflict (jogo) do update set curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok, minimo = excluded.minimo;
```

Se o progresso do jogo não guarda os itens como um objeto `{ id: {...} }`, ajuste o jogo para guardar assim, ou abra uma decisão no hub para estender a regra. Não crie outra forma de emitir.

Quando o jogo tiver tabela de progresso nova, ela também precisa estar na lista permitida da coluna `tabela`, em `supabase/certificados.sql`.

Quando o número de missões mudar, atualize `minimo` na mesma entrega.

### 2. Carregar o ajudante

No HTML do jogo, depois do Supabase:

```html
<script src="/code-fauna/js/vendor/qrcode.js"></script>
<script src="/code-fauna/js/certificado.js"></script>
```

Os arquivos ficam na mesma origem (yucavalcante.com), então um CSP com `script-src 'self'` já deixa carregar. O `connect-src` precisa ter `https://mssudkzjvzbbdnlwnxso.supabase.co`, como já têm os jogos com login.

### 3. Emitir na tela do certificado

```js
const C = window.CodeFaunaCertificado;
try {
  const cert = await C.emitir(sb, 'rs', nomeDigitado); // sb = cliente Supabase já logado
  // cert.codigo, cert.url, cert.nome, cert.curso_pt, cert.curso_en, cert.emitido_em
  el.querySelector('.cert-codigo').textContent = cert.codigo;
  el.querySelector('.cert-qr').innerHTML = C.qrSvg(cert.codigo);
  el.querySelector('.cert-link').href = cert.url;
} catch (e) {
  // e.motivo: precisa_entrar | curso_incompleto (e.feitos, e.minimo) | nome_invalido | curso_sem_certificado | tempo_minimo (e.texto) | rede
}
```

O que mostrar em cada caso:

- `precisa_entrar`: "Entre com a sua conta Code Fauna para emitir o certificado com código de validação." e o botão de login.
- `curso_incompleto`: quanto falta (`e.minimo - e.feitos`). Lembre que o banco lê o progresso **salvo na conta**: espere o envio do progresso terminar antes de emitir.
- `nome_invalido`: o nome precisa ter de 2 a 80 caracteres.
- `tempo_minimo`: o próprio ajudante abre uma janela que diz quanto falta e a partir de que hora voltar. O texto também vem em `e.texto`; mostre-o no lugar da mensagem de `rede`.
- `rede` ou `curso_sem_certificado`: "Não deu para emitir agora. Tente de novo em instantes."

### 4. O que vai no certificado impresso

- A **carga horária** do curso (`C.cargaHoraria(jogo)`; veja a seção Carga horária).

- O **código** em fonte monoespaçada.
- O **QR code** (`C.qrSvg(codigo)`), que leva a `yucavalcante.com/code-fauna/validar/?c=CODIGO`. Deixe pelo menos 2,5 cm no papel para a câmera ler.
- A linha: "Confira a autenticidade em yucavalcante.com/code-fauna/validar/" (EN: "Verify at yucavalcante.com/code-fauna/validar/").

Sem login ou sem curso completo, o jogo ainda pode mostrar o certificado local que já existe, mas **sem código e sem QR**, com um aviso de que só o certificado emitido pela conta é validável.

### 5. Testar antes do PR

1. Com uma conta de teste, conclua o curso (ou preencha o progresso dela no banco de teste).
2. Emita: o código aparece e o QR abre o validador com "Certificado válido".
3. Emita de novo: o código é o mesmo.
4. Com outra conta, sem concluir: recebe `curso_incompleto`.
5. Deslogado: recebe `precisa_entrar`.

## Tempo mínimo

O progresso é gravado pelo navegador, então quem sabe mexer consegue forjar a conclusão. O relógio do servidor, não. Por isso o banco anota a hora da primeira gravação de cada conta em cada jogo (`certificado_relogio`) e só emite depois de `minutos_minimos` (decisão 0055).

- **Valor:** um quarto da carga horária. Coral.py, 12 horas de carga: 3 horas. São minutos corridos, com ou sem o jogo aberto.
- **Quem já tem certificado** reemite sempre, sem nenhuma conferência nova.
- **Quem já tinha o curso completo na conta** quando a regra entrou não espera.
- **Quem jogou sem conta até 31/12/2026** e só agora entrou: até 31/03/2027, o relógio começa no primeiro dia de estudo registrado no aparelho. Essas datas vêm do navegador e podem ser forjadas; por isso a tolerância tem prazo.
- **Apagar o progresso** não zera o relógio. Apagar a conta apaga a linha.
- **Curso novo** ganha o relógio sozinho ao entrar em `certificado_cursos`. Crie a tabela de progresso antes do `insert`.

O que isso não resolve: quem forjar o progresso e esperar o tempo passar ainda emite.

Ao mudar a carga horária, mude também os minutos em `supabase/certificados.sql`. `python3 ferramentas/script_tempo_minimo.py` confere os dois e gera o script para o SQL Editor. O teste é `testes/tempo-minimo.sql`, no CI.

Não rode no banco scripts antigos que recriam `emitir_certificado` (como o `code-fauna-tudo.sql` de dezembro): eles desfazem esta regra. Se acontecer, rode o script do tempo mínimo de novo.

## Prova curta

Curso com `prova_minimo` maior que zero em `certificado_cursos` só emite para quem passou na prova (decisão 0056). Piloto: Coral.py, 7 de 10.

- O banco sorteia uma pergunta de cada um de 10 assuntos, embaralha as opções e corrige. O navegador nunca recebe o gabarito: depois da entrega, vêm só a nota e os assuntos a rever.
- `js/certificado.js` abre a prova (`js/prova.js`, `css/prova.css`) quando o banco responde `prova_pendente`. Passando, a emissão segue sozinha. O jogo só precisa mostrar `e.texto` no erro e, se quiser, passar o bicho: `C.emitir(sb, jogo, nome, { mascote: estado => html, licoes: () => abrirAsLicoes() })`. Para avisar antes do clique que existe prova: `C.temProva(sb, jogo)`.
- A cara da prova vem das variáveis em `css/prova.css`, por jogo: `[data-jogo=py]`.
- Sem passar, a próxima prova abre depois de 1 hora; na segunda vez, 4 horas; daí em diante, 24 horas. Ela não repete perguntas da anterior enquanto houver outras. Uma prova aberta vale 24 horas e guarda uma cópia das perguntas, então o banco de perguntas pode ser editado a qualquer hora.
- Quem já tem certificado não faz prova.

**As perguntas não entram em repositório público.** Ficam na tabela `certificado_perguntas` (fechada para todos) e no script que o dono do projeto roda no Supabase. Formato de `dados`: `{ tema: {pt, en}, pergunta: {pt, en}, codigo, opcoes: [{pt, en} × 4], certa: 0 }`.

Testes, com perguntas inventadas: `testes/prova.sql` (servidor) e `testes/prova.mjs` (tela).

## Carga horária

A carga horária é um número fixo por curso, guardado em `js/certificado.js` (`CodeFaunaCertificado.cargaHoraria(jogo)`). Ela não fica no banco, então mudar a carga não exige rodar SQL. O validador mostra a carga, e cada jogo deve imprimi-la no certificado ("Carga horária: 12 horas" / "Workload: 12 hours").

A estimativa vem do conteúdo de cada jogo, arredondada para a hora mais próxima:

| Curso | Base da estimativa | Carga |
| --- | --- | --- |
| Coral.py (`py`) | 48 lições: 2 min por lição + 1 min por cartão (101) + 2 min por exercício (263) ≈ 12,0 h | **12 horas** |
| Silk.web (`web`) | 82 lições: 2 min por lição + 1 min por cartão (252) + 2 min por exercício (410) ≈ 20,6 h | **21 horas** |
| Sepia.lab (`lab`) | 20 missões com a duração que o próprio jogo mostra (172 min) ≈ 2,9 h | **3 horas** |
| Squirrel.sheet (`sheet`) | 16 lições e 4 desafios dos mundos 01 a 04: 2 min por lição + 1 min por cartão (48) + 2 min por exercício (35) + 4 min por planilha interativa (22) ≈ 4,1 h | **4 horas** |
| Owl.bi (`bi`) | 16 lições e 4 desafios dos mundos 01 a 04: 2 min por lição + 1 min por cartão + 2 min por exercício + 4 min por bancada de BI (árvore, chave/duplicatas, estrela, medida) ≈ 3 h | **3 horas** |
| Hermit.rs (`rs`) | 77 missões com a fórmula de minutos do próprio jogo ≈ 10,5 h | **10 horas** |
| Morpho.ux (`ux`) | 13 missões (12 módulos e o projeto final) com a duração que o próprio jogo mostra (209 min) ≈ 3,48 h | **3 horas** |
| Mole.sql (`sql`) | 6 missões do MVP, estimativa da equipe do jogo | **2 horas** |
| Raven.sh (`sh`) | 11 consoles (10 mundos e o projeto final), cada um com lição, 4 a 5 etapas no terminal simulado e um caso de transferência, cerca de 50 min cada ≈ 9,5 h | **10 horas** |
| Beaver.flow (`flow`) | 21 missões dos mundos, estimativa da equipe do jogo | **5 horas** |
| Mantis.sec (`sec`) | 20 missões dos 10 mundos (lição, previsão, console de defesa e caso novo), a uns 18 min cada pela duração que o próprio jogo mostra (≈ 360 min), mais o projeto final com rubrica (≈ 30 min) ≈ 6,5 h | **7 horas** |
| Tern.net (`net`) | 20 missões dos dez mundos (lição, previsão, bancada de rede e caso novo), a uns 22 min cada (≈ 440 min), mais o projeto final com dossiê e rubrica (≈ 30 min) ≈ 7,8 h | **8 horas** |
| Nautilus.math (`math`) | 20 missões dos dez mundos (lição, previsão, laboratório e transferência), cerca de 30 min cada, mais o projeto final com relatório | **12 horas** |
| Finch.stat (`stat`) | 32 missões dos 16 mundos (lição, previsão, bancada e caso novo), a uns 22 min cada pela duração que o próprio jogo mostra (≈ 704 min), mais o projeto final com rubrica (≈ 30 min) ≈ 12,2 h | **12 horas** |
| Penguin.money (`money`) | 28 missões dos 14 mundos (lição, previsão, laboratório e caso novo), cerca de 30 min cada, mais os desafios de explicação dos atos e o projeto final (plano de 12 meses com rubrica) | **16 horas** |
| Fox.fin (`fin`) | 40 missões dos 20 mundos, com o projeto final, a uns 22 min cada pela duração que o próprio jogo mostra (≈ 880 min) ≈ 14,7 h | **15 horas** |
| Squirrel.sheet (`sheet`) | 16 lições e 4 desafios dos mundos 01 a 04: 2 min por lição + 1 min por cartão (48) + 2 min por exercício (35) + 4 min por planilha interativa (22) ≈ 4,1 h | **4 horas** |
| Owl.bi (`bi`) | 16 lições e 4 desafios dos mundos 01 a 04: 2 min por lição + 1 min por cartão + 2 min por exercício + 4 min por bancada de BI (árvore, chave/duplicatas, estrela, medida) ≈ 3 h | **3 horas** |
| Elephant.gov (`gov`) | 36 missões dos 12 mundos (abertura, duas ou três etapas, caso novo e regra), a uns 12 min cada (≈ 432 min), mais o projeto final com 7 decisões (≈ 30 min) ≈ 7,7 h | **8 horas** |
| Firefly.ino (`ino`) | 36 lições dos 18 mundos (duas ideias, 4 ou 5 exercícios com circuito simulado e um caso novo), a uns 16 min cada (≈ 576 min) ≈ 9,6 h | **10 horas** |
| Falcon.cloud (`cloud`) | 24 missões dos 12 mundos (lição, previsão, bancada e caso novo), a uns 22 min cada pela duração que o próprio jogo mostra (≈ 528 min), mais o projeto final com rubrica (≈ 30 min) ≈ 9,3 h | **9 horas** |
| Turtle.geo (`geo`) | 40 lições e 10 missões dos 10 mundos: 2 min por lição + 1 min por cartão (90) + 2 min por pergunta (79) + 4 min por bancada de mapa (28) ou missão com código (44) ≈ 10,6 h | **11 horas** |
| Raccoon.ml (`ml`) | 54 lições e 18 missões dos 18 mundos: 2 min por lição ou missão (144) + 1 min por cartão (127) + 2 min por pergunta (122) + 4 min por bancada (32) ou missão com código (56) ≈ 14,5 h | **14 horas** |
| Axolotl.dl (`dl`) | 34 missões dos 18 mundos: uns 5 min de leitura do caso por missão (170) + 3 min por exercício (62) + 10 min por laboratório de rede neural (6), mais o projeto final com rubrica (≈ 30 min) ≈ 7,4 h | **7 horas** |
| Meerkat.bot (`bot`) | 50 lições, 9 missões e o projeto final dos 10 mundos: 2 min por lição ou missão (120) + 1 min por cartão (149) + 2 min por pergunta (99) + 4 min por exercício de código (71) ou bancada interativa (18) ≈ 13,7 h | **14 horas** |
| Armadillo.ts (`ts`) | 40 lições e 10 missões dos 10 mundos: 2 min por lição ou missão (100) + 1 min por cartão (105) + 2 min por pergunta (41) + 4 min por exercício de código (77) ou bancada interativa (49) ≈ 13,2 h | **13 horas** |
| Koala.app (`app`) | 37 missões dos 12 mundos: 4 min de caso por missão (148) + 2 min por pergunta, linha, classificação ou ordem (374) + 7 min por exercício de Dart ou de tela no motor de verdade (581) + 10 min por oficina (120), mais o projeto final em sete tarefas e três decisões (≈ 90 min) ≈ 21,9 h | **22 horas** |
| Gecko.test (`test`) | 24 missões dos 12 mundos: 4 min de caso e ideia por missão (96) + 2 min por pergunta (110) + 12 min por bancada em que a pessoa escreve e roda testes (228), mais o projeto final com oito decisões e uma bancada (≈ 60 min) ≈ 8,2 h, arredondado para cima pelas revisões | **9 horas** |
| Ant.api (`api`) | 36 missões dos 12 mundos: 4 min de caso e ideia por missão (144) + 2 min por pergunta de escolha, número, classificação ou ordem, contando a de transferência (180 → 360) + 8 min por bancada no servidor simulado (26 → 208) + 12 min por oficina em que a pessoa escreve JavaScript conferido por testes (39 → 468), mais o projeto final em oito decisões (≈ 45 min) ≈ 20,4 h | **20 horas** |
| Orca.ml (`mlops`) | 36 missões dos 12 conveses: 4 min de caso e ideia por missão (144) + 2 min por pergunta, número, classificação ou ordem + 8 a 10 min por simulação com metas (15 simulações em 8 instrumentos) e por exercício de código ou gráfico, mais o projeto final em dez decisões (≈ 60 min) ≈ 15 h | **15 horas** |
| Capybara.digital (`digital`) | 36 missões dos 12 mundos, pensadas para quem nunca usou computador: 5 min de caso e ideia por missão (180) + 3 min por pergunta de escolha, classificação, ordem ou número, num ritmo de iniciante (43 → 129) + 10 min por laboratório no aparelho simulado (36 → 360), mais o projeto final com quatro laboratórios e seis decisões (≈ 60 min) ≈ 12,2 h | **12 horas** |
| Chameleon.product (`product`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, classificação, ordem ou número, contando a de transferência (80 → 200) + 14 min por quadro de prática em que a pessoa faz a conta (funil, coorte, TAM, RICE, teste A/B, amostra, CAC, LTV, payback) e decide (35 → 490), mais o projeto final em 11 passos (≈ 90 min) ≈ 16 h | **16 horas** |
| Lynx.ai (`ai`) | 36 missões dos 12 mundos: 4 min de caso e ideia por missão (144) + 2 min por pergunta de escolha, classificação, ordem ou número, contando a de transferência (120 → 240) + 1 min por pergunta de revisão (73) + 10 min por laboratório (mesa de pedido, prova de revisão, rubrica, incidente e contrafactual: 44 → 440), mais o projeto final em nove decisões com a reviravolta (≈ 60 min) ≈ 16 h | **16 horas** |
| Bat.a11y (`a11y`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou caça ao erro, contando a de transferência (61 → 152) + 12 min por página para consertar e conferir nas quatro passagens (31 → 372) + 8 min por painel de campos ou texto para escrever (14 → 112) + 10 min por bancada de contraste ou orçamento (2 → 20) + 1 min por pergunta de revisão (36), mais o projeto final de dez passos (≈ 90 min) ≈ 16 h | **16 horas** |
| Otter.ops (`ops`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão, que são longos (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número, muitas com conta (caminho crítico, PERT, valor esperado, Little), contando a de transferência (141 → 352) + 1 min por pergunta de revisão (40) + 12 min por laboratório nos dez aparelhos de gestão simulados (quadro, EAP, cronograma em rede, equipes, riscos, processo, controle, linha, fila e painel: 38 → 456), mais o projeto final com quatro laboratórios e seis decisões (≈ 75 min) ≈ 18,4 h | **18 horas** |
| Bear.price (`price`) | 30 missões dos 10 mundos: 5 min de caso e ideia por missão (150) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número, muitas com conta (94 → 235) + 12 min por bancada em que a pessoa monta a conta e decide o preço (30 → 360), mais o projeto final com quatro bancadas e as decisões (≈ 75 min) ≈ 13,7 h, arredondado para cima pelas revisões e pela "Minha cozinha", em que a pessoa calcula o próprio produto | **15 horas** |
| Sloth.invest (`invest`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número, muitas com conta (186 → 465) + 8 min por bancada de conta ou simulação (32 → 256), mais o projeto final "A manta da família" (≈ 60 min) ≈ 16 h | **16 horas** |
| Collie.dev (`dev`) | 36 missões dos 12 mundos: 7 min de caso, ideia e palavras novas por missão, com código para ler (252) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número (40 → 100) + 4 min por diff para caçar linhas (11 → 44) + 10 min por bilhete em que a pessoa ajusta e compara o que volta (9 → 90) + 18 min por exercício em Python, escrito e rodado pela pessoa (12 → 216), mais o projeto final de dez passos (≈ 90 min) ≈ 13,2 h, arredondado para cima pelas revisões e pelo próprio AGENTS.md | **14 horas** |
| Eel.grid (`grid`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número, muitas com conta, contando a de transferência (115 → 288) + 12 min por bancada de simulação (31 → 372), mais o projeto final de nove passos (≈ 75 min) ≈ 15,3 h, arredondado para cima pelas revisões e pela Oficina livre | **16 horas** |
| Starling.vec (`vec`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou leitura de SQL, contando a de transferência (74 → 185) + 8 min por céu de medir à mão (7 → 56) + 15 min por exercício de Python com NumPy (17 → 255) + 15 min por bancada (10 → 150), mais o projeto final de dez passos (≈ 90 min) ≈ 15,3 h, arredondado para cima pelas revisões e pela Oficina livre | **16 horas** |
| Honeybee.auto (`auto`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, classificação, ordem ou número (≈ 110 → 275) + 10 min por bancada em que a pessoa monta e roda o fluxo (26 → 260), mais o projeto final em três operações (≈ 90 min) ≈ 13 h, arredondado para cima pelas revisões e pela Bancada livre | **14 horas** |
| Cat.q (`q`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número, tabela, manchete ou caça ao erro (101 → 253) + 5 min por circuito para montar ou prever (38 → 190) + 15 min por exercício de Python com Qiskit (12 → 180) + 8 min por bancada (10 → 80), mais o projeto final (≈ 75 min) ≈ 16 h | **16 horas** |
| Platypus.bio (`bio`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou caça ao erro, contando a de transferência (63 → 158) + 8 min por exercício próprio do jogo, como fita, lente, pilha, alinhamento e árvore (16 → 128) + 15 min por exercício de Python (21 → 315) + 12 min por bancada (8 → 96), mais o projeto final (≈ 90 min) ≈ 16,1 h | **16 horas** |
| Peacock.r (`r`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número, tabela para marcar ou caça ao erro, contando a de transferência (48 → 120) + 5 min por corrente para prever passo a passo (3 → 15) + 8 min por bancada (5 → 40) + 9 min por exercício em R, escrito e rodado pela pessoa (55 → 495), mais o projeto final de dez passos (≈ 90 min) ≈ 15,7 h | **16 horas** |
| Pangolin.db (`nosql`) | 37 missões dos 12 mundos: 5 min de caso e ideia por missão (185) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número, tabela para marcar ou caça ao erro, contando a de transferência (72 → 180) + 5 min por peça para montar, caminho para traçar ou esteira para prever (5 → 25) + 8 min por bancada com previsão e medida (13 → 104) + 6 min por consulta escrita e rodada num dos quatro bancos (61 → 366), mais o projeto final de doze passos (≈ 90 min) ≈ 15,8 h | **16 horas** |
| Groundhog.cast (`cast`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou caça ao erro, contando a de transferência (60 → 150) + 5 min por previsão para desenhar, cortina para abrir ou disco para girar (6 → 30) + 10 min por bancada com contas na hora (18 → 180) + 12 min por exercício de Python (27 → 324), mais o projeto final de treze passos (≈ 90 min) ≈ 15,9 h | **16 horas** |
| Lyrebird.nlp (`nlp`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou saída do programa, contando a de transferência (90 → 225) + 4 min por peça de tipografia, como cortar, contar, marcar, rotular e caçar o erro (24 → 96) + 10 min por bancada com previsão, escolha e leitura dos erros (19 → 190) + 9 min por exercício em Python ou expressão regular, escrito e rodado pela pessoa (19 → 171), mais o projeto final (≈ 90 min) ≈ 15,9 h | **16 horas** |
| Rat.rl (`rl`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, conta, comparação ou caça ao erro, contando a de transferência (60 → 150) + 8 min por mesa para jogar ou desenhar a política (5 → 40) + 12 min por bancada com previsão, configuração, treino do agente e leitura do caderno (29 → 348) + 9 min por exercício em Python, escrito e rodado pela pessoa (14 → 126), mais o projeto final de dez passos (≈ 90 min) ≈ 15,6 h | **16 horas** |
| Parrot.copy (`copy`) | 30 missões dos 10 mundos: 5 min de caso e ideia por missão (150) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou caça ao trecho, contando a de transferência (57 → 143) + 10 min por texto escrito, rodado na tirinha e reescrito (35 → 350) + 5 min por aviso para montar, cortar ou testar com leitores (11 → 55) + 1 min por pergunta de revisão (30), mais o projeto final de doze passos (≈ 110 min) ≈ 14 h | **14 horas** |
| Magpie.rec (`rec`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem, número ou caça ao erro, contando a de transferência (48 → 120) + 6 min por peça da loja, como completar a tabela, montar a vitrine, podar regras, achar vizinhos, girar fatores, separar semanas e jogar o bandit (30 → 180) + 12 min por bancada em que se mudam as escolhas e se lê a medida (17 → 204) + 10 min por exercício em Python escrito e rodado pela pessoa (13 → 130) + 1 min por pergunta de revisão (36), mais o projeto final de onze decisões (≈ 90 min) ≈ 15,7 h | **16 horas** |
| Bowerbird.viz (`viz`) | 30 missões dos 10 mundos: 5 min de caso e ideia por missão (150) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número (57 → 143) + 12 min por bancada em que a pessoa monta a peça e conserta a leitura do visitante (33 → 396), mais o projeto final de nove passos (≈ 75 min) ≈ 12,7 h, arredondado para cima pelas revisões e pela Mesa livre, em que a pessoa usa os próprios dados | **14 horas** |
| Weaver.hub (`hub`) | 40 missões dos 10 mundos: 3 min de caso e ideia por missão (120) + 2 min por pergunta (115) + 6 min por mesa, quadro ou revisão no repositório simulado (30) + 7 min por texto escrito (19), mais o projeto final em sete entregas (≈ 60 min) ≈ 12,1 h | **12 horas** |
| Heron.arch (`arch`) | 36 missões dos 12 mundos: 5 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha ou caso novo (88 → 220) + 4 min por classificar, ordenar ou cálculo (61 → 244) + 10 min por laboratório de operação (7 → 70), mais o projeto final em 9 decisões (≈ 60 min) ≈ 12,9 h | **13 horas** |
| Termite.cicd (`cicd`) | 26 missões dos 13 primeiros mundos (lição, previsão, bancada e caso novo), a uns 22 min cada pela duração que o próprio jogo mostra (≈ 572 min), mais o projeto final com rubrica (≈ 30 min) ≈ 10 h | **10 horas** |
| Centipede.chain (`chain`) | 40 lições e 10 desafios dos 10 mundos: uns 7 min por lição ou desafio, contando previsão, bancada e pergunta final (≈ 350 min) ≈ 5,8 h | **6 horas** |
| Hedgehog.risk (`risk`) | 30 missões dos 10 mundos: 6 min de caso e ideia por missão (180) + 2,5 min por pergunta de escolha, múltipla escolha, classificação, ordem ou número (132 → 330) + 8 min por bancada de conta (10 → 80) + 8 min por conversa simulada (5 → 40), mais o plano de bolso (≈ 30 min), a bancada livre (≈ 30 min) e os três casos do projeto final (3 × 40 min) ≈ 13,5 h | **14 horas** |

A regra do Coral e do Silk é a mesma do Hermit: 2 minutos por lição, 1 por cartão e 2 por exercício. Quando o conteúdo de um curso mudar, recalcule e atualize `CARGA` na mesma entrega. Num jogo novo, acrescente o jogo ao mapa junto com o cadastro do curso.

No certificado impresso:

```js
const h = C.cargaHoraria('py'); // 12
// PT: 'Carga horária: ' + h + (h === 1 ? ' hora' : ' horas')
// EN: 'Workload: ' + h + (h === 1 ? ' hour' : ' hours')
```

## Limite honesto

O progresso de cada jogo é salvo pelo próprio navegador da pessoa, na conta dela. O banco confere esse progresso, e ninguém consegue gravar um certificado ou um código falso. Mas alguém com conhecimento técnico ainda pode editar o próprio progresso antes de emitir. O código garante que **aquele certificado foi emitido pela Code Fauna para aquela conta e não foi alterado**. Não é uma prova presencial. Para fechar essa porta, cada jogo teria que corrigir as respostas no servidor, o que fica para uma decisão futura.
