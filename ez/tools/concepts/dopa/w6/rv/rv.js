// The Feed release films (2026-11-30): shared engine. Every app pixel is the live site (w6/rv/site -> the deployed build) in iframes,
// re-rasterized at its on-screen scale, so type and icons stay vector-crisp. A "card" is one real post, clipped out of its own iframe.
// Contract with render.js: window.READY = 1, window.R(t) draws time t, window.CUES, window.MUSIC, window.DUR.
const RV = {};
RV.cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
RV.seg = (t, a, b) => RV.cl((t - a) / (b - a));
RV.lerp = (a, b, k) => a + (b - a) * k;
RV.eo = k => 1 - Math.pow(1 - k, 4);                     // ease out quart
RV.eio = k => k < .5 ? 8 * k ** 4 : 1 - Math.pow(-2 * k + 2, 4) / 2;
RV.back = k => { const c = 1.45; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2) };
// a critically damped-looking spring from rest (no overshoot past 1.6%)
RV.spr = k => k <= 0 ? 0 : k >= 1 ? 1 : 1 - Math.exp(-6.5 * k) * (1 + 6.5 * k) + 0.0;
RV.$ = s => document.querySelector(s);
RV.el = (tag, cls, html, par) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; (par || document.body).appendChild(e); return e };
const SITE = 'site/index.html';
const KILL = '*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}html{scrollbar-width:none}::-webkit-scrollbar{display:none}';
// one live-site frame: w x h CSS px, at a route; resolves once fonts and the site's own scripts have settled
RV.frame = (par, w, h, route = 'feed') => new Promise(res => {
  const f = document.createElement('iframe'); f.src = SITE + '#' + route; f.width = w; f.height = h;
  f.style.cssText = `border:0;display:block;width:${w}px;height:${h}px;background:#050505`; f.setAttribute('scrolling', 'no');
  f.onload = async () => { const d = f.contentDocument; await d.fonts.ready; await new Promise(r => setTimeout(r, 3200));
    const s = d.createElement('style'); s.textContent = KILL + (RV.NOBF ? '*,*::before,*::after{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}' : ''); d.head.appendChild(s);
    res({ f, d, w: f.contentWindow }) };
  par.appendChild(f) });
RV.filter = (fr, m) => { const c = fr.d.querySelector(`[data-fm="${m}"]`); if (c && !c.classList.contains('on') && fr.fm !== m) { c.click(); fr.fm = m } };
RV.sort = (fr, s) => { if (fr.fs === s) return; const c = fr.d.querySelector(`[data-fs="${s}"]`); if (c) { c.click(); fr.fs = s } };
RV.post = (fr, name, co) => [...fr.d.querySelectorAll('.fp')].find(p => p.querySelector('.fp-n')?.textContent === name && p.querySelector('.fp-co')?.title === co);
RV.abs = (fr, e) => { const q = e.getBoundingClientRect(); return { x: q.left + fr.w.scrollX, y: q.top + fr.w.scrollY, w: q.width, h: q.height } };
// a card: one real post at 1x CSS size (358 wide), clipped from its own frame; move and scale the returned box
RV.card = async (par, name, co, opt = {}) => {
  const box = RV.el('div', 'rvc', null, par); const inner = RV.el('div', 'rvci', null, box);
  const fr = await RV.frame(inner, 390, 900); RV.filter(fr, opt.filter || 'all'); await new Promise(r => setTimeout(r, 400));
  const p = RV.post(fr, name, co); if (!p) throw new Error('no post ' + name + ' ' + co);
  const a = RV.abs(fr, p); fr.w.scrollTo(0, a.y - 300); const b = p.getBoundingClientRect();
  box.style.width = b.width + 'px'; box.style.height = b.height + 'px'; box.style.borderRadius = getComputedStyle(p).borderRadius;
  inner.style.left = -b.left + 'px'; inner.style.top = -b.top + 'px'; fr.post = p; box.fr = fr; box.W = b.width; box.H = b.height; return box };
// place a box: centre (cx, cy) in the 1080x1350 frame, scale s, opacity o, rotation r deg, extra css
RV.put = (e, cx, cy, s = 1, o = 1, r = 0) => { e.style.transform = `translate(${cx - e.W / 2}px,${cy - e.H / 2}px) rotate(${r}deg) scale(${s})`; e.style.opacity = o; e.style.visibility = o <= .001 ? 'hidden' : 'visible' };
// headline words: lines of up to ~5 words; {g x} green, {r x} red, {y x} gold. Each word rises in on its own, 70 ms apart.
RV.words = (par, cls) => { const e = RV.el('div', 'rvw ' + (cls || ''), '', par); e.set = (txt) => { if (e.txt === txt) return; e.txt = txt;
  let i = 0; e.innerHTML = txt.split('/').map(l => '<div class="ln">' + l.trim().replace(/\{([gry]) ([^}]+)\}/g, (_, c, w) => w.split(' ').map(x => `\u0001${c}${x}`).join(' ')).split(' ').map(w => {
    const c = w[0] === '\u0001' ? w[1] : ''; const x = c ? w.slice(2) : w; return `<span class="wd ${c}" style="--i:${i++}"><span>${x}</span></span>` }).join(' ') + '</div>').join(''); e.n = i };
  // k: 0..1 entry progress over 0.55 s per word; out: 0..1 exit
  e.at = (t, t0, t1) => { const ws = e.querySelectorAll('.wd > span'); ws.forEach((w, j) => { const a = RV.eo(RV.seg(t, t0 + j * .07, t0 + j * .07 + .55)); const z = t1 == null ? 0 : RV.eio(RV.seg(t, t1, t1 + .35));
    w.style.transform = `translateY(${(1 - a) * 105 - z * 0}%)`; w.style.opacity = Math.min(a * 1.4, 1 - z); w.style.filter = z > 0 ? `blur(${z * 8}px)` : '' }) }; return e };
RV.tap = par => { const e = RV.el('div', 'rvtap', '<i></i><b></b>', par); e.at = (x, y, k) => { // k: -1 hidden; 0..1 the press (in, down at .35, ring out)
  if (k < 0 || k > 1) { e.style.opacity = 0; return } const inn = RV.seg(k, 0, .3), dn = RV.seg(k, .3, .45), up = RV.seg(k, .45, .7), out = RV.seg(k, .75, 1);
  e.style.opacity = RV.eo(inn) * (1 - out); e.style.transform = `translate(${x}px,${y}px) scale(${1 - .18 * dn + .18 * up})`;
  e.querySelector('b').style.transform = `scale(${1 + 1.6 * RV.eo(up)})`; e.querySelector('b').style.opacity = up > 0 ? .8 * (1 - up) : 0 }; return e };
RV.bug = par => RV.el('div', 'rvbug', `<img src="logo.svg"><b>Earnings Zeason</b>`, par);
RV.CSS = `
html,body{margin:0;width:1080px;height:1350px;overflow:hidden;background:#050505;color:#f8f0d9;-webkit-font-smoothing:antialiased}
.rvc{position:absolute;left:0;top:0;overflow:hidden;transform-origin:50% 50%;will-change:transform;isolation:isolate}
.rvci{position:absolute}
.rvw{position:absolute;left:0;right:0;text-align:center;font:italic 900 92px/1.02 Kanit,'Inter',sans-serif;letter-spacing:-.025em;color:#f8f0d9}
.rvw .ln{white-space:nowrap}
.rvw .wd{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .06em}
.rvw .wd>span{display:inline-block;will-change:transform}
.rvw .g>span{color:#03c870}.rvw .r>span{color:#ff3a31}.rvw .y>span{color:#fdbc2a}
.rvtap{position:absolute;left:-30px;top:-30px;width:60px;height:60px;pointer-events:none;z-index:80;opacity:0}
.rvtap i{position:absolute;inset:0;border-radius:50%;background:rgba(255,255,255,.88);box-shadow:0 6px 24px rgba(0,0,0,.45),inset 0 0 0 1.5px rgba(255,255,255,.95)}
.rvtap b{position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 3px rgba(255,255,255,.9)}
.rvbug{position:absolute;left:44px;top:44px;display:flex;align-items:center;gap:16px;z-index:90}
.rvbug img{width:64px;height:64px}.rvbug b{font:800 30px/1 Inter;letter-spacing:-.01em;color:#f8f0d9}
#grain{position:absolute;inset:-50%;z-index:95;pointer-events:none;opacity:.05;mix-blend-mode:overlay;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
`;
RV.init = () => { const s = document.createElement('style'); s.textContent = RV.CSS; document.head.appendChild(s);
  const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Kanit:ital,wght@1,800;1,900&family=Inter:wght@500;700;800&family=Geist+Mono:wght@500;700&display=block'; document.head.appendChild(l) };
RV.grain = par => RV.el('div', '', null, par).id = 'grain';
RV.ready = async (fonts) => { await Promise.all(fonts.map(f => document.fonts.load(f))); await document.fonts.ready };
// any element of the live site, clipped from its own frame: find(doc) returns the element
RV.clip = async (par, route, find, fw = 430, rad = 20) => {
  const box = RV.el('div', 'rvc', null, par); const inner = RV.el('div', 'rvci', null, box);
  const fr = await RV.frame(inner, fw, 1000, route); const p = find(fr.d); if (!p) throw new Error('clip: nothing found on ' + route);
  const a = RV.abs(fr, p); fr.w.scrollTo(0, a.y - 300); const b = p.getBoundingClientRect();
  box.style.width = b.width + 'px'; box.style.height = b.height + 'px'; box.style.borderRadius = rad + 'px';
  inner.style.left = -b.left + 'px'; inner.style.top = -b.top + 'px'; box.fr = fr; box.W = b.width; box.H = b.height; return box };
