import { spawn } from 'node:child_process';
import fs from 'node:fs';
const base = process.argv[2] || 'http://localhost:8765/';
const port = 9340;
const chrome = spawn('google-chrome', ['--headless=new','--no-sandbox','--disable-gpu',`--remote-debugging-port=${port}`,'--user-data-dir=/tmp/askhia-chrome5','about:blank'], {stdio:'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let t; for (let i=0;i<50;i++){ try { t = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(200);} }
const ws = new WebSocket(t.find(x=>x.type==='page').webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pend=new Map(); const events=[];
ws.onmessage = m => { const d=JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id);} else events.push(d); };
const send=(method,params={})=>new Promise(r=>{const i=++id;pend.set(i,r);ws.send(JSON.stringify({id:i,method,params}));});
const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) return 'EXC ' + r.result.exceptionDetails.text; return r.result.result.value; };
await send('Page.enable'); await send('Runtime.enable');
// capture window.open
await send('Page.addScriptToEvaluateOnNewDocument', { source: 'window.__opened=[]; window.open=function(u){window.__opened.push(u); return {};};' });
const out = {};
const go = async (u, w=1440) => { await send('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:w<600}); await send('Page.navigate',{url: base + u}); await sleep(1500); };

// links
const pages = ['','about.html','academics.html','why-choose.html','campuses.html','gallery.html','admissions.html','notices.html','parent-portal.html','contact.html'];
const links = new Set(); const ids = {};
for (const p of pages) {
  await go(p);
  const r = JSON.parse(await ev(`JSON.stringify({hrefs:[...document.querySelectorAll('a[href], link[href], script[src], img[src]')].map(a=>a.getAttribute('href')||a.getAttribute('src')), ids:[...document.querySelectorAll('[id]')].map(e=>e.id), ld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{const j=JSON.parse(s.textContent); return j['@type']}catch(e){return 'INVALID'}})})`));
  ids[p || 'index.html'] = r.ids;
  out['ld:' + (p || 'index.html')] = r.ld;
  r.hrefs.forEach(h => links.add(h));
}
const internal = [...links].filter(h => h && !/^(https?:|mailto:|tel:|#)/.test(h));
const bad = [];
for (const h of internal) {
  const [path, frag] = h.split('#');
  const file = path === '' ? null : path;
  if (file) { const res = await fetch(base + file); if (!res.ok) bad.push(h + ' ' + res.status); }
  if (frag && file && ids[file] && !ids[file].includes(frag)) bad.push(h + ' missing id');
}
// fragment links on campuses from contact
out.internalLinks = internal.length; out.badLinks = bad;
const fragChecks = [];
await go('contact.html');
const fr = JSON.parse(await ev(`JSON.stringify([...document.querySelectorAll('a[href*="#"]')].map(a=>a.getAttribute('href')))`));
for (const f of fr) { const [pg, idd] = f.split('#'); const key = pg || 'contact.html'; if (!ids[key] || !ids[key].includes(idd)) fragChecks.push(f); }
out.badFragments = fragChecks;

// admission form
await go('admissions.html');
await ev(`document.querySelector('#admission-form button[type=submit]').click()`);
out.emptySubmit = JSON.parse(await ev(`JSON.stringify({opened: window.__opened, invalid: [...document.querySelectorAll('#admission-form [aria-invalid=true]')].map(e=>e.name), status: document.querySelector('#admission-form .form-status').textContent})`));
await ev(`(()=>{const f=document.getElementById('admission-form'); f.elements.parent.value='Test Parent'; f.elements.phone.value='123'; f.elements.child.value='Test Child'; f.elements.class.value='Class III'; f.elements.campus.value='Adam Town Campus'; f.elements.message.value='Hello & welcome';})()`);
await ev(`document.querySelector('#admission-form button[type=submit]').click()`);
out.badPhone = JSON.parse(await ev(`JSON.stringify({opened: window.__opened, invalid: [...document.querySelectorAll('#admission-form [aria-invalid=true]')].map(e=>e.name), err: document.getElementById('admission-form-phone-err').textContent})`));
await ev(`document.getElementById('admission-form').elements.phone.value='0300-1234567'`);
await ev(`document.querySelector('#admission-form button[type=submit]').click()`);
out.goodSubmit = JSON.parse(await ev(`JSON.stringify({opened: window.__opened, status: document.querySelector('#admission-form .form-status').textContent})`));
out.emailUrl = await ev(`ASKHIA_FORMS.emailUrl(document.getElementById('admission-form'))`);

await go('contact.html');
await ev(`(()=>{const f=document.getElementById('contact-form'); f.elements.name.value='Test Person'; f.elements.phone.value='0321 7654321'; f.elements.message.value='Question about admission';})()`);
await ev(`document.querySelector('#contact-form button[type=submit]').click()`);
out.contactSubmit = JSON.parse(await ev(`JSON.stringify({opened: window.__opened})`));

// gallery
await go('gallery.html');
const gal = {};
for (const f of ['Events','Activities','Sports','Exhibitions','All']) {
  await ev(`document.querySelector('.filter[data-filter="${f}"]').click()`);
  gal[f] = await ev(`[...document.querySelectorAll('.gallery-item')].filter(i=>!i.hidden).length`);
}
await ev(`document.querySelector('.gallery-btn').click()`); await sleep(300);
gal.lightboxOpen = await ev(`document.getElementById('lightbox').open`);
gal.lightboxCaption = await ev(`document.getElementById('lightbox-caption').textContent`);
await ev(`document.querySelector('.lightbox-close').click()`); await sleep(200);
gal.lightboxClosed = await ev(`!document.getElementById('lightbox').open`);
out.gallery = gal;

// mobile menu
await go('', 390);
await ev(`document.querySelector('.nav-toggle').click()`);
out.menuOpen = await ev(`document.querySelector('.nav-toggle').getAttribute('aria-expanded') + ' ' + getComputedStyle(document.getElementById('site-nav')).display`);
const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync('/workspace/askhia-shots/mobile-menu-open-390.png', Buffer.from(shot.result.data, 'base64'));
out.menuOverflow = await ev(`document.documentElement.scrollWidth`);
await ev(`document.querySelector('.nav-toggle').click()`);
out.menuClosed = await ev(`document.querySelector('.nav-toggle').getAttribute('aria-expanded')`);

// notices
await go('notices.html');
out.notices = await ev(`document.querySelectorAll('.notice').length + ' notices, ' + document.querySelectorAll('.badge-sample').length + ' sample badges'`);
console.log(JSON.stringify(out, null, 1));
ws.close(); chrome.kill();
