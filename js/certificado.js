// Code Fauna · ajudante de certificados para os jogos.
// Cada jogo carrega este arquivo (e js/vendor/qrcode.js) direto do hub, na mesma origem:
//   <script src="/code-fauna/js/vendor/qrcode.js"></script>
//   <script src="/code-fauna/js/certificado.js"></script>
// e usa o próprio cliente Supabase já logado (o mesmo da conta Code Fauna).
// Guia completo: docs/certificados.md.
(function () {
  'use strict';
  var VALIDAR = 'https://yucavalcante.com/code-fauna/validar/';

  // Carga horária de cada curso, em horas (número fixo por curso; não fica no banco).
  // Estimada pelo conteúdo de cada jogo e arredondada para a hora mais próxima (docs/certificados.md).
  // Quando o conteúdo de um curso crescer, atualize aqui na mesma entrega.
  var CARGA = { py: 12, web: 21, lab: 3, rs: 10, ux: 3, sql: 8, math: 12, stat: 12, sys: 18, alg: 16, money: 16, fin: 15, sheet: 16, bi: 10, sh: 10, flow: 5, sec: 7, net: 8, cicd: 10, chain: 6, gov: 8, geo: 11, cloud: 9, ino: 10, ml: 14, dl: 7, bot: 14, ts: 13, hub: 12, arch: 13, app: 22, test: 9, api: 20, mlops: 15, digital: 12, product: 16, ai: 16, ops: 18, price: 15, dev: 14, grid: 16, vec: 16, viz: 14, invest: 16, risk: 14, bio: 16, q: 16, r: 16, nlp: 16, rec: 16, nosql: 16, cast: 16, rl: 16, copy: 14, a11y: 16, auto: 14 };
  function cargaHoraria(jogo) { return CARGA[jogo] || null; }

  function urlValidacao(codigo) { return VALIDAR + '?c=' + encodeURIComponent(codigo); }

  // ---------- tempo mínimo (decisão 0055) ----------
  function emIngles() { return /^en/i.test(document.documentElement.lang || ''); }
  function duracao(min, en) {
    var h = Math.floor(min / 60), m = min % 60, p = [];
    if (h) p.push(h + (en ? (h === 1 ? ' hour' : ' hours') : (h === 1 ? ' hora' : ' horas')));
    if (m || !h) p.push(m + (en ? (m === 1 ? ' minute' : ' minutes') : (m === 1 ? ' minuto' : ' minutos')));
    return p.join(en ? ' and ' : ' e ');
  }
  function textoEspera(minutos, falta) {
    var en = emIngles();
    if (!minutos || !falta) return en ? 'You finished the course, but the minimum time for the certificate has not passed yet. Your progress is saved. Try again later.'
      : 'Você concluiu o curso, mas o tempo mínimo para o certificado ainda não passou. O seu progresso está salvo. Tente de novo mais tarde.';
    var quando = new Date(Math.ceil((Date.now() + falta * 1000) / 60000) * 60000), lugar = en ? 'en-GB' : 'pt-BR';
    var hora = quando.toLocaleTimeString(lugar, { hour: '2-digit', minute: '2-digit' });
    var hoje = quando.toDateString() === new Date().toDateString();
    var dia = quando.toLocaleDateString(lugar, { day: 'numeric', month: 'long' });
    var resta = Math.ceil(falta / 60);
    return en
      ? 'You finished the course. This certificate needs at least ' + duracao(minutos, en) + ' between the first time your account saved this game and the moment it is issued. Time left: ' + duracao(resta, en) + '. Come back ' + (hoje ? 'today' : 'on ' + dia) + ' from ' + hora + '. Your progress is saved, and you do not need to keep the game open.'
      : 'Você concluiu o curso. Este certificado pede pelo menos ' + duracao(minutos, en) + ' entre a primeira vez que a sua conta salvou este jogo e a emissão. Tempo que falta: ' + duracao(resta, en) + '. Volte ' + (hoje ? 'hoje' : 'em ' + dia) + ' a partir das ' + hora + '. O seu progresso está salvo, e não é preciso deixar o jogo aberto.';
  }
  // Estilo por propriedade (não por atributo nem <style>), para funcionar com a CSP de todos os jogos.
  // Resolve quando a pessoa fecha a janela: só então o jogo redesenha a tela dele.
  function mostrarAviso(titulo, texto) { return new Promise(function (fim) {
    if (typeof HTMLDialogElement !== 'function' || document.getElementById('cf-espera')) return fim();
    var en = emIngles();
    var d = document.createElement('dialog'), t = document.createElement('h2'), p = document.createElement('p'), b = document.createElement('button');
    d.id = 'cf-espera'; t.id = 'cf-espera-t'; p.id = 'cf-espera-x'; b.type = 'button';
    d.setAttribute('aria-labelledby', t.id); d.setAttribute('aria-describedby', p.id);
    t.textContent = titulo;
    p.textContent = texto; b.textContent = en ? 'Got it' : 'Entendi';
    Object.assign(d.style, { boxSizing: 'border-box', width: 'min(30rem, calc(100vw - 2rem))', maxHeight: 'calc(100vh - 2rem)', overflow: 'auto', margin: 'auto', padding: '1.5rem', border: '2px solid #1f3a34', borderRadius: '12px', background: '#fffdf7', color: '#1c2a27', font: '400 1.0625rem/1.55 system-ui, sans-serif', textAlign: 'left' });
    Object.assign(t.style, { margin: '0 0 .75rem', font: '700 1.3rem/1.3 system-ui, sans-serif', color: '#1c2a27' });
    Object.assign(p.style, { margin: '0 0 1.25rem', font: 'inherit', color: '#1c2a27', overflowWrap: 'anywhere' });
    Object.assign(b.style, { minHeight: '44px', padding: '.6rem 1.4rem', border: '0', borderRadius: '8px', background: '#1f5c4d', color: '#fff', font: '600 1rem/1.2 system-ui, sans-serif', cursor: 'pointer' });
    b.addEventListener('click', function () { d.close(); });
    // Alguns jogos tratam o teclado no documento inteiro: aqui dentro, as teclas são só desta janela.
    d.addEventListener('keydown', function (e) { e.stopPropagation(); if (e.key === 'Escape') { e.preventDefault(); d.close(); } });
    d.addEventListener('close', function () { d.remove(); fim(); });
    d.append(t, p, b); document.body.append(d); d.showModal(); b.focus();
  }); }

  // Emite (ou recupera) o certificado da conta logada para o jogo.
  // Resolve com { codigo, nome, jogo, curso_pt, curso_en, emitido_em, url, nome_mantido }. Desenhe sempre o nome que voltou,
  // não o digitado: com nome_mantido, a correção já não valia, e este ajudante mostra o porquê.
  // Rejeita com um Error cujo .motivo é: precisa_entrar | curso_incompleto | nome_invalido |
  // curso_sem_certificado | tempo_minimo | prova_pendente | rede. Em curso_incompleto, .feitos e .minimo dizem quanto falta.
  // Em tempo_minimo, .minutos é o mínimo do curso, .falta são os segundos que faltam e .texto é a explicação pronta;
  // este ajudante já a mostra numa janela, igual em todos os jogos.
  // Se o curso tiver prova (decisão 0056) e a pessoa ainda não passou, a prova abre aqui; passando, a emissão segue sozinha.
  // Fechar a prova sem passar rejeita com .motivo prova_pendente e .texto. opcoes.mascote(estado) põe o bicho do jogo na prova;
  // opcoes.licoes(), opcional, leva às lições quando a pessoa não passa.
  // Dois pedidos ao mesmo tempo (Enter duas vezes, duplo clique) viram um só.
  // Os jogos desligam ou redesenham o botão enquanto emitem, e o foco do teclado se perde: no fim, ele volta para onde estava
  // ou, se o botão sumiu, para o primeiro botão da janela aberta.
  var ultimoFoco = null, emAndamento = {};
  document.addEventListener('focusin', function (e) { if (!e.target.closest('#cf-espera, .cfp')) ultimoFoco = e.target; });
  function devolverFoco() {
    setTimeout(function () {
      if (document.activeElement && document.activeElement !== document.body) return;
      var alvo = ultimoFoco && ultimoFoco.isConnected && !ultimoFoco.disabled ? ultimoFoco : document.querySelector('[role=dialog] button:not(:disabled), dialog[open] button:not(:disabled)');
      if (alvo) alvo.focus();
    }, 50);
  }
  function emitir(sb, jogo, nome, opcoes) {
    return emAndamento[jogo] = emAndamento[jogo] || emitirUm(sb, jogo, nome, opcoes).finally(function () { delete emAndamento[jogo]; devolverFoco(); });
  }
  async function emitirUm(sb, jogo, nome, opcoes) {
    try { return await pedir(sb, jogo, nome); }
    catch (e) {
      if (e.motivo !== 'prova_pendente') throw e;
      try { await carregarProva(); } catch (x) { throw Object.assign(new Error('rede'), { motivo: 'rede' }); }
      var fim = await window.CodeFaunaProva.abrir(sb, jogo, Object.assign({}, opcoes, e.estado));
      if (fim.passou) return pedir(sb, jogo, nome);
      e.texto = fim.texto || (emIngles() ? 'To get the certificate, you still need to pass the test. Press the button again whenever you are ready.' : 'Para o certificado sair, falta passar na prova. Aperte o botão de novo quando quiser.');
      throw e;
    }
  }
  var MINHA_URL = document.currentScript && document.currentScript.src, prova = null;
  function carregarProva() {
    if (window.CodeFaunaProva) return Promise.resolve();
    return (prova = prova || new Promise(function (ok, falha) {
      var s = document.createElement('script');
      s.src = new URL('prova.js', MINHA_URL).href; s.onload = ok;
      s.onerror = function () { prova = null; s.remove(); falha(new Error('prova.js')); };
      document.head.append(s);
    }));
  }
  async function pedir(sb, jogo, nome) {
    if (!sb) throw Object.assign(new Error('sem cliente Supabase'), { motivo: 'precisa_entrar' });
    // Sem resposta em 20 s, conta como falha de rede. Repetir é seguro: o banco devolve sempre o mesmo certificado.
    var r, relogio;
    try {
      r = await Promise.race([sb.rpc('emitir_certificado', { p_jogo: jogo, p_nome: nome }), new Promise(function (_, falha) { relogio = setTimeout(falha, 20000, new Error('sem resposta')); })]);
    } catch (e) { throw Object.assign(new Error('rede'), { motivo: 'rede' }); }
    finally { clearTimeout(relogio); }
    if (r.error) {
      var msg = String(r.error.message || '');
      var motivo = ['precisa_entrar', 'curso_incompleto', 'nome_invalido', 'curso_sem_certificado', 'tempo_minimo', 'prova_pendente'].find(function (m) { return msg.indexOf(m) !== -1; }) || 'rede';
      var err = Object.assign(new Error(msg), { motivo: motivo });
      if (motivo === 'curso_incompleto') {
        try { var d = JSON.parse(r.error.details); err.feitos = d.feitos; err.minimo = d.minimo; } catch (e) {}
      }
      if (motivo === 'prova_pendente') { try { err.estado = JSON.parse(r.error.details); } catch (e) {} }
      if (motivo === 'tempo_minimo') {
        try { var q = JSON.parse(r.error.details); err.minutos = q.minutos; err.falta = q.falta_segundos; } catch (e) {}
        err.texto = textoEspera(err.minutos, err.falta);
        await mostrarAviso(emIngles() ? 'Your certificate is almost ready' : 'Falta pouco para o certificado', err.texto);
      }
      throw err;
    }
    // O nome pode ser corrigido 2 vezes, até 7 dias depois da emissão. Passou disso, o banco mantém o nome e avisa.
    if (r.data && r.data.nome_mantido) await mostrarAviso(emIngles() ? 'The name stayed the same' : 'O nome continua o mesmo', emIngles()
      ? 'The name on a certificate can be corrected twice, up to 7 days after it is issued. This one stays as: ' + r.data.nome + '. If it is wrong, write to contato@yucavalcante.com.'
      : 'O nome do certificado pode ser corrigido 2 vezes, até 7 dias depois da emissão. Este continua como: ' + r.data.nome + '. Se estiver errado, escreva para contato@yucavalcante.com.');
    return r.data;
  }

  // O curso pede prova no primeiro certificado? Para o jogo avisar antes do clique. Na dúvida, responde que não.
  async function temProva(sb, jogo) {
    try { var r = await sb.from('certificado_cursos').select('prova_minimo').eq('jogo', jogo).maybeSingle(); return !!(r.data && r.data.prova_minimo > 0); }
    catch (e) { return false; }
  }

  // Certificados da própria conta (para uma tela "meus certificados").
  async function meus(sb) {
    var r = await sb.from('certificados').select('codigo, jogo, nome, emitido_em').order('emitido_em');
    if (r.error) throw r.error;
    return r.data || [];
  }

  // QR code em SVG (texto pronto para innerHTML) apontando para o validador.
  function qrSvg(codigo, opcoes) {
    if (typeof window.qrcode !== 'function') return '';
    var o = opcoes || {};
    var q = window.qrcode(0, 'M');
    q.addData(urlValidacao(codigo));
    q.make();
    var cel = o.celula || 4;
    var svg = q.createSvgTag({ cellSize: cel, margin: o.margem == null ? cel * 2 : o.margem, scalable: true,
      alt: { text: o.alt || 'QR code para validar o certificado ' + codigo } });
    return svg;
  }

  window.CodeFaunaCertificado = { cargaHoraria: cargaHoraria, CARGA: CARGA, emitir: emitir, temProva: temProva, meus: meus, qrSvg: qrSvg, urlValidacao: urlValidacao, VALIDAR: VALIDAR };
})();
