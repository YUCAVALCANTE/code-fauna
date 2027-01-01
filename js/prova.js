// Code Fauna · prova curta do certificado (decisão 0056).
// Carregado por js/certificado.js só quando o banco pede a prova. O sorteio e a correção são do servidor: aqui não há gabarito.
// abrir(sb, jogo, { mascote, licoes, minimo, aberta, espera }) resolve, ao fechar, com { passou, texto }; texto: o que falta, se houver espera.
// minimo, aberta e espera vêm do banco, no detalhe de prova_pendente. licoes(), opcional, leva às lições do jogo.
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
      l.onload = ok; l.onerror = function () { estilo = null; l.remove(); ok(); }; document.head.append(l);
    }));
  }
  function duracao(seg) {
    var t = Math.max(1, Math.ceil(seg / 60)), hs = Math.floor(t / 60), m = t % 60, p = [];
    if (hs) p.push(hs + (hs === 1 ? L(' hora', ' hour') : L(' horas', ' hours')));
    if (m) p.push(m + (m === 1 ? L(' minuto', ' minute') : L(' minutos', ' minutes')));
    return p.join(L(' e ', ' and '));
  }
  // "hoje às 19:40" ou "amanhã às 19:40": a espera nunca passa de 24 horas.
  function quando(seg) {
    var d = new Date(Math.ceil((Date.now() + seg * 1000) / 60000) * 60000), hoje = d.toDateString() === new Date().toDateString();
    return (hoje ? L('hoje às ', 'today at ') : L('amanhã às ', 'tomorrow at ')) + d.toLocaleTimeString(en() ? 'en-GB' : 'pt-BR', { hour: '2-digit', minute: '2-digit' });
  }
  var SEM_ACESSO = /precisa_entrar|curso_|tempo_minimo|prova_nao_encontrada|JWT|permission denied/;
  var LIMITE = 20000; // sem resposta do servidor em 20 s, oferece tentar de novo; repetir é seguro nas duas funções

  async function abrir(sb, jogo, opcoes) {
    await carregarEstilo();
    var mascote = opcoes && opcoes.mascote, licoes = opcoes && opcoes.licoes, aberta = opcoes && opcoes.aberta, relogioEspera, minimo = opcoes && opcoes.minimo || 7, foco = document.activeElement, passou = false, falta = '', prova = null, guardou = true, resp = [], atual = 0, ocupado = false;
    var corpo = h('div', { class: 'cfp-corpo' });
    var d = h('dialog', { class: 'cfp', 'data-jogo': jogo, 'aria-labelledby': 'cfp-t' }, corpo);
    d.addEventListener('keydown', function (e) { e.stopPropagation(); if (e.key === 'Escape') { e.preventDefault(); if (!ocupado) d.close(); } });
    d.addEventListener('cancel', function (e) { e.preventDefault(); if (!ocupado) d.close(); }); // voltar do Android
    document.body.append(d); d.showModal();
    // Sinal de que há mais conteúdo atrás do rodapé preso.
    function medir() { d.classList.toggle('cfp-mais', d.scrollHeight - d.scrollTop - d.clientHeight > 12); }
    d.addEventListener('scroll', medir, { passive: true }); addEventListener('resize', medir);

    function bicho(estado) {
      if (!mascote) return null;
      var b = h('div', { class: 'cfp-bicho cfp-' + estado, 'aria-hidden': 'true' }); b.innerHTML = mascote(estado); return b;
    }
    function tela() {
      corpo.replaceChildren.apply(corpo, Array.prototype.slice.call(arguments).flat().filter(Boolean));
      d.scrollTop = 0; medir(); var t = corpo.querySelector('#cfp-t'); if (t) t.focus({ preventScroll: true });
    }
    function cabeca(estado, t) { return h('div', { class: 'cfp-cabeca' }, bicho(estado), titulo(t)); }
    function titulo(t, classe) { return h('h2', { id: 'cfp-t', tabindex: '-1', class: classe, 'aria-describedby': classe == null ? null : 'cfp-conta' }, t); }
    function botao(t, f, classe) { return h('button', { type: 'button', class: 'cfp-b ' + (classe || ''), onclick: f }, t); }
    function acoes() { return h.apply(null, ['div', { class: 'cfp-acoes' }].concat(Array.prototype.slice.call(arguments))); }
    async function chamar(nome, args) {
      ocupado = true;
      var r, relogio;
      try {
        r = await Promise.race([sb.rpc(nome, args), new Promise(function (_, falha) { relogio = setTimeout(falha, LIMITE, new Error('sem resposta')); })]);
      } catch (e) { r = { error: { message: 'rede' } }; }
      clearTimeout(relogio); ocupado = false; return r;
    }
    // As escolhas ficam no aparelho até a entrega: fechar a janela ou recarregar a página não perde nada.
    function chave() { return 'code-fauna:prova:' + prova.prova; }
    function guardar() { try { localStorage.setItem(chave(), JSON.stringify(resp)); guardou = true; } catch (e) { guardou = false; } }
    function esquecer() { try { localStorage.removeItem(chave()); } catch (e) {} }

    function inicio() {
      tela(cabeca('normal', L('Última etapa: a prova', 'Last step: the test')),
        aberta ? h('p', {}, L('A sua prova já está aberta. As respostas marcadas ficam guardadas no aparelho em que você começou.', 'Your test is already open. The answers you marked are saved on the device where you started.')) : h('p', {}, L('Você terminou o curso! Para o certificado sair, responda a 10 perguntas curtas sobre o que você aprendeu.', 'You finished the course! To get the certificate, answer 10 short questions about what you learned.')),
        h('ul', { class: 'cfp-regras' },
          h('li', {}, L('Com ' + minimo + ' acertos, o certificado é seu.', 'Get ' + minimo + ' right and the certificate is yours.')),
          h('li', {}, L('Sem pressa: a prova fica aberta por 24 horas. Dá para voltar e trocar respostas antes de entregar.', 'No rush: the test stays open for 24 hours. You can go back and change answers before handing it in.')),
          h('li', {}, L('Não passou? Uma hora depois você tenta de novo, com outras perguntas. Da segunda vez em diante, a espera é maior.', "Didn't pass? You can try again one hour later, with different questions. From the second time on, the wait is longer."))),
        acoes(botao(L('Agora não', 'Not now'), function () { d.close(); }, 'cfp-sec'), botao(aberta ? L('Continuar', 'Continue') : L('Começar', 'Start'), comecar)));
    }
    async function comecar() {
      tela(titulo(aberta ? L('Abrindo a sua prova…', 'Opening your test…') : L('Sorteando as perguntas…', 'Drawing your questions…')));
      var r = await chamar('comecar_prova', { p_jogo: jogo });
      if (r.error) {
        var ultima = null; try { ultima = JSON.parse(r.error.details); } catch (e) {}
        if (/prova_espera/.test(r.error.message) && ultima) espera(ultima);
        else if (SEM_ACESSO.test(r.error.message)) semProva();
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
    function assuntos(r) { return h('ul', { class: 'cfp-rever' }, r.rever.map(function (t) { return h('li', {}, tx(t)); })); }
    function dizerFalta(r) { falta = L('A próxima prova abre ', 'The next test opens ') + quando(r.espera_segundos) + '.'; }
    function rever() { return licoes ? botao(L('Rever as lições', 'Review the lessons'), function () { d.close(); licoes(); }) : null; }
    function espera(r) {
      clearTimeout(relogioEspera); relogioEspera = setTimeout(function () { falta = ''; aberta = false; inicio(); }, r.espera_segundos * 1000 + 1000); // deu a hora com a janela aberta
      dizerFalta(r);
      var resta = duracao(r.espera_segundos);
      tela(cabeca('normal', L('A próxima prova ainda não abriu', 'Your next test is not open yet')),
        h('p', {}, L((/^1 (hora|minuto)$/.test(resta) ? 'Falta ' : 'Faltam ') + resta + '. Volte ' + quando(r.espera_segundos) + ' ou depois.', resta + ' to go. Come back ' + quando(r.espera_segundos) + ' or later.')),
        h('p', {}, L('Na última você acertou ' + r.acertos + ' de ' + r.total + '. Vale rever:', 'Last time you got ' + r.acertos + ' out of ' + r.total + '. Worth reviewing:')), assuntos(r),
        acoes(botao(L('Entendi', 'Got it'), function () { d.close(); }, licoes ? 'cfp-sec' : ''), rever()));
    }
    function semProva() {
      tela(titulo(L('Não deu para abrir a prova', 'The test could not be opened')),
        h('p', {}, L('Recarregue a página, confira se você está na sua conta e tente de novo. O seu progresso continua salvo.', 'Reload the page, check that you are signed in and try again. Your progress is still saved.')),
        acoes(botao(L('Fechar', 'Close'), function () { d.close(); })));
    }
    function semRede(denovo) {
      tela(titulo(L('A conexão falhou', 'The connection failed')),
        h('p', {}, L('Não deu para falar com o servidor. Confira a internet e tente de novo.', 'Could not reach the server. Check your connection and try again.') + (prova && guardou ? L(' As suas respostas continuam guardadas neste aparelho.', ' Your answers are still saved on this device.') : '')),
        acoes(botao(L('Fechar', 'Close'), function () { d.close(); }, 'cfp-sec'), botao(L('Tentar de novo', 'Try again'), denovo)));
    }
    // Uma linha do código por bloco: no celular, a linha comprida quebra, e o número ao lado (no CSS) mostra onde cada uma começa.
    function linhas(codigo) {
      var l = codigo.split('\n');
      return l.map(function (x, i) {
        var s = h('span', {}, i < l.length - 1 ? x + '\n' : x), recuo = Math.min(x.search(/\S|$/) + 2, 6); // a continuação acompanha o recuo da linha, até onde cabe
        s.style.paddingLeft = 'calc(2.25em + ' + recuo + 'ch)'; s.style.textIndent = '-' + recuo + 'ch'; return s;
      });
    }
    function pergunta() {
      var q = prova.perguntas[atual], n = prova.perguntas.length, ultima = atual === n - 1;
      // Atalho para entregar, quando já não falta nenhuma resposta.
      var atalho = ultima ? null : botao(L('Revisar e entregar', 'Review and hand in'), revisar, 'cfp-sec');
      function completar() { if (atalho) atalho.hidden = resp.indexOf(null) !== -1; }
      completar();
      var avancar = botao(ultima ? L('Revisar', 'Review') : L('Próxima', 'Next'), function () { if (ultima) revisar(); else { atual++; pergunta(); } });
      tela(
        h('div', { class: 'cfp-topo' },
          h('span', { class: 'cfp-conta', id: 'cfp-conta' }, L('Pergunta ', 'Question ') + (atual + 1) + L(' de ', ' of ') + n),
          botao(L('Pausar', 'Pause'), function () { d.close(); }, 'cfp-sec cfp-mini')),
        h('div', { class: 'cfp-barra', 'aria-hidden': 'true' }, prova.perguntas.map(function (_, i) { return h('i', { class: (resp[i] != null ? 'feita' : '') + (i === atual ? ' atual' : '') }); })),
        titulo(tx(q.pergunta), tx(q.pergunta).length > 60 ? 'cfp-longo' : ''),
        q.codigo ? h('pre', { class: 'cfp-codigo', role: 'group', tabindex: '0', 'aria-label': L('Código', 'Code') }, linhas(q.codigo)) : null,
        h('div', { class: 'cfp-opcoes', role: 'radiogroup', 'aria-labelledby': 'cfp-t' }, q.opcoes.map(function (o, i) {
          return h('label', { class: 'cfp-op' },
            h('input', { type: 'radio', name: 'cfp-r', value: i, checked: resp[atual] === i, onchange: function () { resp[atual] = i; guardar(); corpo.querySelectorAll('.cfp-barra i')[atual].classList.add('feita'); completar(); medir(); } }),
            h('span', {}, tx(o)));
        })),
        atalho,
        acoes(atual ? botao(L('Voltar', 'Back'), function () { atual--; pergunta(); }, 'cfp-sec') : null, avancar));
    }
    function revisar() {
      var faltam = resp.filter(function (x) { return x == null; }).length, abriu = Date.now();
      tela(titulo(faltam ? L('Ainda faltam respostas', 'Some answers are missing') : L('Tudo pronto para entregar?', 'Ready to hand it in?')),
        h('p', {}, faltam ? L(faltam === 1 ? 'Falta 1 resposta. Toque no número marcado.' : 'Faltam ' + faltam + ' respostas. Toque nos números marcados.', faltam === 1 ? '1 answer is missing. Tap the marked number.' : faltam + ' answers are missing. Tap the marked numbers.')
          : L('Todas respondidas. Depois de entregar, não dá para mudar.', 'All answered. Once you hand it in, you cannot change it.')),
        h('div', { class: 'cfp-nums' }, resp.map(function (x, i) {
          return h('button', { type: 'button', class: 'cfp-num' + (x == null ? ' falta' : ''), 'aria-label': L('Pergunta ', 'Question ') + (i + 1) + (x == null ? L(', sem resposta', ', not answered') : L(', respondida', ', answered')), onclick: function () { atual = i; pergunta(); } }, String(i + 1));
        })),
        acoes(botao(L('Voltar', 'Back'), function () { pergunta(); }, 'cfp-sec'), faltam ? null : botao(L('Entregar', 'Hand in'), function () { if (Date.now() - abriu > 500) entregar(); }) /* o botão nasce onde estava Revisar: duplo clique não entrega */));
    }
    async function entregar() {
      tela(titulo(L('Corrigindo…', 'Marking…')));
      var r = await chamar('entregar_prova', { p_prova: prova.prova, p_respostas: resp });
      if (r.error) {
        if (/prova_vencida/.test(r.error.message)) {
          esquecer();
          tela(titulo(L('Esta prova venceu', 'This test has expired')), h('p', {}, L('Ela ficou aberta por mais de um dia. É só começar outra.', 'It stayed open for more than a day. Just start a new one.')),
            acoes(botao(L('Começar outra', 'Start a new one'), comecar)));
        } else if (SEM_ACESSO.test(r.error.message)) semProva();
        else semRede(entregar);
        return;
      }
      esquecer(); resultado(r.data);
    }
    function confete() {
      return h('div', { class: 'cfp-confete', 'aria-hidden': 'true' }, Array.from({ length: 28 }, function (_, i) {
        var c = h('i', { class: 'c' + i % 4 });
        c.style.left = (i * 37 % 100) + '%'; c.style.animationDelay = (i * 53 % 90) / 100 + 's'; return c;
      }));
    }
    function resultado(r) {
      if (r.aprovada) {
        passou = true;
        tela(confete(), cabeca('festa', r.acertos === r.total ? L('Nota máxima!', 'Perfect score!') : L('Você passou!', 'You passed!')), h('p', { class: 'cfp-nota' }, r.acertos + L(' de ', ' out of ') + r.total),
          h('p', {}, L('O certificado é seu, e foi você que conquistou.', 'The certificate is yours, and you earned it.')),
          acoes(botao(L('Emitir o certificado', 'Issue the certificate'), function () { d.close(); })));
        return;
      }
      dizerFalta(r);
      tela(cabeca('triste', L('Ainda não foi desta vez', 'Not quite yet')), h('p', { class: 'cfp-nota cfp-falta' }, r.acertos + L(' de ', ' out of ') + r.total),
        h('p', {}, L('Para passar, são precisos ' + r.minimo + ' acertos. Vale rever:', 'You need ' + r.minimo + ' to pass. Worth reviewing:')), assuntos(r),
        h('p', {}, L('A próxima prova abre ' + quando(r.espera_segundos) + ', com outras perguntas. As lições continuam abertas.', 'The next test opens ' + quando(r.espera_segundos) + ', with different questions. The lessons are still open.')),
        acoes(botao(L('Fechar', 'Close'), function () { d.close(); }, licoes ? 'cfp-sec' : ''), rever()));
    }

    if (opcoes && opcoes.espera) espera(opcoes.espera); else inicio();
    return new Promise(function (ok) {
      d.addEventListener('close', function () { clearTimeout(relogioEspera); removeEventListener('resize', medir); d.remove(); if (foco && foco.isConnected) foco.focus(); ok({ passou: passou, texto: falta }); });
    });
  }
  window.CodeFaunaProva = { abrir: abrir };
})();
