// Rasterise assets/svg/*.svg to transparent PNGs (assets/png) at high resolution.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const root = path.join(__dirname, '..'); const svgDir = path.join(root, 'assets/svg'), out = path.join(root, 'assets/png');
  const font = fs.readFileSync(path.join(root, '../arabic-day/src/fonts/el-messiri-arabic-700-normal.woff2')).toString('base64');
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 1 });
  const only = process.argv.slice(2);
  for (const f of fs.readdirSync(svgDir).filter(f => f.endsWith('.svg'))) {
    const name = f.replace('.svg', ''); if (only.length && !only.includes(name)) continue;
    const s = fs.readFileSync(path.join(svgDir, f), 'utf8');
    const [, , vw, vh] = s.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
    const W = name.startsWith('scene_') ? 1920 : 900, H = Math.round(W * vh / vw);
    await p.setViewportSize({ width: W, height: H });
    await p.setContent(`<html><head><style>@font-face{font-family:Messiri;font-weight:700;src:url(data:font/woff2;base64,${font})}html,body{margin:0;background:transparent}svg{display:block;width:${W}px;height:${H}px}</style></head><body>${s}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, name + '.png'), omitBackground: true });
  }
  await b.close();
})();
