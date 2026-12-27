// Usa os simuladores do capítulo de dispersão como um aluno usaria: mouse, teclado, toque e celular.
// Uso: node testar_dispersao.js <raiz com docs/> <pasta para as fotos>
const { chromium } = require('playwright');
const falhas = [];
const igual = (nome, obtido, esperado) => {
  const ok = String(obtido) === String(esperado);
  console.log(ok ? 'ok  ' : 'ERRO', nome, '|', obtido, ok ? '' : '| esperado ' + esperado);
  if (!ok) falhas.push(nome);
};
const ler = p => p.evaluate(() => ['media', 'esp', 'amp'].map(k => document.getElementById('dispe-' + k).textContent).join(' '));

async function espalhar(p, onde) {
  const nota = i => p.locator('#dispe-sim .dispe-nota').nth(i);
  const arrastar = async (i, valor) => {
    const c = await nota(i).locator('circle').nth(1).boundingBox();
    const alvo = await p.evaluate(v => {
      const s = document.getElementById('dispe-svg');
      return new DOMPoint((s.viewBox.baseVal.width === 500 ? 30 + v * 44 : 60 + v * 98), 150).matrixTransform(s.getScreenCTM()).x;
    }, valor);
    await p.mouse.move(c.x + c.width / 2, c.y + c.height / 2);
    await p.mouse.down(); await p.mouse.move(alvo, c.y, { steps: 6 }); await p.mouse.up();
  };
  await p.locator('#dispe-sim').scrollIntoViewIfNeeded();
  igual(onde + ': turma A', await ler(p), '5,00 2,96 10,0');
  await p.click('#dispe-sim [data-notas=b]'); igual(onde + ': turma B', await ler(p), '5,00 0,56 2,0');
  await p.click('#dispe-sim [data-notas=iguais]'); igual(onde + ': todas iguais', await ler(p), '5,00 0,00 0,0');
  await p.click('#dispe-sim [data-notas=a]');
  for (const i of [1, 2, 3]) await arrastar(i, 0);
  igual(onde + ': mouse, espalhamento máximo', await ler(p), '5,00 5,00 10,0');
  await p.click('#dispe-sim [data-notas=iguais]');
  await nota(0).focus(); await p.keyboard.press('ArrowLeft'); await p.keyboard.press('ArrowLeft');
  igual(onde + ': teclado move o par', await ler(p), '5,00 0,50 2,0');
  await p.click('#dispe-sim [data-notas=a]'); await p.uncheck('#dispe-trava');
  await nota(7).focus(); await p.keyboard.press('ArrowLeft'); await p.keyboard.press('ArrowLeft');
  igual(onde + ': sem a trava a média anda', (await ler(p)).split(' ')[0], '4,88');
  await p.check('#dispe-trava'); igual(onde + ': trava volta à turma A', await ler(p), '5,00 2,96 10,0');
}
async function conta(p, onde) {
  await p.locator('#dispc-sim').scrollIntoViewIfNeeded();
  for (const [t, dp, soma] of [['A', '2,96', '70'], ['B', '0,56', '2,5']]) {
    await p.click(`#dispc-sim [data-turma=${t}]`);
    while (await p.isEnabled('#dispc-passo')) await p.click('#dispc-passo');
    const ultimas = await p.$$eval('#dispc-tab tr', l => l.map(x => x.lastElementChild.textContent));
    igual(`${onde}: conta ${t}`, ultimas.join(' / '), `média 5 / soma 0 / soma ${soma} / ${t === 'A' ? '8,75' : '0,31'} / ${dp}`);
  }
  while (await p.isEnabled('#dispc-volta')) await p.click('#dispc-volta');
  igual(onde + ': voltar esconde os passos', await p.locator('#dispc-tab tr.dispc-oculta').count(), 4);
}
(async () => {
  const base = 'file:///' + process.argv[2] + '/docs/', b = await chromium.launch({ channel: 'msedge' });
  const novo = async (w, h) => {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on('pageerror', e => falhas.push('script: ' + e.message)); return p;
  };
  await Promise.all([
    (async () => { const p = await novo(1280, 900); await p.goto(base + 'capitulos/dispersao.html', { waitUntil: 'domcontentloaded' }); await espalhar(p, 'livro'); await conta(p, 'livro'); })(),
    (async () => { const p = await novo(390, 800); await p.goto(base + 'capitulos/dispersao.html', { waitUntil: 'domcontentloaded' }); await espalhar(p, 'celular'); await conta(p, 'celular');
      igual('celular: largura da página', await p.evaluate(() => document.documentElement.scrollWidth), 390);
      await p.locator('#dispe-sim').screenshot({ path: process.argv[3] + '/celular-espalhar.png' });
      await p.locator('#dispc-sim').screenshot({ path: process.argv[3] + '/celular-conta.png' }); })(),
    (async () => { const p = await novo(1280, 720); await p.goto(base + 'apresentacao/capitulos/dispersao.html', { waitUntil: 'domcontentloaded' });
      await p.waitForFunction(() => window.Reveal && Reveal.isReady());
      const ir = id => p.evaluate(id => { const s = document.getElementById(id).closest('section'), i = Reveal.getIndices(s); Reveal.configure({ transition: 'none' }); Reveal.slide(i.h, i.v); return i.h; }, id);
      const h = await ir('dispe-sim'); await p.waitForTimeout(600); await espalhar(p, 'telas');
      igual('telas: as setas não trocaram de tela', await p.evaluate(() => Reveal.getIndices().h), h);
      await ir('dispc-sim'); await p.waitForTimeout(600); await conta(p, 'telas'); })(),
  ]);
  await b.close();
  console.log(falhas.length ? 'FALHAS: ' + falhas.join('; ') : 'Simuladores conferidos.');
  process.exit(falhas.length ? 1 : 0);
})();
