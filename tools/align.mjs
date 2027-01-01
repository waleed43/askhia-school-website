import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [base, outDir, widthsArg] = process.argv.slice(2);
const widths = (widthsArg || '1024,1100,1280,1440,390').split(',').map(Number);
const pages = ['index','about','academics','why-choose','campuses','gallery','admissions','notices','parent-portal','contact'];
const port = 9351;
const chrome = spawn('google-chrome', ['--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars', '--remote-debugging-port=' + port, '--user-data-dir=/tmp/askhia-chrome-fix2', 'about:blank'], {stdio:'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i=0;i<50;i++){ try { targets = await (await fetch('http://127.0.0.1:' + port + '/json')).json(); break; } catch { await sleep(200);} }
const ws = new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pend=new Map(); const events=[];
ws.onmessage = m => { const d=JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id);} else events.push(d); };
const send=(method,params={})=>new Promise(r=>{const i=++id;pend.set(i,r);ws.send(JSON.stringify({id:i,method,params}));});
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
fs.mkdirSync(outDir, {recursive:true});
const measure = String.raw`(() => {
  const hdr = document.querySelector('.site-header .wrap');
  const hb = hdr.getBoundingClientRect();
  const cs = getComputedStyle(hdr);
  const hLeft = hb.left + parseFloat(cs.paddingLeft), hRight = hb.right - parseFloat(cs.paddingRight);
  const issues = [];
  const boxes = [];
  // every .wrap on the page (sections, header, footer)
  document.querySelectorAll('.wrap').forEach(w => {
    const r = w.getBoundingClientRect(); const s = getComputedStyle(w);
    const L = r.left + parseFloat(s.paddingLeft), R = r.right - parseFloat(s.paddingRight);
    const label = (w.closest('section,header,footer')?.className || w.parentElement.tagName) + ' .' + [...w.classList].join('.');
    boxes.push({label, L: +L.toFixed(1), R: +R.toFixed(1)});
    const narrow = w.classList.contains('narrow');
    if (!narrow && Math.abs(L - hLeft) > 2) issues.push(label + ' left ' + L.toFixed(1) + ' vs header ' + hLeft.toFixed(1));
    if (!narrow && Math.abs(R - hRight) > 2) issues.push(label + ' right ' + R.toFixed(1) + ' vs header ' + hRight.toFixed(1));
    if (narrow && (L < hLeft - 2 || R > hRight + 2 || Math.abs((L+R)/2 - (hLeft+hRight)/2) > 2)) issues.push(label + ' narrow not centred/inside');
    // grids: children should span from content left to content right (even fill)
    if (s.display === 'grid') {
      const kids = [...w.children].filter(k => getComputedStyle(k).display !== 'none');
      if (kids.length) {
        const kl = Math.min(...kids.map(k => k.getBoundingClientRect().left));
        const kr = Math.max(...kids.map(k => k.getBoundingClientRect().right));
        if (Math.abs(kl - L) > 2 || Math.abs(kr - R) > 2) issues.push(label + ' grid children span ' + kl.toFixed(1) + '-' + kr.toFixed(1) + ' vs box ' + L.toFixed(1) + '-' + R.toFixed(1));
      }
    }
    // nested grids inside wrap
    w.querySelectorAll('.grid, .gallery-grid, .form-grid, .split, .activity-preview').forEach(g => {
      const gr = g.getBoundingClientRect();
      if (gr.left < L - 2 || gr.right > R + 2) issues.push(label + ' nested ' + g.className + ' outside wrap');
    });
  });
  // sections without a wrap
  document.querySelectorAll('main section').forEach(sec => { if (!sec.querySelector('.wrap')) issues.push('section without wrap: ' + sec.className); });
  // anything sticking out horizontally
  const vw = document.documentElement.clientWidth;
  document.querySelectorAll('body *').forEach(el => {
    const s = getComputedStyle(el); if (s.position === 'fixed' || s.display === 'none') return;
    if (el.closest('.sr-only, .skip-link, dialog')) return;
    const r = el.getBoundingClientRect();
    if (r.width > 0 && (r.right > vw + 1 || r.left < -1)) issues.push('sticks out: ' + el.tagName + '.' + el.className + ' ' + r.left.toFixed(0) + '-' + r.right.toFixed(0));
  });
  // logo overlap check: name right edge vs sub left edge
  const name = document.querySelector('.brand-name'), sub = document.querySelector('.brand-sub'), badge = document.querySelector('.brand-badge'), text = document.querySelector('.brand-text');
  let logo = null;
  if (name) {
    const n = name.getBoundingClientRect(), sb = sub.getBoundingClientRect(), bd = badge.getBoundingClientRect(), tx = text.getBoundingClientRect();
    const nav = document.querySelector('.site-nav'); const navVisible = getComputedStyle(nav).display !== 'none' && getComputedStyle(nav).position === 'static';
    const toggle = document.querySelector('.nav-toggle'); const tb = toggle.getBoundingClientRect();
    const stacked = sb.top >= n.bottom - 1;
    const gapNameSub = stacked ? null : sb.left - n.right;
    const gapTextBadge = bd.left - tx.right;
    const rightLimit = navVisible ? nav.getBoundingClientRect().left : tb.left;
    logo = { nameRight: +n.right.toFixed(1), subLeft: +sb.left.toFixed(1), stacked, gapNameSub: gapNameSub === null ? null : +gapNameSub.toFixed(1), gapTextBadge: +gapTextBadge.toFixed(1), badgeRight: +bd.right.toFixed(1), nextLeft: +rightLimit.toFixed(1), navDesktop: navVisible };
    if (!stacked && gapNameSub < 2) issues.push('logo name overlaps sub');
    if (gapTextBadge < 2) issues.push('logo text overlaps badge');
    if (bd.right > rightLimit - 4) issues.push('logo overlaps nav/menu button');
    if (navVisible) {
      const links = [...nav.querySelectorAll('a')].filter(a => getComputedStyle(a).display !== 'none');
      const tops = new Set(links.map(a => Math.round(a.getBoundingClientRect().top)));
      if (tops.size > 1) issues.push('desktop nav wraps');
      if (nav.getBoundingClientRect().right > vw) issues.push('desktop nav overflows');
    }
  } else {
    const img = document.querySelector('.brand img');
    logo = { img: true };
  }
  return JSON.stringify({ hLeft: +hLeft.toFixed(1), hRight: +hRight.toFixed(1), sw: document.documentElement.scrollWidth, cw: vw, issues, logo, boxes: boxes.length });
})()`;
const summary = {};
for (const w of widths) {
  summary[w] = { pages: 0, issues: [], maxLeftDiff: 0 };
  for (const p of pages) {
    events.length = 0;
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: w < 600 ? 844 : 800, deviceScaleFactor: 1, mobile: w < 600 });
    await send('Page.navigate', { url: base + (p === 'index' ? '' : p + '.html') });
    await sleep(900);
    await send('Runtime.evaluate', { awaitPromise: true, expression: '(async()=>{const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}window.scrollTo(0,0);await Promise.all([...document.images].map(i=>Promise.race([i.decode().catch(()=>{}), new Promise(r=>setTimeout(r,1500))])));})()' });
    const ev = await send('Runtime.evaluate', { returnByValue: true, expression: measure });
    const info = JSON.parse(ev.result.result.value);
    const errs = events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Log.entryAdded' && e.params.entry.level === 'error')).map(e => e.params.exceptionDetails?.text || e.params.entry?.text);
    summary[w].pages++;
    if (info.sw > info.cw) summary[w].issues.push(p + ': horizontal overflow ' + info.sw);
    info.issues.forEach(i => summary[w].issues.push(p + ': ' + i));
    if (errs.length) summary[w].issues.push(p + ': console ' + errs.join(' | '));
    if (p === 'about') summary[w].aboutLogo = info.logo;
    if ([1024,1100,1440,390].includes(w) || w === 1280) {
      const h = await send('Runtime.evaluate', { returnByValue: true, expression: 'document.documentElement.scrollHeight' });
      const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: h.result.result.value, scale: 1 } });
      const label = w === 390 ? 'mobile-390' : 'desktop-' + w;
      fs.writeFileSync(outDir + '/' + (p === 'index' ? 'home' : p) + '-' + label + '.png', Buffer.from(shot.result.data, 'base64'));
      // viewport top for header/logo
      const top = w > 0 ? {result:{data:''}} : await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: w < 600 ? 844 : 800, scale: 1 } });
      fs.mkdirSync(outDir + '/viewport', {recursive:true});
      
    }
  }
}
console.log(JSON.stringify(summary, null, 1));
ws.close(); chrome.kill();
