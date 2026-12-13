// Code Fauna · páginas de privacidade, termos e ementas dos jogos futuros.
// Mostra só o texto do idioma escolhido (sem JavaScript, os dois aparecem, um depois do outro).
// O idioma fica guardado no navegador com a mesma chave do resto do hub; #en no endereço abre em inglês.
(function () {
  var KEY = 'code-fauna-idioma';
  document.documentElement.classList.add('js');
  var titulos = { pt: document.body.getAttribute('data-titulo-pt'), en: document.body.getAttribute('data-titulo-en') };

  function setLang(l, guardar) {
    var lang = l === 'en' ? 'en' : 'pt';
    document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
    document.querySelectorAll('.l-main article[lang]').forEach(function (a) {
      a.hidden = (a.getAttribute('lang') === 'en') !== (lang === 'en');
    });
    document.querySelectorAll('[data-pt]').forEach(function (el) { el.textContent = el.getAttribute('data-' + lang); });
    document.querySelectorAll('[data-pt-aria]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute('data-' + lang + '-aria')); });
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.setLang === lang)); });
    if (titulos[lang]) document.title = titulos[lang];
    if (guardar) { try { localStorage.setItem(KEY, lang); } catch (e) {} }
  }

  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.setLang, true); });
  });
  var salvo = null; try { salvo = localStorage.getItem(KEY); } catch (e) {}
  var pedido = location.hash === '#en' ? 'en' : (location.hash === '#pt' ? 'pt' : null);
  setLang(pedido || salvo || ((navigator.language || 'pt').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en'), false);
})();

// Botão "Não contar minhas visitas neste navegador" (privacidade). Usa o js/medicao.js, que vale para todos os jogos.
(function () {
  var botoes = document.querySelectorAll('[data-medicao="alternar"]');
  if (!botoes.length) return;
  var textos = {
    pt: { desligar: 'Não contar minhas visitas neste navegador', ligar: 'Voltar a contar minhas visitas',
      ligada: 'Suas visitas estão sendo contadas, sem identificar você.', desligada: 'Suas visitas não estão sendo contadas neste navegador.',
      bloqueada: 'Seu navegador pede para não ser rastreado, então nada é contado.' },
    en: { desligar: 'Do not count my visits in this browser', ligar: 'Count my visits again',
      ligada: 'Your visits are being counted, without identifying you.', desligada: 'Your visits are not counted in this browser.',
      bloqueada: 'Your browser asks not to be tracked, so nothing is counted.' }
  };
  function atualizar() {
    var m = window.CodeFaunaMedicao;
    if (!m) return;
    var desligadaPorVoce = false;
    try { desligadaPorVoce = localStorage.getItem('code-fauna-medicao') === 'off'; } catch (e) {}
    document.querySelectorAll('[data-medicao="estado"]').forEach(function (el) {
      var t = textos[el.closest('article').getAttribute('lang') === 'en' ? 'en' : 'pt'];
      el.textContent = m.bloqueada() && !desligadaPorVoce ? t.bloqueada : (m.ligada() ? t.ligada : t.desligada);
    });
    botoes.forEach(function (b) {
      var t = textos[b.closest('article').getAttribute('lang') === 'en' ? 'en' : 'pt'];
      b.textContent = desligadaPorVoce ? t.ligar : t.desligar;
      b.hidden = m.bloqueada() && !desligadaPorVoce;
    });
  }
  botoes.forEach(function (b) { b.addEventListener('click', function () { window.CodeFaunaMedicao.alternar(); atualizar(); }); });
  if (window.CodeFaunaMedicao) atualizar();
  else window.addEventListener('load', atualizar);
})();
