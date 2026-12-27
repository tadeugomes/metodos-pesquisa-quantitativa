// Mexe em todos os controles de todos os simuladores e acusa erro, número impossível ou tela estourada.
// Uso: node ferramentas/simuladores.js [capitulo ...]   (com docs/ já gerado)
const { chromium } = require("playwright"), path = require("path"), fs = require("fs"), { pathToFileURL } = require("url");
const PASTA = path.join(__dirname, "..", "docs", "apresentacao", "capitulos");
const alvos = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(PASTA).filter(a => a.endsWith(".html")).map(a => a.slice(0, -5));

(async () => {
  const navegador = await chromium.launch({ channel: 'msedge' });
  let falhas = 0, vistos = 0;
  for (const nome of alvos) {
    const pagina = await navegador.newPage({ viewport: { width: 1280, height: 720 } }), erros = [];
    pagina.on("pageerror", e => erros.push(e.message));
    await pagina.goto(pathToFileURL(path.join(PASTA, nome + ".html")).href);
    await pagina.waitForFunction(() => window.Reveal && Reveal.isReady());
    const r = await pagina.evaluate(async () => {
      const espera = ms => new Promise(f => setTimeout(f, ms)), saida = [];
      for (const sim of document.querySelectorAll(".sim")) {
        const tela = sim.closest("section"), ruins = new Set(); let maior = 0, passos = 0;
        const i = Reveal.getIndices(tela); Reveal.slide(i.h, i.v); await espera(80);
        const olhar = o => {
          passos++;
          const achado = (sim.innerHTML.replace(/<script[\s\S]*?<\/script>/g, "").match(/NaN|undefined|Infinity|∞/) || [])[0];
          if (achado) ruins.add(achado + " em " + o);
          const fim = Math.max(...[...tela.children].filter(c => c.offsetHeight).map(c => c.offsetTop + c.offsetHeight));
          if (fim > maior) maior = fim;
        };
        const muda = (e, v) => { if (e.type === "checkbox" || e.type === "radio") e.click(); else { e.value = v; e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); } };
        olhar("início");
        for (let volta = 0; volta < 2; volta++) {
          for (const e of sim.querySelectorAll("input, select")) {
            const valores = e.tagName === "SELECT" ? [...e.options].map(o => o.value) : e.type === "range" ? [e.min, e.max, (+e.min + +e.max) / 2] : [0];
            for (const v of valores) { muda(e, v); olhar((e.id || e.name || e.type) + "=" + v); }
          }
          for (const b of [...sim.querySelectorAll("button")]) for (let k = 0; k < 3; k++) if (b.isConnected && !b.disabled) { b.click(); await espera(b.id || k === 0 ? 30 : 0); olhar("botão " + b.textContent.trim()); }
          for (const a of sim.querySelectorAll("svg [tabindex]")) for (const key of ["ArrowUp", "ArrowRight", "ArrowDown", "ArrowLeft"]) { if (a.isConnected) { a.dispatchEvent(new KeyboardEvent("keydown", { key, bubbles: true })); olhar("tecla " + key); } }
        }
        await espera(300); olhar("fim");
        saida.push({ id: sim.id, passos, maior: Math.round(maior), ruins: [...ruins] });
      }
      return saida;
    });
    for (const s of r) {
      vistos++;
      const mal = s.ruins.length || s.maior > 700;
      if (mal) falhas++;
      console.log((mal ? "FALHA " : "ok    ") + nome + " #" + s.id + " · " + s.passos + " ações · altura " + s.maior + (s.ruins.length ? " · " + s.ruins.slice(0, 3).join("; ") : ""));
    }
    if (erros.length) { falhas++; console.log("FALHA " + nome + " · erro: " + erros[0]); }
    await pagina.close();
  }
  await navegador.close();
  console.log(vistos + " simuladores, " + falhas + " com problema");
  process.exit(falhas ? 1 : 0);
})();
