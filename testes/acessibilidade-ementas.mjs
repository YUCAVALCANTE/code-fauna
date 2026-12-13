// Auditoria de acessibilidade das ementas dos jogos futuros (decisão 0019).
// axe-core (WCAG 2.0/2.1/2.2 A e AA + boas práticas) em PT e EN, no computador, no celular e em 320 px,
// e conferência de rolagem lateral. Uso: servir a pasta-mãe do repositório em http://localhost:8765/
// (o hub fica em /code-fauna/) e rodar: node testes/acessibilidade-ementas.mjs
import { chromium } from 'playwright';
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const axe = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = process.env.BASE || 'http://localhost:8765/code-fauna/ementa/';
const slugs = readdirSync(new URL('../ementa/', import.meta.url)).filter((s) => statSync(new URL(`../ementa/${s}`, import.meta.url)).isDirectory())
  // páginas que só redirecionam para o site da ementa no repositório do jogo ficam de fora
  .filter((s) => !readFileSync(new URL(`../ementa/${s}/index.html`, import.meta.url), 'utf8').includes('http-equiv="refresh"'));
const urls = [BASE, ...slugs.map((s) => `${BASE}${s}/`)];
const b = await chromium.launch();
let problemas = 0;
for (const [w, h] of [[1280, 900], [390, 844], [320, 700]]) {
  const p = await b.newPage({ bypassCSP: true, viewport: { width: w, height: h } });
  for (const u of urls) {
    for (const lang of ['pt', 'en']) {
      await p.goto(`${u}#${lang}`); await p.reload();
      await p.addScriptTag({ content: axe });
      const r = await p.evaluate(() => axe.run({ runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] }));
      const lateral = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      for (const v of r.violations) { problemas++; console.log(`${w}px ${lang} ${u}: ${v.id} → ${v.nodes.map((n) => n.target.join(' ')).slice(0, 3).join(', ')}`); }
      if (lateral) { problemas++; console.log(`${w}px ${lang} ${u}: rolagem lateral`); }
    }
  }
  await p.close();
}
await b.close();
console.log(`${urls.length} páginas, ${problemas} problema(s).`);
process.exit(problemas ? 1 : 0);
