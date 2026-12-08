const { chromium } = require('playwright');
const file = process.argv[2], outdir = process.argv[3], tag = process.argv[4] || 'r';
(async () => {
  const b = await chromium.launch();
  for (const W of [1280, 400]) {
    const ctx = await b.newContext({ viewport: { width: W, height: W === 1280 ? 800 : 860 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ': ' + m.text()); });
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('requestfailed', r => errs.push('reqfail: ' + r.url()));
    await p.goto('file://' + file, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(1200);
    const r = await p.evaluate(() => {
      const de = document.documentElement;
      const small = [];
      const seen = new Set();
      // HTML text
      const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n;
      while ((n = tw.nextNode())) {
        if (!n.textContent.trim()) continue;
        const el = n.parentElement; if (!el) continue;
        if (el.closest('svg')) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const rect = el.getBoundingClientRect(); if (!rect.width) continue;
        const fs = parseFloat(cs.fontSize);
        if (fs < 13) { const k = 'H:' + el.tagName + ':' + n.textContent.trim().slice(0, 30); if (!seen.has(k)) { seen.add(k); small.push(k + ' ' + fs); } }
      }
      // SVG text (tamaño efectivo)
      for (const t of document.querySelectorAll('text, tspan')) {
        if (t.tagName==='text' && t.querySelector('tspan')) continue;
        if (t.closest('symbol') && !t.closest('svg.art, svg[viewBox]')) {}
        const box = t.getBoundingClientRect(); if (!box.width || !box.height) continue;
        // escala efectiva
        let m = t.getScreenCTM(); if (!m) continue;
        const sc = Math.hypot(m.a, m.b);
        const fs = parseFloat(getComputedStyle(t).fontSize) * sc;
        if (fs < 13 && t.textContent.trim()) { const host=t.closest('figure,section,.phone,li,.wall');const k = 'S:' + t.textContent.trim().slice(0, 28)+'@'+(host?(host.className||host.id||host.tagName):'?'); if (!seen.has(k)) { seen.add(k); small.push(k + ' ' + fs.toFixed(1)); } }
      }
      const hero = document.querySelector(innerWidth >= 720 ? '.hero-d' : '.hero-m').getBoundingClientRect();
      const vis = Math.max(0, Math.min(hero.bottom, innerHeight) - Math.max(hero.top, 0)) * hero.width;
      return { sw: de.scrollWidth, iw: innerWidth, small, heroPct: (100 * vis / (innerWidth * innerHeight)).toFixed(1), h: de.scrollHeight };
    });
    console.log(W, JSON.stringify({ sw: r.sw, iw: r.iw, heroPct: r.heroPct, h: r.h }), 'errs:', errs.length ? errs : 'none');
    console.log('small text (' + r.small.length + '):', r.small.slice(0, 40).join(' | '));
    await p.screenshot({ path: `${outdir}/${tag}_${W}_00_primera-pantalla.png` });
    const secs = [['cover', 'header.cover'], ['c-post', '#c .duo'], ['c-carrusel', '.car-wrap'], ['c-historias', '.stories'], ['c-reel', '.reel-band'], ['c-difusion', '.wa-duo'],
      ['a', '#a'], ['b', '#b'], ['personas', '#personas'], ['qr', '#qr'], ['ficha', '#ficha'], ['logo-pendientes', '#logo']];
    let k = 1;
    for (const [name, sel] of secs) {
      const el = await p.$(sel); if (!el) { console.log('missing', sel); continue; }
      await el.screenshot({ path: `${outdir}/${tag}_${W}_${String(k).padStart(2, '0')}_${name}.png` }); k++;
    }
    await ctx.close();
  }
  await b.close();
})();
