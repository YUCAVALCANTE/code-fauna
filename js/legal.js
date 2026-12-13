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
