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
  var CARGA = { py: 12, web: 21, lab: 3, rs: 10, ux: 3, sql: 8, math: 12, stat: 12, sys: 18, alg: 16, money: 16, fin: 15, sheet: 16, bi: 10, sh: 10, flow: 5, sec: 7, net: 8, cicd: 10, chain: 6, gov: 8, geo: 11, cloud: 9, ino: 10, ml: 14, dl: 7, bot: 14, ts: 13, hub: 12, arch: 13, app: 22, test: 9, api: 20, mlops: 15, digital: 12, product: 16, ai: 16, ops: 18, price: 15, dev: 14, grid: 16, vec: 16, viz: 14, invest: 16, risk: 14, bio: 16, q: 16, r: 16, auto: 14 };
  function cargaHoraria(jogo) { return CARGA[jogo] || null; }

  function urlValidacao(codigo) { return VALIDAR + '?c=' + encodeURIComponent(codigo); }

  // Emite (ou recupera) o certificado da conta logada para o jogo.
  // Resolve com { codigo, nome, jogo, curso_pt, curso_en, emitido_em, url }.
  // Rejeita com um Error cujo .motivo é: precisa_entrar | curso_incompleto | nome_invalido |
  // curso_sem_certificado | rede. Em curso_incompleto, .feitos e .minimo dizem quanto falta.
  async function emitir(sb, jogo, nome) {
    if (!sb) throw Object.assign(new Error('sem cliente Supabase'), { motivo: 'precisa_entrar' });
    var r;
    try { r = await sb.rpc('emitir_certificado', { p_jogo: jogo, p_nome: nome }); }
    catch (e) { throw Object.assign(new Error('rede'), { motivo: 'rede' }); }
    if (r.error) {
      var msg = String(r.error.message || '');
      var motivo = ['precisa_entrar', 'curso_incompleto', 'nome_invalido', 'curso_sem_certificado'].find(function (m) { return msg.indexOf(m) !== -1; }) || 'rede';
      var err = Object.assign(new Error(msg), { motivo: motivo });
      if (motivo === 'curso_incompleto') {
        try { var d = JSON.parse(r.error.details); err.feitos = d.feitos; err.minimo = d.minimo; } catch (e) {}
      }
      throw err;
    }
    return r.data;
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

  window.CodeFaunaCertificado = { cargaHoraria: cargaHoraria, CARGA: CARGA, emitir: emitir, meus: meus, qrSvg: qrSvg, urlValidacao: urlValidacao, VALIDAR: VALIDAR };
})();
