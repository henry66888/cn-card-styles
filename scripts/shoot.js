// 用 Chrome 把 HTML 里的 .card 逐张截成 PNG
// 用法: node shoot.js <url> <outDir> <scale> <ids|all> [nameMapJson]
const fs = require('fs');
const path = require('path');

const CANDIDATES = [
  'playwright-core',
  'playwright',
  'D:/tmp/pw2/node_modules/playwright-core',
  process.env.PW_PATH,
].filter(Boolean);

let pw = null;
for (const c of CANDIDATES) {
  try { pw = require(c); break; } catch (e) { /* try next */ }
}
if (!pw) { console.error('未找到 playwright-core，请先 npm i playwright-core'); process.exit(1); }

const CHROMES = [
  process.env.CHROME,
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
].filter(Boolean);

const CHROME = CHROMES.find(p => fs.existsSync(p));
if (!CHROME) { console.error('未找到 Chrome/Edge 可执行文件，可用 CHROME 环境变量指定'); process.exit(1); }

const URL_ = process.argv[2];
const OUT = process.argv[3];
const SCALE = Number(process.argv[4] || 2);
const IDS = process.argv[5] || 'all';
const NAMES = process.argv[6] ? JSON.parse(process.argv[6]) : {};

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await pw.chromium.launch({ executablePath: CHROME, headless: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 1600 }, deviceScaleFactor: SCALE });
  await p.goto(URL_, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(900);

  let list = [];
  if (IDS === 'all') {
    list = await p.evaluate(() => [...document.querySelectorAll('.card')].map(e => e.id));
  } else {
    list = IDS.split(',').map(s => s.trim()).filter(Boolean);
  }
  for (const id of list) {
    const el = p.locator('#' + id);
    if (await el.count() === 0) { console.log('skip', id); continue; }
    const name = NAMES[id] || id;
    await el.screenshot({ path: path.join(OUT, name + '.png') });
    console.log('shot', id, '->', name + '.png');
  }
  console.log('done', list.length);
  await b.close();
  process.exit(0);
})();
