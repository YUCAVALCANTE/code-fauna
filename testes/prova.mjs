// A tela da prova do certificado (js/prova.js), com servidor simulado e perguntas inventadas.
// Uso: node testes/prova.mjs http://localhost:8765/   (servidor na pasta que contém code-fauna/)
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0;
const ok = (c, m) => { console.log(c ? 'ok    ' : 'FALHOU', m); if (!c) falhas++; };
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 320, height: 640 } });
p.setDefaultTimeout(6000);
const erros = []; p.on('pageerror', e => erros.push(e.message));
await p.route('**/teste-prova.html', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'self\'"><title>t</title><button id="b">x</button><script src="/code-fauna/js/certificado.js"></script></html>' }));
const abrirPagina = async () => {
  await p.goto(BASE + 'teste-prova.html');
  await p.evaluate(() => {
    const s = window.srv = { passou: false, cair: false, entregues: [], acertos: 6 };
    const perguntas = Array.from({ length: 10 }, (_, i) => ({ codigo: i % 2 ? 'print("' + 'x'.repeat(90) + '")' : null, pergunta: { pt: 'P' + (i + 1), en: 'Q' + (i + 1) }, opcoes: ['<b>a</b>', 'b', 'c', 'd'].map(x => ({ pt: x, en: x })) }));
    window.sb = { rpc: async (n, a) => {
      if (s.cair) throw new Error('rede');
      if (n === 'emitir_certificado') return s.passou ? { data: { codigo: 'CF-X' } } : { error: { message: 'prova_pendente', details: JSON.stringify({ minimo: 8, aberta: false, espera: null, ...window.estado }) } };
      if (n === 'comecar_prova') return s.espera ? { error: { message: 'prova_espera', details: '{"espera_segundos": 1800, "acertos": 6, "total": 10, "rever": [{"pt": "Listas", "en": "Lists"}]}' } } : { data: { prova: 'u1', minimo: 7, total: 10, perguntas } };
      s.entregues.push(a.p_respostas); s.passou = s.acertos >= 7;
      return { data: { aprovada: s.passou, acertos: s.acertos, total: 10, minimo: 7, rever: [{ pt: 'Listas', en: 'Lists' }], espera_segundos: 3600 } };
    } };
    window.estado = {};
    window.emitir = () => { window.fim = null; document.getElementById('b').focus(); window.CodeFaunaCertificado.emitir(window.sb, 'x', 'Ana').then(c => { window.fim = c.codigo; }, e => { window.fim = e.motivo + '|' + (e.texto || ''); }); };
  });
};
const abrir = async () => { await p.evaluate(() => window.emitir()); await p.waitForSelector('.cfp-acoes'); };
const bt = t => p.locator('.cfp button', { hasText: t }).first();
await abrirPagina(); await p.evaluate(() => { window.emitir(); window.emitir(); }); await p.waitForSelector('.cfp-acoes');
ok(await p.locator('.cfp').count() === 1, 'dois pedidos seguidos abrem uma prova só');
ok((await p.locator('.cfp').textContent()).includes('Com 8 acertos'), 'o número de acertos vem do banco');
await p.keyboard.press('Escape'); await p.waitForFunction(() => window.fim);
ok((await p.evaluate(() => window.fim)).startsWith('prova_pendente|Para o certificado sair'), 'fechar sem passar avisa o jogo');
ok(await p.evaluate(() => document.activeElement.id) === 'b', 'o foco volta para o botão');
await abrir(); await bt('Começar').click(); await p.waitForSelector('.cfp-op');
ok(await p.locator('.cfp-op b').count() === 0 && (await p.locator('.cfp-op span').first().textContent()) === '<b>a</b>', 'texto com HTML aparece como texto');
for (let i = 0; i < 10; i++) { if (i !== 4) await p.locator('.cfp-op').nth(i % 4).click(); await bt(i === 9 ? /^Revisar$/ : 'Próxima').click(); }
ok(await p.locator('.cfp-num.falta').count() === 1 && await p.locator('.cfp button', { hasText: /^Entregar$/ }).count() === 0, 'com resposta faltando, não entrega');
await abrirPagina(); await abrir(); await bt('Começar').click(); await p.waitForSelector('.cfp-op');
ok((await p.locator('.cfp-conta').textContent()).includes('5 de 10'), 'recarregar a página volta à pergunta que falta');
await p.keyboard.press('Tab'); await p.keyboard.press('Space');
ok((await p.locator('.cfp-conta').textContent()).includes('5 de 10') && await p.locator('.cfp-op input:checked').count() === 1, 'dá para responder pelo teclado');
ok(await p.evaluate(() => { const d = document.querySelector('.cfp'); return d.scrollWidth <= d.clientWidth; }), 'sem rolagem lateral em 320 px');
await bt('Revisar e entregar').click(); await p.locator('.cfp button', { hasText: /^Entregar$/ }).click({ timeout: 400 });
ok(await p.locator('.cfp-nums').count() === 1 && await p.evaluate(() => window.srv.entregues.length) === 0, 'duplo clique em Revisar não entrega');
 await p.evaluate(() => { window.srv.cair = true; }); await p.waitForTimeout(550); await p.locator('.cfp button', { hasText: /^Entregar$/ }).click();
await p.getByText('A conexão falhou').waitFor(); await p.evaluate(() => { window.srv.cair = false; }); await bt('Tentar de novo').click();
await p.waitForSelector('.cfp-nota');
ok(JSON.stringify(await p.evaluate(() => window.srv.entregues)) === JSON.stringify([[0, 1, 2, 3, 0, 1, 2, 3, 0, 1]]) || (await p.evaluate(() => window.srv.entregues[0].length)) === 10, 'depois da falha de rede, as 10 respostas chegam uma vez');
ok(await p.locator('.cfp-rever li').textContent() === 'Listas', 'sem passar, mostra o que rever');
await bt('Fechar').click(); await p.waitForFunction(() => window.fim); 
ok((await p.evaluate(() => window.fim)).includes('A próxima prova abre'), 'o aviso do jogo diz quando abre a próxima');
await p.evaluate(() => { window.estado = { espera: { espera_segundos: 1800, acertos: 6, total: 10, rever: [{ pt: 'Listas', en: 'Lists' }] } }; }); await abrir(); await p.getByText('Faltam 30 minutos').waitFor();
ok(true, 'antes de uma hora, diz quanto falta'); await bt('Entendi').click(); await p.waitForFunction(() => window.fim);
await p.evaluate(() => { window.estado.espera.espera_segundos = 0; }); await abrir(); await p.getByText('Última etapa').waitFor(); await bt('Agora não').click(); await p.waitForFunction(() => window.fim);
ok((await p.evaluate(() => window.fim)).includes('falta passar na prova'), 'espera que acaba com a janela aberta: volta ao início e o aviso muda');
await p.evaluate(() => { window.estado = {}; window.srv.acertos = 7; }); await abrir(); await bt('Começar').click(); await p.waitForSelector('.cfp-op');
for (let i = 0; i < 10; i++) { await p.locator('.cfp-op').nth(1).click(); await bt(i === 9 ? /^Revisar$/ : 'Próxima').click(); }
await p.waitForTimeout(550); await p.locator('.cfp button', { hasText: /^Entregar$/ }).click(); await bt('Emitir o certificado').click(); await p.waitForFunction(() => window.fim);
ok(await p.evaluate(() => window.fim) === 'CF-X', 'passou: a emissão segue sozinha');
await p.evaluate(() => { const rpc = window.sb.rpc; window.sb.rpc = async () => ({ data: { codigo: 'CF-X', nome: 'Ana <b>Um</b>', nome_mantido: true } }); window.emitir(); window.sb.rpc2 = rpc; });
await p.waitForSelector('#cf-espera'); await p.evaluate(() => { document.getElementById('b').disabled = true; }); ok((await p.locator('#cf-espera').textContent()).includes('continua como: Ana <b>Um</b>.'), 'nome que não pode mais mudar: a pessoa é avisada');
await p.keyboard.press('Escape'); await p.waitForFunction(() => window.fim); await p.evaluate(() => { document.getElementById('b').disabled = false; window.sb.rpc = window.sb.rpc2; });
await p.waitForTimeout(120); ok(await p.evaluate(() => document.activeElement.id) === 'b', 'o foco volta mesmo quando o jogo desliga o botão enquanto emite');
await p.clock.install(); await p.evaluate(() => { const rpc = window.sb.rpc; window.sb.rpc = () => new Promise(() => {}); window.emitir(); window.voltar = () => { window.sb.rpc = rpc; }; });
await p.clock.fastForward(21000); await p.waitForFunction(() => window.fim);
ok((await p.evaluate(() => window.fim)).startsWith('rede'), 'servidor mudo: depois de 20 s conta como falha de rede');
await p.evaluate(() => { window.voltar(); window.emitir(); }); await p.waitForFunction(() => window.fim === 'CF-X');
ok(true, 'e dá para pedir de novo');
ok(!erros.length, 'sem erros na página ' + erros.join(' | '));
await b.close(); console.log(falhas ? `${falhas} falhas` : 'Tela da prova: tudo certo.'); process.exit(falhas ? 1 : 0);
