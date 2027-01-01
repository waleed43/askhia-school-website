// usage: node tools/shoot.mjs <baseUrl> <outDir> [pages...]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [base, outDir, ...only] = process.argv.slice(2);
const pages = only.length ? only : ['index','about','academics','why-choose','campuses','gallery','admissions','notices','parent-portal','contact'];
const port = 9333;
const chrome = spawn('google-chrome', ['--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars',`--remote-debugging-port=${port}`,'--user-data-dir=/tmp/askhia-chrome','about:blank'], {stdio:'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets;
for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(200); } }
const page = targets.find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pending = new Map(); const events = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else events.push(d); };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
fs.mkdirSync(outDir, { recursive: true });
const report = [];
for (const p of pages) {
  for (const [w, label, mobile] of [[1440, 'desktop-1440', false], [390, 'mobile-390', true]]) {
    events.length = 0;
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: mobile ? 844 : 900, deviceScaleFactor: 1, mobile });
    const url = base + (p === 'index' ? '' : p + '.html');
    await send('Page.navigate', { url });
    await sleep(1200);
    await send('Runtime.evaluate', { awaitPromise: true, expression: `(async()=>{const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}window.scrollTo(0,0);await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));})()` });
    await sleep(500);
    const ev = await send('Runtime.evaluate', { returnByValue: true, expression: `JSON.stringify({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: document.documentElement.scrollHeight, title: document.title, h1: document.querySelectorAll('h1').length, brokenImgs: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'))})` });
    const info = JSON.parse(ev.result.result.value);
    const errs = events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && ['error','warning'].includes(e.params.type)) || (e.method === 'Log.entryAdded' && ['error'].includes(e.params.entry.level)))
      .map(e => e.method === 'Runtime.exceptionThrown' ? e.params.exceptionDetails.text + ' ' + (e.params.exceptionDetails.exception?.description || '') : e.method === 'Log.entryAdded' ? e.params.entry.text + ' ' + (e.params.entry.url||'') : e.params.args.map(a => a.value ?? a.description).join(' '));
    // full page screenshot
    const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: info.h, scale: 1 } });
    const name = `${p === 'index' ? 'home' : p}-${label}.png`;
    fs.writeFileSync(`${outDir}/${name}`, Buffer.from(shot.result.data, 'base64'));
    report.push({ page: p, view: label, ...info, overflow: info.sw > info.cw, errors: errs, file: name });
  }
}
console.log(JSON.stringify(report, null, 1));
ws.close(); chrome.kill();
