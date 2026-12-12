// Validador público de certificados da Code Fauna.
// Chama a função validar_certificado do Supabase (só lê nome, curso e data de um código).
// A chave abaixo é a publicável, feita para ficar no navegador; quem protege os dados são
// as regras do banco (supabase/certificados.sql).
(function () {
  'use strict';
  var URL_SB = 'https://mssudkzjvzbbdnlwnxso.supabase.co';
  var CHAVE = 'sb_publishable_PSiSjHw3-xnuczAaKUvrOg_B0oe5wuR';
  var KEY = 'code-fauna-idioma';
  var lang = 'pt';
  var ultimo = null; // último resultado, para redesenhar ao trocar o idioma

  var T = {
    pt: {
      validando: 'Conferindo…', valido: 'Certificado válido', invalido: 'Código não encontrado',
      invalidoTxt: 'Nenhum certificado da Code Fauna tem esse código. Confira se foi digitado igual ao impresso.',
      erro: 'Não deu para conferir agora', erroTxt: 'Verifique a conexão e tente de novo em instantes.',
      certifica: 'A Code Fauna certifica que', concluiu: 'concluiu o curso', em: 'Emitido em', codigo: 'Código', carga: 'Carga horária', horas: function (n) { return n + (n === 1 ? ' hora' : ' horas'); }
    },
    en: {
      validando: 'Checking…', valido: 'Valid certificate', invalido: 'Code not found',
      invalidoTxt: 'No Code Fauna certificate has this code. Check that it was typed exactly as printed.',
      erro: 'Could not check right now', erroTxt: 'Check your connection and try again in a moment.',
      certifica: 'Code Fauna certifies that', concluiu: 'has completed the course', em: 'Issued on', codigo: 'Code', carga: 'Workload', horas: function (n) { return n + (n === 1 ? ' hour' : ' hours'); }
    }
  };

  var form = document.getElementById('form');
  var campo = document.getElementById('c');
  var caixa = document.getElementById('resultado');

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function normal(c) { return String(c || '').toUpperCase().replace(/[^0-9A-Z]/g, ''); }
  function bonito(c) {
    var k = normal(c);
    var m = k.match(/^CF([A-Z]{2,4})([0-9A-Z]{4})([0-9A-Z]{4})$/);
    return m ? 'CF-' + m[1] + '-' + m[2] + '-' + m[3] : String(c || '').trim().toUpperCase();
  }

  function desenhar() {
    if (!ultimo) { caixa.hidden = true; return; }
    var t = T[lang];
    caixa.hidden = false;
    caixa.className = 'v-resultado ' + ultimo.tipo;
    if (ultimo.tipo === 'carregando') { caixa.innerHTML = '<p class="v-st">' + t.validando + '</p>'; return; }
    if (ultimo.tipo === 'erro') { caixa.innerHTML = '<p class="v-st">' + t.erro + '</p><p>' + t.erroTxt + '</p>'; return; }
    if (ultimo.tipo === 'invalido') { caixa.innerHTML = '<p class="v-st">✕ ' + t.invalido + '</p><p>' + t.invalidoTxt + '</p><p class="v-cod">' + esc(ultimo.codigo) + '</p>'; return; }
    var d = ultimo.dados;
    var carga = window.CodeFaunaCertificado ? window.CodeFaunaCertificado.cargaHoraria(d.jogo) : null;
    var data = new Date(d.emitido_em).toLocaleDateString(lang === 'en' ? 'en-US' : 'pt-BR', { day: 'numeric', month: 'long', year: 'numeric' });
    caixa.innerHTML = '<p class="v-st">✓ ' + t.valido + '</p>' +
      '<p class="v-cert">' + t.certifica + '</p>' +
      '<p class="v-nome">' + esc(d.nome) + '</p>' +
      '<p class="v-cert">' + t.concluiu + '</p>' +
      '<p class="v-curso">' + esc(lang === 'en' ? d.curso_en : d.curso_pt) + '</p>' +
      '<dl class="v-meta">' + (carga ? '<div><dt>' + t.carga + '</dt><dd>' + esc(t.horas(carga)) + '</dd></div>' : '') +
      '<div><dt>' + t.em + '</dt><dd>' + esc(data) + '</dd></div>' +
      '<div><dt>' + t.codigo + '</dt><dd class="v-cod">' + esc(d.codigo) + '</dd></div></dl>';
  }

  function validar(codigo) {
    var k = normal(codigo);
    if (!k) return;
    ultimo = { tipo: 'carregando' }; desenhar();
    fetch(URL_SB + '/rest/v1/rpc/validar_certificado', {
      method: 'POST',
      headers: { apikey: CHAVE, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_codigo: k }),
      credentials: 'omit'
    }).then(function (r) {
      if (!r.ok) throw new Error('http ' + r.status);
      return r.json();
    }).then(function (j) {
      ultimo = j && j.valido ? { tipo: 'valido', dados: j } : { tipo: 'invalido', codigo: bonito(codigo) };
      desenhar();
    }).catch(function () { ultimo = { tipo: 'erro' }; desenhar(); });
  }

  function setLang(l) {
    lang = l === 'en' ? 'en' : 'pt';
    document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
    document.querySelectorAll('[data-pt]').forEach(function (el) { el.textContent = el.getAttribute('data-' + lang); });
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.setLang === lang)); });
    document.title = lang === 'en' ? 'Validate certificate · Code Fauna' : 'Validar certificado · Code Fauna';
    try { localStorage.setItem(KEY, lang); } catch (e) {}
    desenhar();
  }

  document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.setLang); }); });
  var salvo = null; try { salvo = localStorage.getItem(KEY); } catch (e) {}
  setLang(salvo || ((navigator.language || 'pt').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en'));

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var c = bonito(campo.value);
    campo.value = c;
    history.replaceState(null, '', '?c=' + encodeURIComponent(c));
    validar(c);
  });

  var inicial = new URLSearchParams(location.search).get('c');
  if (inicial) { campo.value = bonito(inicial); validar(inicial); }
})();
