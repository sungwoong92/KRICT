// Cursor laser: a focused spot with a short fading scan track. Mouse/trackpad only; off for reduced motion.
(() => {
  if (!matchMedia('(pointer:fine)').matches || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  cv.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9999';
  document.body.appendChild(cv);
  const g = cv.getContext('2d');
  let W = 0, H = 0, dpr = 1;
  const size = () => { dpr = Math.min(2, devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); };
  size(); addEventListener('resize', size);
  const dark = () => matchMedia('(prefers-color-scheme: dark)').matches;
  const trail = []; const sparks = []; let x = -99, y = -99, on = false, raf = 0, last = 0;
  const kick = () => { if (!raf) raf = requestAnimationFrame(draw); };
  addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; x = e.clientX; y = e.clientY; on = true; trail.push({ x, y, t: performance.now() }); kick(); }, { passive: true });
  addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; for (let i = 0; i < 14; i++) { const a = Math.random() * 6.283, v = 1.2 + Math.random() * 2.6; sparks.push({ x: e.clientX, y: e.clientY, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 1, life: 1 }); } kick(); }, { passive: true });
  document.addEventListener('mouseleave', () => { on = false; kick(); });
  function draw(now) {
    raf = 0; g.clearRect(0, 0, W, H);
    const D = dark(), V = D ? '157,134,255' : '75,34,232', O = '242,84,27';
    while (trail.length && now - trail[0].t > 380) trail.shift();
    // scan track: tapered line, purple fading to nothing
    for (let i = 1; i < trail.length; i++) {
      const a = trail[i - 1], b = trail[i], k = 1 - (now - b.t) / 380;
      g.strokeStyle = `rgba(${V},${(D ? .55 : .35) * k})`; g.lineWidth = 1 + 3.5 * k; g.lineCap = 'round';
      g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke();
    }
    if (on) {
      const halo = g.createRadialGradient(x, y, 0, x, y, 46);
      halo.addColorStop(0, `rgba(${V},${D ? .32 : .18})`); halo.addColorStop(1, `rgba(${V},0)`);
      g.fillStyle = halo; g.beginPath(); g.arc(x, y, 46, 0, 6.283); g.fill();
      const hot = g.createRadialGradient(x, y, 0, x, y, 9);
      hot.addColorStop(0, 'rgba(255,255,255,.95)'); hot.addColorStop(.35, `rgba(${O},.85)`); hot.addColorStop(1, `rgba(${O},0)`);
      g.fillStyle = hot; g.beginPath(); g.arc(x, y, 9, 0, 6.283); g.fill();
    }
    for (let i = sparks.length - 1; i >= 0; i--) {
      const s = sparks[i]; s.x += s.vx; s.y += s.vy; s.vy += .08; s.life -= .035;
      if (s.life <= 0) { sparks.splice(i, 1); continue; }
      g.fillStyle = `rgba(${i % 3 ? O : '255,214,160'},${s.life})`; g.beginPath(); g.arc(s.x, s.y, 1.6 * s.life + .4, 0, 6.283); g.fill();
    }
    if (trail.length || sparks.length || (on && now - last < 60)) { raf = requestAnimationFrame(draw); }
    last = trail.length ? now : last;
  }
})();
