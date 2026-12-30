// Testes das trilhas da página inicial (js/planeta.js, decisão 0049): em cada tamanho de tela, todo jogo de toda
// trilha precisa estar à vista sem rolar; atalhos #trilha-NN, teclado, lista, página sem 3D e sem JavaScript; e axe
// (WCAG 2.0/2.1/2.2 A e AA) na seção. Uso: servir o repositório em http://localhost:8123/ e rodar
// node testes/planeta.mjs (BASE muda o endereço).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const axe = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = process.env.BASE || 'http://localhost:8123/index.html';
const erros = [];
const certo = (ok, msg) => { if (!ok) { erros.push(msg); console.log('ERRO ' + msg); } };
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const abre = async (w, h, locale, hash = '', mais = {}) => {
  const c = await b.newContext({ viewport: { width: w, height: h }, locale, reducedMotion: 'reduce', bypassCSP: true, ...mais });
  const p = await c.newPage(); p.setDefaultTimeout(60000);
  p.on('pageerror', (e) => certo(false, `${w}px: ${e.message}`));
  if (mais.antes) await p.addInitScript(mais.antes);
  await p.goto(BASE + hash);
  return p;
};
const chega = async (p) => { await p.evaluate(() => document.getElementById('planeta').scrollIntoView({ block: 'start', behavior: 'instant' })); await p.waitForSelector('.planeta.pronto'); };
const audita = async (p, nome) => {
  await p.evaluate(axe);
  const r = await p.evaluate(() => axe.run('#trilhas', { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }));
  for (const v of r.violations) certo(false, `${nome}: ${v.id} em ${v.nodes.map((n) => n.target.join(' ')).slice(0, 3).join(', ')}`);
};
const tamanho = async (w, h, locale) => {
  const nome = `${w}x${h} ${locale}`, p = await abre(w, h, locale); await chega(p);
  await audita(p, nome + ' planeta');
  const r = w <= 700 ? await p.evaluate(async () => {
    /* no celular, cada trilha leva à ilha dela, com o foco no título */
    const falta = [], abas = [...document.querySelectorAll('#planeta .pl-abas button')];
    for (const [i, bt] of abas.entries()) { bt.click(); await new Promise((ok) => setTimeout(ok, 60)); const id = String(i + 1).padStart(2, '0'), topo = document.getElementById('ilha-' + id).getBoundingClientRect().top; if (Math.abs(topo) > innerHeight / 2 || document.activeElement.id !== 'ti-' + id) falta.push('trilha ' + id + ' não leva à ilha'); }
    return { falta, lateral: document.documentElement.scrollWidth - innerWidth, trilhas: abas.length };
  }) : await p.evaluate(() => {
    const P = document.getElementById('planeta'), pal = P.getBoundingClientRect(), falta = [];
    P.querySelectorAll('.pl-abas button').forEach((bt) => {
      bt.click(); const li = P.querySelector('.track.on'), ul = li.querySelector('.tr-jogos'), R = ul.getBoundingClientRect();
      const topo = li.querySelector(innerWidth > 700 ? 'summary' : 'h3').getBoundingClientRect();
      ul.querySelectorAll('a').forEach((a) => { const q = a.getBoundingClientRect(); if (q.height < 44 || q.top < R.top - 2 || q.bottom > R.bottom + 2 || q.right > pal.right || a.scrollWidth > a.clientWidth + 1) falta.push(li.id + ' ' + a.querySelector('b').textContent); });
      if (topo.bottom > pal.bottom - 60) falta.push(li.id + ' painel passa dos botões');
      const s = li.querySelector('summary').getBoundingClientRect(), v = P.querySelector('.pl-volta').getBoundingClientRect();
      if (innerWidth <= 700 && s.left < v.right + 48) falta.push(li.id + ' botões de cima se encostam');
    });
    return { falta, lateral: document.documentElement.scrollWidth - innerWidth, trilhas: P.querySelectorAll('.pl-abas button').length };
  });
  certo(r.trilhas === 10, `${nome}: ${r.trilhas} trilhas`); certo(!r.falta.length, `${nome}: ${r.falta.join('; ')}`); certo(r.lateral <= 0, `${nome}: rolagem lateral de ${r.lateral}px`);
  if (w > 700) {
    await p.click('.pl-abas button:nth-child(4)'); await audita(p, nome + ' trilha');
    await p.click('.track.on summary'); await audita(p, nome + ' o que você aprende');
    await p.keyboard.press('Escape'); certo(!(await p.evaluate(() => document.querySelector('.track.on details').open)), nome + ': Esc não fecha o texto');
    await p.keyboard.press('Escape'); certo(!(await p.$('.track.on')), nome + ': Esc não volta ao planeta');
  }
  await p.click('.pl-troca'); await audita(p, nome + ' lista');
  certo(await p.evaluate(() => [...document.querySelectorAll('.tr-jogos a')].every((a) => a.offsetHeight >= 44)), nome + ': lista incompleta');
  await p.close();
};
const outros = [
  async () => { const p = await abre(1280, 800, 'pt-BR', '#trilha-04'); await p.waitForSelector('#trilha-04.on'); await p.waitForTimeout(1500);
    certo(Math.abs(await p.evaluate(() => document.getElementById('planeta').getBoundingClientRect().top)) < 40, 'atalho #trilha-04 não para no planeta');
    /* do botão da trilha, um Tab chega ao primeiro jogo */
    await p.focus('.pl-abas button:last-child'); await p.keyboard.press('Enter'); await p.keyboard.press('Tab');
    certo(await p.evaluate(() => document.activeElement.closest('#trilha-10 .tr-jogos') !== null), 'Tab não chega aos jogos da trilha');
    await p.click('[data-set-lang="en"]', { force: true }); certo(await p.evaluate(() => document.querySelector('.pl-volta').textContent === 'See the whole planet' && document.querySelector('.pl-abas').getAttribute('aria-label') === 'Planet tracks'), 'botões não mudam para inglês'); await p.close(); },
  async () => { const p = await abre(1280, 800, 'pt-BR', '', { antes: () => { HTMLCanvasElement.prototype.getContext = (f => function (t, ...a) { return /webgl/.test(t) ? null : f.call(this, t, ...a); })(HTMLCanvasElement.prototype.getContext); } });
    certo(await p.evaluate(() => !document.querySelector('.vivo') && [...document.querySelectorAll('.track')].every((t) => t.offsetHeight > 200)), 'sem WebGL a lista não aparece'); await audita(p, 'sem WebGL'); await p.close(); },
  async () => { const p = await abre(390, 800, 'pt-BR', '', { javaScriptEnabled: false }); certo(await p.locator('#trilha-10 .tr-jogos a').first().isVisible(), 'sem JavaScript a lista não aparece'); await p.close(); },
  async () => { const p = await abre(1280, 800, 'pt-BR'); await chega(p); await p.evaluate(() => document.querySelector('.pl-abas button').click());
    await p.evaluate(() => document.querySelector('#planeta canvas').getContext('webgl2')?.getExtension('WEBGL_lose_context')?.loseContext() ?? document.querySelector('#planeta canvas').getContext('webgl')?.getExtension('WEBGL_lose_context').loseContext());
    await p.waitForFunction(() => !document.querySelector('.vivo')); certo(await p.locator('#trilha-10').isVisible(), 'placa de vídeo caiu e a lista não apareceu'); await p.close(); },
  async () => { const p = await abre(1280, 800, 'pt-BR'); await chega(p); await p.waitForTimeout(2000);
    /* arrastar gira; tocar num continente pousa; tocar num bicho abre o jogo */
    const lugar = () => p.evaluate(() => document.querySelector('.pl-rot:not(.some)').style.transform), antes = await lugar();
    await p.mouse.move(800, 380); await p.mouse.down(); await p.mouse.move(700, 380, { steps: 5 }); await p.mouse.up(); await p.waitForTimeout(800);
    certo(await lugar() !== antes, 'arrastar não gira o planeta');
    await p.click('.pl-rot:not(.some)'); certo(await p.$('.track.on') !== null, 'etiqueta do continente não abre a trilha');
    await p.click('.pl-abas button:nth-child(7)'); await p.waitForTimeout(2500);
    const q = await p.evaluate(() => { const n = [...document.querySelectorAll('.pl-nome')].find((e) => e.textContent === 'Lynx.ai').getBoundingClientRect(); return [n.x + n.width / 2, n.y - 90]; });
    await p.mouse.click(...q); await p.waitForURL(/lynx-ai/, { timeout: 8000, waitUntil: 'commit' }).catch(() => certo(false, 'tocar no bicho não abre o jogo')); await p.close(); },
];
const fila = [...[[1360, 640, 'pt-BR'], [1920, 1080, 'en-US'], [820, 1100, 'pt-BR'], [720, 640, 'en-US'], [390, 700, 'pt-BR'], [360, 640, 'pt-BR'], [320, 600, 'en-US'], [320, 600, 'pt-BR']].map((x) => () => tamanho(...x)), ...outros];
await Promise.all([0, 1, 2, 3].map(async () => { while (fila.length) { const f = fila.shift(); try { await f(); } catch (e) { certo(false, String(e.message).split('\n')[0]); } } }));
await b.close();
console.log(erros.length ? `${erros.length} erro(s).` : 'Planeta: tudo certo.');
process.exit(erros.length ? 1 : 0);
