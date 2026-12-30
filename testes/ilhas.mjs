// Testes das ilhas da página inicial (js/ilhas.js, decisão 0052): todos os jogos no ar aparecem uma vez, com o assunto
// inteiro e sem encostar no vizinho; o bicho abre o cartaz certo; endereços antigos, teclado, página sem JavaScript;
// botões de cenário na capa; e axe (WCAG 2.0/2.1/2.2 A e AA) na página e na janela.
// Uso: servir o repositório em http://localhost:8123/ e rodar node testes/ilhas.mjs (BASE muda o endereço).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const axe = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = process.env.BASE || 'http://localhost:8123/index.html';
const erros = [];
const certo = (ok, msg) => { if (!ok) { erros.push(msg); console.log('ERRO ' + msg); } };
const b = await chromium.launch();
const abre = async (w, h, locale, hash = '', mais = {}) => {
  const c = await b.newContext({ viewport: { width: w, height: h }, locale, reducedMotion: 'reduce', bypassCSP: true, ...mais });
  const p = await c.newPage(); p.setDefaultTimeout(30000);
  p.on('pageerror', (e) => certo(false, `${w}px: ${e.message}`));
  await p.goto(BASE + hash); return p;
};
const audita = async (p, nome, onde) => {
  await p.evaluate(axe);
  const r = await p.evaluate((o) => axe.run(o, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }), onde);
  for (const v of r.violations) certo(false, `${nome}: ${v.id} em ${v.nodes.map((n) => n.target.join(' ')).slice(0, 3).join(', ')}`);
};
const tamanho = async (w, h, locale) => {
  const nome = `${w}x${h} ${locale}`, p = await abre(w, h, locale); await p.waitForTimeout(400);
  const r = await p.evaluate(() => {
    const as = [...document.querySelectorAll('.ilha a[data-jogo]')], falta = [];
    for (const a of as) {
      const il = a.closest('.ilha').getBoundingClientRect(), q = a.getBoundingClientRect(), pl = a.querySelector('.placa'), k = pl.getBoundingClientRect();
      if (!document.querySelector('#cartazes #' + a.dataset.jogo)) falta.push(a.dataset.jogo + ' sem cartaz');
      if (q.height < 44 || pl.scrollWidth > pl.clientWidth + 1 || k.left < il.left || k.right > il.right || k.bottom > il.bottom) falta.push(a.dataset.jogo + ' com a placa cortada');
      for (const o of a.closest('ul').querySelectorAll('.placa')) { const z = o.getBoundingClientRect(); if (o !== pl && z.left < k.right - 1 && z.right > k.left + 1 && z.top < k.bottom - 1 && z.bottom > k.top + 1) falta.push(a.dataset.jogo + ' encosta no vizinho'); }
    }
    const capa = document.querySelector('.hero').getBoundingClientRect(), cen = document.querySelector('.hero .cenario');
    return { falta, unicos: new Set(as.map((a) => a.dataset.jogo)).size, links: as.length, cartazes: document.querySelectorAll('#cartazes .poster').length, lateral: document.documentElement.scrollWidth - innerWidth, cenario: !!cen && cen.getBoundingClientRect().bottom <= capa.bottom };
  });
  certo(r.links === r.unicos && r.links === r.cartazes && r.links > 40, `${nome}: ${r.links} links, ${r.unicos} jogos, ${r.cartazes} cartazes`);
  certo(!r.falta.length, `${nome}: ${r.falta.join('; ')}`); certo(r.lateral <= 0, `${nome}: rolagem lateral de ${r.lateral}px`); certo(r.cenario, `${nome}: botões de cenário fora da capa`);
  await audita(p, nome + ' ilhas', '#mundos');
  await p.click('.ilha a[data-jogo="mole-sql"]'); certo(await p.evaluate(() => document.getElementById('janela').open && document.querySelector('#janela h3').textContent === 'Mole.sql' && document.querySelector('#janela .cta').getAttribute('href') === '/mole-sql/'), nome + ': o bicho não abre o cartaz dele');
  await audita(p, nome + ' janela', '#janela');
  await p.keyboard.press('Escape'); certo(await p.evaluate(() => !document.getElementById('janela').open && document.activeElement.dataset.jogo === 'mole-sql'), nome + ': Esc não devolve o foco ao bicho');
  await p.close();
};
const outros = [
  async () => { const p = await abre(390, 800, 'pt-BR', '#coral-py'); certo(await p.evaluate(() => document.getElementById('janela').open && document.querySelector('#janela h3').textContent === 'Coral.py'), '#coral-py não abre o cartaz'); await p.close(); },
  async () => { for (const [h, id] of [['#jogos', 'mundos'], ['#studio', 'ilha-07'], ['#grupo-04', 'ilha-04']]) { const p = await abre(1280, 800, 'pt-BR', h); await p.waitForTimeout(500); certo(Math.abs(await p.evaluate((i) => document.getElementById(i).getBoundingClientRect().top, id)) < 60, `${h} não leva a ${id}`); await p.close(); } },
  async () => { const p = await abre(390, 800, 'pt-BR', '', { javaScriptEnabled: false }); certo(await p.locator('.ilha a[href="/coral-py/"]').isVisible(), 'sem JavaScript o jogo não aparece'); await p.close(); },
  async () => { const p = await abre(1280, 800, 'pt-BR'); await p.click('[data-set-lang="en"]'); await p.click('.ilha a[data-jogo="silk-web"]'); certo(await p.evaluate(() => document.querySelector('#janela .assunto').textContent === 'Build websites' && document.querySelector('#janela .fecha').textContent === 'Close'), 'a janela não acompanha o inglês'); await p.click('#janela .fecha');
    await p.click('[data-lugar="oceano"]'); certo(await p.evaluate(() => document.body.classList.contains('oceano')), 'botão Oceano não troca o cenário'); await p.close(); },
];
const fila = [...[[1440, 900, 'pt-BR'], [1010, 800, 'en-US'], [820, 1100, 'pt-BR'], [720, 640, 'en-US'], [390, 700, 'pt-BR'], [375, 667, 'en-US'], [360, 640, 'en-US'], [320, 600, 'pt-BR'], [320, 600, 'en-US']].map((x) => () => tamanho(...x)), ...outros];
await Promise.all([0, 1, 2, 3].map(async () => { while (fila.length) { const f = fila.shift(); try { await f(); } catch (e) { certo(false, String(e.message).split('\n')[0]); } } }));
await b.close();
console.log(erros.length ? `${erros.length} erro(s).` : 'Ilhas: tudo certo.');
process.exit(erros.length ? 1 : 0);
