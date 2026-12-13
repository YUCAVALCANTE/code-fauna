# Contagem de visitas (GoatCounter)

Para saber quantas pessoas usam o site, o hub e cada jogo, mesmo sem login, toda página carrega
`/code-fauna/js/medicao.js`. Ele manda uma contagem anônima ao [GoatCounter](https://www.goatcounter.com),
serviço aberto e sem cookies (decisão: 2026-12-13, aprovada pelo dono do projeto).

- Painel: https://codefaunagames.goatcounter.com (conta criada com yu.codefauna@gmail.com, plano grátis).
- Uma conta só para tudo: como tudo fica em `yucavalcante.com`, cada jogo aparece separado pelo caminho
  (`/coral-py/...`, `/silk-web/...`, `/code-fauna/...`, `/` para o site pessoal).
- Eventos de jornada aparecem no painel como caminhos sem barra inicial: `coral-py/licao_fim/m03`.

## O que é enviado e o que não é

| Vai | Não vai |
| --- | --- |
| caminho da página (sem `?...`), título, site de origem, largura da tela | nome, e-mail, conta, cookies |
| nos jogos: `licao_inicio`, `licao_fim`, `desafio_ok`, `curso_fim`, `certificado` + id da missão | código digitado, respostas, erros |

O GoatCounter não grava IP nem User-Agent completo: guarda só na memória, por até 8 horas, um
código aleatório para não contar a mesma visita duas vezes, e grava totais por dia (navegador,
sistema, país, idioma, largura de tela).

Nada é contado com Do Not Track ou Global Privacy Control ligados, em localhost/`file:`, dentro de
iframe, em navegador automatizado (testes do CI) ou se a pessoa desligou na página de privacidade
(`localStorage['code-fauna-medicao'] = 'off'`, vale para todos os jogos porque a origem é a mesma).
Cada evento conta uma vez por carregamento de página.

## Como colocar numa página

```html
<script src="/code-fauna/js/medicao.js" defer></script>
```

antes de `</head>`. Na CSP da página:

- `script-src 'self'` (nunca `'none'`, nem nas páginas de aula);
- `https://*.goatcounter.com` em `connect-src` e `img-src`.

Se o HTML é gerado por um script (`ferramentas/gerar_*.py`), a mudança vai no gerador.

## Eventos nos jogos

Na função de métricas do jogo (a que já manda eventos ao Supabase e respeita o ajuste
"Métricas anônimas"), repasse os passos da jornada:

```js
if (['licao_inicio', 'licao_fim', 'desafio_ok'].includes(tipo) && window.CodeFaunaMedicao) {
  CodeFaunaMedicao.evento('<repo>', tipo, dados.licao);
}
```

`<repo>` é o nome do repositório (`coral-py`), igual ao caminho do jogo. Use só o id da missão.

## Trocar o código da conta

O endereço está numa linha só: `ENDERECO` em `js/medicao.js`. As CSPs usam `*.goatcounter.com`,
então trocar o código não exige mexer nos jogos.

## Privacidade

A página `/code-fauna/privacidade/` tem a seção "Contagem de visitas", a coluna na tabela
"O que cada jogo usa" e o botão para desligar a contagem no navegador. Atualize-a se mudar o que
é enviado.
