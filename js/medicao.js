// Code Fauna · contagem anônima de visitas, comum ao site, ao hub e a todos os jogos.
//
// Usa o GoatCounter (goatcounter.com), serviço aberto e sem cookies. O que sai daqui:
//   - o caminho da página (sem o "?..." do endereço), o título, o site de onde a pessoa veio e a largura da tela;
//   - nos jogos, eventos de jornada: "começou a lição", "terminou a lição", "concluiu o desafio".
// Nada de nome, e-mail, conta, código digitado ou respostas. O GoatCounter não guarda o IP:
// usa um hash temporário só para não contar duas vezes a mesma visita.
//
// Não conta nada quando:
//   - o navegador pede para não ser rastreado (Do Not Track ou Global Privacy Control);
//   - a pessoa desligou a contagem na página de privacidade (localStorage 'code-fauna-medicao' = 'off');
//   - a página roda no próprio computador (localhost, file:) ou dentro de um iframe;
//   - o navegador é automatizado (testes, robôs).
//
// Uso numa página:   <script src="/code-fauna/js/medicao.js" defer></script>
// Evento num jogo:   window.CodeFaunaMedicao && CodeFaunaMedicao.evento('coral-py', 'licao_fim', 'm03')
// Painel (só o dono da conta): https://codefaunagames.goatcounter.com
// Guia: docs/medicao.md
(function () {
  'use strict';
  if (window.CodeFaunaMedicao) return;

  var ENDERECO = 'https://codefaunagames.goatcounter.com/count';
  var CHAVE_OPCAO = 'code-fauna-medicao';
  var EVENTOS = ['licao_inicio', 'licao_fim', 'desafio_ok', 'curso_fim', 'certificado'];
  var enviados = {};

  function lerOpcao() {
    try { return localStorage.getItem(CHAVE_OPCAO); } catch (e) { return null; }
  }

  function bloqueada() {
    var n = navigator, h = location.hostname;
    if (n.doNotTrack === '1' || window.doNotTrack === '1' || n.msDoNotTrack === '1') return true;
    if (n.globalPrivacyControl === true) return true;
    if (n.webdriver || window.callPhantom || window._phantom) return true;
    if (location.protocol === 'file:' || h === '' || h === 'localhost' || /^(127\.|10\.|192\.168\.|\[::1\])/.test(h)) return true;
    try { if (window.top !== window.self) return true; } catch (e) { return true; }
    return false;
  }

  function ligada() { return !bloqueada() && lerOpcao() !== 'off'; }

  function enviar(dados) {
    if (!ligada()) return false;
    var p = [];
    dados.s = window.screen ? window.screen.width : '';
    dados.rnd = Math.random().toString(36).slice(2, 7);
    for (var k in dados) {
      if (dados[k] !== '' && dados[k] != null && dados[k] !== false) p.push(encodeURIComponent(k) + '=' + encodeURIComponent(dados[k]));
    }
    var url = ENDERECO + '?' + p.join('&');
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(url)) return true;
    } catch (e) { /* segue para a imagem */ }
    var img = new Image(1, 1);
    img.alt = '';
    img.src = url;
    return true;
  }

  // Uma visita por carregamento de página. O caminho não leva o "?..." (ex.: códigos de certificado).
  function visita() {
    return enviar({ p: location.pathname || '/', t: document.title, r: document.referrer });
  }

  // jogo = nome do repositório (coral-py, silk-web...); nome = um de EVENTOS; detalhe = id da lição/missão.
  // Cada evento é contado uma vez por carregamento de página, para repetir a lição não inflar o total.
  function evento(jogo, nome, detalhe) {
    if (EVENTOS.indexOf(nome) < 0) return false;
    var limpa = function (v) { return String(v == null ? '' : v).toLowerCase().replace(/[^a-z0-9._-]+/g, '-').slice(0, 40); };
    var caminho = limpa(jogo) + '/' + limpa(nome) + (detalhe != null && detalhe !== '' ? '/' + limpa(detalhe) : '');
    if (enviados[caminho]) return false;
    enviados[caminho] = true;
    return enviar({ p: caminho, t: caminho, e: true });
  }

  function alternar() {
    try { localStorage.setItem(CHAVE_OPCAO, lerOpcao() === 'off' ? 'on' : 'off'); } catch (e) { /* sem armazenamento */ }
    return ligada();
  }

  window.CodeFaunaMedicao = { visita: visita, evento: evento, ligada: ligada, bloqueada: bloqueada, alternar: alternar };

  function aoAbrir() {
    if (!('visibilityState' in document) || document.visibilityState === 'visible') { visita(); return; }
    var f = function () {
      if (document.visibilityState !== 'visible') return;
      document.removeEventListener('visibilitychange', f);
      visita();
    };
    document.addEventListener('visibilitychange', f);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', aoAbrir);
  else aoAbrir();
})();
