// Autonomy stack portfolio: hero field + project connection map.
// Every project card and link works without JavaScript; this only adds the visuals.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- hero: a formation crossing a contour field ---------- */
  const cv = document.getElementById('hero-canvas');
  if (cv) {
    const cx = cv.getContext('2d');
    let W = 0, H = 0, dpr = 1, contours = [];
    const hills = Array.from({ length: 11 }, (_, i) => ({
      x: (Math.sin(i * 12.9898) * 43758.5453 % 1 + 1) % 1, y: (Math.sin(i * 78.233) * 12345.678 % 1 + 1) % 1,
      s: 0.08 + ((i * 37) % 11) / 60, a: 0.4 + ((i * 53) % 7) / 10,
    }));
    const field = (x, y) => hills.reduce((v, h) => v + h.a * Math.exp(-((x - h.x) ** 2 + (y - h.y) ** 2) / (2 * h.s * h.s)), 0);
    function buildContours() {
      contours = [];
      const g = 6, nx = Math.ceil(W / g), ny = Math.ceil(H / g);
      const F = [];
      for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) F.push(field(i * g / W, j * g / H * (H / W) + 0.15));
      for (let k = 1; k <= 12; k++) {
        const lv = k * 0.12, p = new Path2D();
        for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
          const a = F[j * (nx + 1) + i], b = F[j * (nx + 1) + i + 1], c = F[(j + 1) * (nx + 1) + i + 1], d = F[(j + 1) * (nx + 1) + i];
          const x = i * g, y = j * g, pts = [];
          if ((a > lv) !== (b > lv)) pts.push([x + g * (lv - a) / (b - a), y]);
          if ((b > lv) !== (c > lv)) pts.push([x + g, y + g * (lv - b) / (c - b)]);
          if ((c > lv) !== (d > lv)) pts.push([x + g * (lv - d) / (c - d), y + g]);
          if ((d > lv) !== (a > lv)) pts.push([x, y + g * (lv - a) / (d - a)]);
          if (pts.length >= 2) { p.moveTo(...pts[0]); p.lineTo(...pts[1]); }
          if (pts.length === 4) { p.moveTo(...pts[2]); p.lineTo(...pts[3]); }
        }
        contours.push({ p, major: k % 4 === 0 });
      }
    }
    function resize() {
      dpr = Math.min(2, devicePixelRatio || 1);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * dpr; cv.height = H * dpr;
      buildContours();
      if (reduce) draw(6);
    }
    const COLS = ['#d9bf86', '#c79a85', '#c9bf8a', '#9fbf8f', '#87bfae', '#8eb2dc', '#a79bd0', '#c495c0', '#cf93a3'];
    // formation slots, cycled: ring -> V -> line -> diamond
    const shapes = [
      i => [Math.cos(i / 9 * 6.283) * 1.1, Math.sin(i / 9 * 6.283) * 1.1],
      i => i === 0 ? [1.2, 0] : [1.2 - Math.ceil(i / 2) * 0.55, (i % 2 ? -1 : 1) * Math.ceil(i / 2) * 0.42],
      i => [0, (i - 4) * 0.42],
      i => { const gx = i % 3 - 1, gy = Math.floor(i / 3) - 1; return [(gx - gy) * 0.5, (gx + gy) * 0.5]; },
    ];
    const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
    function slot(i, t) {
      const per = 4.5, k = Math.floor(t / per), f = ease(Math.min(1, (t % per) / 1.4));
      const m = ((k % 4) + 4) % 4, a = shapes[m](i), b = shapes[(m + 1) % 4](i);
      return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
    }
    function pos(i, t) {
      const c = [W * (W > 900 ? 0.8 : 0.72) + W * 0.05 * Math.sin(t * 0.07), H * (0.3 + 0.08 * Math.sin(t * 0.11 + 1))];
      const s = slot(i, t), sc = Math.min(W, H) * (W > 900 ? 0.13 : 0.09);
      return [c[0] + s[0] * sc + Math.sin(t * 1.3 + i) * 2, c[1] + s[1] * sc + Math.cos(t * 1.1 + i) * 2];
    }
    function draw(t) {
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      cx.fillStyle = '#13110e'; cx.fillRect(0, 0, W, H);
      for (const c of contours) { cx.strokeStyle = c.major ? 'rgba(150,140,120,.32)' : 'rgba(120,112,98,.2)'; cx.lineWidth = 1; cx.stroke(c.p); }
      for (let i = 0; i < 9; i++) {
        cx.strokeStyle = COLS[i]; cx.lineWidth = 1.3;
        for (let k = 0; k < 22; k++) {
          const a = pos(i, t - k * 0.08), b = pos(i, t - (k + 1) * 0.08);
          cx.globalAlpha = (1 - k / 22) * 0.45; cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke();
        }
        cx.globalAlpha = 1;
        const [x, y] = pos(i, t), n = pos(i, t + 0.05), h = Math.atan2(n[1] - y, n[0] - x);
        cx.save(); cx.translate(x, y); cx.rotate(h); cx.scale(8, 8); cx.fillStyle = COLS[i];
        cx.beginPath(); cx.moveTo(1.5, 0); cx.lineTo(-1, .95); cx.lineTo(-.45, 0); cx.lineTo(-1, -.95); cx.closePath(); cx.fill(); cx.restore();
        if (i === 0) {
          cx.strokeStyle = '#d9bf86'; cx.lineWidth = 1; cx.beginPath();
          for (const [sx, sy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { cx.moveTo(x + sx * 22, y + sy * 14); cx.lineTo(x + sx * 22, y + sy * 22); cx.lineTo(x + sx * 14, y + sy * 22); }
          cx.stroke();
        }
      }
    }
    resize(); addEventListener('resize', resize);
    if (!reduce) {
      let visible = true;
      new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(cv);
      const t0 = performance.now();
      const loop = now => { if (visible && !document.hidden) draw((now - t0) / 1000); requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
    }
  }

  /* ---------- hero themes ---------- */
  const hero = document.querySelector('.hero');
  if (hero) {
    const slides = [...hero.querySelectorAll('.slide')];
    const dots = [...hero.querySelectorAll('.dots button')];
    let cur = 0, timer = null;
    const show = i => {
      cur = (i + slides.length) % slides.length;
      slides.forEach((s, k) => { s.classList.toggle('is-on', k === cur); s.setAttribute('aria-hidden', String(k !== cur)); });
      dots.forEach((d, k) => d.setAttribute('aria-selected', String(k === cur)));
      hero.className = hero.className.replace(/\btheme-ctl-\S+/g, '').trim() + ' theme-ctl-' + slides[cur].dataset.theme;
    };
    const arm = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => show(cur + 1), 7000); };
    dots.forEach((d, k) => d.addEventListener('click', () => { show(k); arm(); }));
    hero.querySelectorAll('.arrow').forEach(b => b.addEventListener('click', () => { show(cur + Number(b.dataset.step)); arm(); }));
    hero.addEventListener('mouseenter', () => clearInterval(timer));
    hero.addEventListener('mouseleave', arm);
    hero.addEventListener('focusin', () => clearInterval(timer));
    show(0); arm();
    // keep the reticle on the aircraft: it sits at 74.1% / 50% of the photo, which is object-fit: cover at 70% 50%
    const img = hero.querySelector('.theme-kestral .slide-bg img'), ret = hero.querySelector('.reticle');
    const place = () => {
      if (!img || !ret || !img.naturalWidth) return;
      const W = img.clientWidth, H = img.clientHeight, s = Math.max(W / img.naturalWidth, H / img.naturalHeight);
      const w = img.naturalWidth * s, h = img.naturalHeight * s;
      const ox = (W - w) * 0.70, oy = (H - h) * 0.5;
      ret.style.left = (ox + w * 0.741) + 'px'; ret.style.top = (oy + h * 0.5) + 'px';
    };
    img && (img.complete ? place() : img.addEventListener('load', place));
    addEventListener('resize', place);
  }

  /* ---------- connection map ---------- */
  const host = document.getElementById('graph');
  const dataEl = document.getElementById('graph-data');
  if (host && dataEl) {
    const G = JSON.parse(dataEl.textContent);
    const NS = 'http://www.w3.org/2000/svg';
    const VW = 1200, LH = 96, PADL = 230, PADR = 30, TOP = 20;
    const VH = TOP * 2 + LH * G.layers.length;
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', `0 0 ${VW} ${VH}`);
    svg.setAttribute('aria-hidden', 'false');
    const mk = (tag, attrs, parent = svg) => { const el = document.createElementNS(NS, tag); for (const k in attrs) el.setAttribute(k, attrs[k]); parent.appendChild(el); return el; };
    const P = {};
    const nb = {}; G.nodes.forEach(n => nb[n.id] = []); G.edges.forEach(([a, b]) => { nb[a].push(b); nb[b].push(a); });
    const order = {}; G.layers.forEach(([lid]) => { order[lid] = G.nodes.filter(n => n.layer === lid).map(n => n.id); });
    const rank = () => { const r = {}; for (const l in order) order[l].forEach((id, i) => r[id] = (i + 0.5) / order[l].length); return r; };
    for (let it = 0; it < 8; it++) { const r = rank(); for (const l in order) order[l].sort((a, b) => { const m = id => nb[id].length ? nb[id].reduce((s, q) => s + r[q], 0) / nb[id].length : r[id]; return m(a) - m(b); }); }
    G.layers.forEach(([lid, title], li) => {
      const y = TOP + li * LH;
      if (li) mk('line', { x1: 20, x2: VW - 20, y1: y, y2: y, class: 'lane' });
      mk('text', { x: 24, y: y + LH / 2 - 4, class: 'lane-num' }).textContent = '0' + (li + 1);
      mk('text', { x: 24, y: y + LH / 2 + 14, class: 'lane-label' }).textContent = title;
      const nodes = order[lid].map(id => G.nodes.find(n => n.id === id));
      const span = (VW - PADL - PADR) / nodes.length;
      nodes.forEach((n, i) => { P[n.id] = { x: PADL + span * (i + 0.5), y: y + LH / 2, n }; });
    });
    const eg = mk('g', {});
    const edges = G.edges.map(([a, b]) => {
      const A = P[a], B = P[b];
      const dy = B.y - A.y, cy = Math.abs(dy) < 1 ? -38 : 0;
      const d = Math.abs(dy) < 1
        ? `M${A.x},${A.y - 15} C${A.x},${A.y + cy} ${B.x},${B.y + cy} ${B.x},${B.y - 15}`
        : `M${A.x},${A.y} C${A.x},${A.y + dy * 0.5} ${B.x},${B.y - dy * 0.5} ${B.x},${B.y}`;
      return { a, b, el: mk('path', { d, class: 'edge' }, eg) };
    });
    const ng = mk('g', {});
    const DOT = { public: '#7fcfa9', private: '#d9bf86', page: '#8eb2dc', design: '#8eb2dc', flight: '#f0793a' };
    const nodeEls = {};
    for (const id in P) {
      const { x, y, n } = P[id];
      const g = mk('g', { class: 'node', tabindex: 0, role: 'link', 'aria-label': `${n.name}: jump to project` }, ng);
      const w = Math.max(96, n.name.length * 7.6 + 34);
      mk('rect', { x: x - w / 2, y: y - 15, width: w, height: 30 }, g);
      mk('circle', { cx: x - w / 2 + 12, cy: y, r: 3.5, fill: DOT[n.vis], class: 'dot' }, g);
      mk('text', { x: x - w / 2 + 22, y: y + 4.5 }, g).textContent = n.name;
      nodeEls[id] = g;
      const on = () => light(id), off = () => light(null), go = () => jump(id);
      g.addEventListener('mouseenter', on); g.addEventListener('mouseleave', off);
      g.addEventListener('focus', on); g.addEventListener('blur', off);
      g.addEventListener('click', go);
      g.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); go(); } });
    }
    host.appendChild(svg);
    function light(id) {
      host.classList.toggle('focus', !!id);
      for (const k in nodeEls) nodeEls[k].classList.remove('on', 'hot');
      edges.forEach(e => e.el.classList.remove('on'));
      if (!id) return;
      nodeEls[id].classList.add('on', 'hot');
      edges.forEach(e => { if (e.a === id || e.b === id) { e.el.classList.add('on'); nodeEls[e.a].classList.add('on'); nodeEls[e.b].classList.add('on'); } });
    }
    function jump(id) {
      const el = document.getElementById(id);
      if (!el) return;
      history.replaceState(null, '', '#' + id);
      el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      el.classList.add('flash'); setTimeout(() => el.classList.remove('flash'), 1600);
    }
    // chips: highlight the target card on arrival
    document.querySelectorAll('.chip[data-to]').forEach(c => c.addEventListener('click', ev => { ev.preventDefault(); jump(c.dataset.to); }));
  }
})();
