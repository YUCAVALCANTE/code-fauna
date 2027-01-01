// Code Fauna · prova curta do certificado (decisão 0056).
// Carregado por js/certificado.js só quando o banco pede a prova. O sorteio e a correção são do servidor: aqui não há gabarito.
// abrir(sb, jogo, { mascote }) resolve com true quando a pessoa passa e com false quando fecha sem passar.
// mascote(estado), opcional: HTML do bicho do jogo para 'normal', 'festa' e 'triste'. Vem do código do jogo, nunca de dados.
(function () {
  'use strict';
  var base = new URL('..', document.currentScript.src);
  function en() { return /^en/i.test(document.documentElement.lang || ''); }
  function L(pt, ingles) { return en() ? ingles : pt; }
  function tx(o) { return en() ? o.en : o.pt; }
  function h(tag, attrs) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      var v = attrs[k];
      if (v == null || v === false) return;
      if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    });
    Array.prototype.slice.call(arguments, 2).flat().forEach(function (f) { if (f != null) e.append(f); });
    return e;
  }
  var estilo = null;
  function carregarEstilo() {
    return (estilo = estilo || new Promise(function (ok) {
      var l = h('link', { rel: 'stylesheet', href: new URL('css/prova.css', base).href });
      l.onload = l.onerror = ok; document.head.append(l);
    }));
  }
  function minutos(seg) { var m = Math.max(1, Math.ceil(seg / 60)); return m + (m === 1 ? L(' minuto', ' minute') : L(' minutos', ' minutes')); }
  function hora(seg) { return new Date(Math.ceil((Date.now() + seg * 1000) / 60000) * 60000).toLocaleTimeString(en() ? 'en-GB' : 'pt-BR', { hour: '2-digit', minute: '2-digit' }); }

  async function abrir(sb, jogo, opcoes) {
    await carregarEstilo();
    var mascote = opcoes && opcoes.mascote, foco = document.activeElement, passou = false, prova = null, resp = [], atual = 0, ocupado = false;
    var corpo = h('div', { class: 'cfp-corpo' });
    var d = h('dialog', { class: 'cfp', 'data-jogo': jogo, 'aria-labelledby': 'cfp-t' }, corpo);
    d.addEventListener('keydown', function (e) { e.stopPropagation(); if (e.key === 'Escape') { e.preventDefault(); if (!ocupado) d.close(); } });
    d.addEventListener('cancel', function (e) { e.preventDefault(); });
    document.body.append(d); d.showModal();

    function bicho(estado) {
      if (!mascote) return null;
      var b = h('div', { class: 'cfp-bicho cfp-' + estado, 'aria-hidden': 'true' }); b.innerHTML = mascote(estado); return b;
    }
    function tela() {
      corpo.replaceChildren.apply(corpo, Array.prototype.slice.call(arguments).flat().filter(Boolean));
      d.scrollTop = 0; var t = corpo.querySelector('#cfp-t'); if (t) t.focus({ preventScroll: true });
    }
    function cabeca(estado, t) { return h('div', { class: 'cfp-cabeca' }, bicho(estado), titulo(t)); }
    function titulo(t) { return h('h2', { id: 'cfp-t', tabindex: '-1' }, t); }
    function botao(t, f, classe) { return h('button', { type: 'button', class: 'cfp-b ' + (classe || ''), onclick: f }, t); }
    function acoes() { return h.apply(null, ['div', { class: 'cfp-acoes' }].concat(Array.prototype.slice.call(arguments))); }
    async function chamar(nome, args) {
      ocupado = true;
      try { var r = await sb.rpc(nome, args); } catch (e) { r = { error: { message: 'rede' } }; }
      ocupado = false; return r;
    }
    // As escolhas ficam no aparelho até a entrega: fechar a janela ou recarregar a página não perde nada.
    function chave() { return 'code-fauna:prova:' + prova.prova; }
    function guardar() { try { localStorage.setItem(chave(), JSON.stringify(resp)); } catch (e) {} }
    function esquecer() { try { localStorage.removeItem(chave()); } catch (e) {} }

    function inicio() {
      tela(cabeca('normal', L('Última etapa: a prova', 'Last step: the test')),
        h('p', {}, L('Você terminou o curso! Para o certificado sair, responda a 10 perguntas curtas sobre o que você aprendeu.', 'You finished the course! To get the certificate, answer 10 short questions about what you learned.')),
        h('ul', { class: 'cfp-regras' },
          h('li', {}, L('Acertando 7, o certificado é seu.', 'Get 7 right and the certificate is yours.')),
          h('li', {}, L('Sem cronômetro. Dá para voltar e trocar respostas antes de entregar.', 'No timer. You can go back and change answers before handing it in.')),
          h('li', {}, L('Não passou? Em uma hora você tenta de novo, com outras perguntas.', 'Did not pass? You can try again in one hour, with different questions.'))),
        acoes(botao(L('Agora não', 'Not now'), function () { d.close(); }, 'cfp-sec'), botao(L('Começar', 'Start'), comecar)));
    }
    async function comecar() {
      tela(titulo(L('Sorteando as perguntas…', 'Drawing your questions…')));
      var r = await chamar('comecar_prova', { p_jogo: jogo });
      if (r.error) {
        if (/prova_espera/.test(r.error.message)) { var s = 3600; try { s = JSON.parse(r.error.details).falta_segundos; } catch (e) {} espera(s); }
        else semRede(comecar);
        return;
      }
      if (r.data.aprovada) { passou = true; d.close(); return; }
      prova = r.data; resp = prova.perguntas.map(function () { return null; });
      try {
        var g = JSON.parse(localStorage.getItem(chave()));
        if (Array.isArray(g) && g.length === resp.length) resp = g.map(function (x) { return Number.isInteger(x) && x >= 0 && x < 4 ? x : null; });
      } catch (e) {}
      atual = Math.max(0, resp.indexOf(null)); pergunta();
    }
    function espera(seg) {
      tela(cabeca('normal', L('A próxima prova abre logo', 'Your next test opens soon')),
        h('p', {}, L('Faltam ' + minutos(seg) + '. Volte a partir das ' + hora(seg) + '. Aproveite para rever os assuntos em que você errou.', minutos(seg) + ' to go. Come back from ' + hora(seg) + '. Use the time to review the topics you missed.')),
        acoes(botao(L('Entendi', 'Got it'), function () { d.close(); })));
    }
    function semRede(denovo) {
      tela(titulo(L('A conexão falhou', 'The connection failed')),
        h('p', {}, L('Não deu para falar com o servidor. As suas respostas continuam guardadas neste aparelho.', 'Could not reach the server. Your answers are still saved on this device.')),
        acoes(botao(L('Fechar', 'Close'), function () { d.close(); }, 'cfp-sec'), botao(L('Tentar de novo', 'Try again'), denovo)));
    }
    function pergunta() {
      var q = prova.perguntas[atual], n = prova.perguntas.length, ultima = atual === n - 1;
      // Atalho para entregar, quando já não falta nenhuma resposta.
      var atalho = ultima ? null : botao(L('Revisar e entregar', 'Review and hand in'), revisar, 'cfp-sec');
      function completar() { if (atalho) atalho.hidden = resp.indexOf(null) !== -1; }
      completar();
      var avancar = botao(ultima ? L('Revisar e entregar', 'Review and hand in') : L('Próxima', 'Next'), function () { if (ultima) revisar(); else { atual++; pergunta(); } });
      tela(
        h('div', { class: 'cfp-topo' },
          h('span', { class: 'cfp-conta' }, L('Pergunta ', 'Question ') + (atual + 1) + L(' de ', ' of ') + n),
          botao(L('Sair', 'Leave'), function () { d.close(); }, 'cfp-sec cfp-mini')),
        h('div', { class: 'cfp-barra', 'aria-hidden': 'true' }, prova.perguntas.map(function (_, i) { return h('i', { class: (resp[i] != null ? 'feita' : '') + (i === atual ? ' atual' : '') }); })),
        titulo(tx(q.pergunta)),
        q.codigo ? h('pre', { class: 'cfp-codigo', tabindex: '0', 'aria-label': L('Código', 'Code') }, q.codigo) : null,
        h('div', { class: 'cfp-opcoes', role: 'radiogroup', 'aria-labelledby': 'cfp-t' }, q.opcoes.map(function (o, i) {
          return h('label', { class: 'cfp-op' },
            h('input', { type: 'radio', name: 'cfp-r', value: i, checked: resp[atual] === i, onchange: function () { resp[atual] = i; guardar(); corpo.querySelectorAll('.cfp-barra i')[atual].classList.add('feita'); completar(); } }),
            h('span', {}, tx(o)));
        })),
        acoes(atual ? botao(L('Voltar', 'Back'), function () { atual--; pergunta(); }, 'cfp-sec') : null, avancar, atalho));
    }
    function revisar() {
      var faltam = resp.filter(function (x) { return x == null; }).length;
      tela(titulo(L('Tudo pronto para entregar?', 'Ready to hand it in?')),
        h('p', {}, faltam ? L(faltam === 1 ? 'Falta 1 resposta. Toque no número marcado.' : 'Faltam ' + faltam + ' respostas. Toque nos números marcados.', faltam === 1 ? '1 answer is missing. Tap the marked number.' : faltam + ' answers are missing. Tap the marked numbers.')
          : L('Todas respondidas. Depois de entregar, não dá para mudar.', 'All answered. Once you hand it in, you cannot change it.')),
        h('div', { class: 'cfp-nums' }, resp.map(function (x, i) {
          return h('button', { type: 'button', class: 'cfp-num' + (x == null ? ' falta' : ''), 'aria-label': L('Pergunta ', 'Question ') + (i + 1) + (x == null ? L(', sem resposta', ', not answered') : L(', respondida', ', answered')), onclick: function () { atual = i; pergunta(); } }, String(i + 1));
        })),
        acoes(botao(L('Voltar', 'Back'), function () { pergunta(); }, 'cfp-sec'), faltam ? null : botao(L('Entregar', 'Hand in'), entregar)));
    }
    async function entregar() {
      tela(titulo(L('Corrigindo…', 'Marking…')));
      var r = await chamar('entregar_prova', { p_prova: prova.prova, p_respostas: resp });
      if (r.error) {
        if (/prova_vencida|prova_nao_encontrada/.test(r.error.message)) {
          esquecer();
          tela(titulo(L('Esta prova venceu', 'This test has expired')), h('p', {}, L('Ela ficou aberta por mais de um dia. É só começar outra.', 'It stayed open for more than a day. Just start a new one.')),
            acoes(botao(L('Começar outra', 'Start a new one'), comecar)));
        } else semRede(entregar);
        return;
      }
      esquecer(); resultado(r.data);
    }
    function resultado(r) {
      if (r.aprovada) {
        passou = true;
        tela(cabeca('festa', L('Você passou!', 'You passed!')), h('p', { class: 'cfp-nota' }, r.acertos + L(' de ', ' out of ') + r.total),
          h('p', {}, L('O certificado é seu, e foi você que conquistou.', 'The certificate is yours, and you earned it.')),
          acoes(botao(L('Emitir o certificado', 'Issue the certificate'), function () { d.close(); })));
        return;
      }
      tela(cabeca('triste', L('Ainda não foi desta vez', 'Not this time')), h('p', { class: 'cfp-nota cfp-falta' }, r.acertos + L(' de ', ' out of ') + r.total),
        h('p', {}, L('Para passar são ' + r.minimo + '. Vale rever:', 'You need ' + r.minimo + ' to pass. Worth reviewing:')),
        h('ul', { class: 'cfp-rever' }, r.rever.map(function (t) { return h('li', {}, tx(t)); })),
        h('p', {}, L('A próxima prova abre às ' + hora(r.espera_segundos) + ', com outras perguntas. As lições continuam abertas.', 'The next test opens at ' + hora(r.espera_segundos) + ', with different questions. The lessons are still open.')),
        acoes(botao(L('Rever as lições', 'Review the lessons'), function () { d.close(); })));
    }

    inicio();
    return new Promise(function (ok) {
      d.addEventListener('close', function () { d.remove(); if (foco && foco.isConnected) foco.focus(); ok(passou); });
    });
  }
  window.CodeFaunaProva = { abrir: abrir };
})();
