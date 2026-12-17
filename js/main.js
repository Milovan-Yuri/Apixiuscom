// Apixius – interactions
const header = document.getElementById('header');
const burger = document.getElementById('burger');
const nav = document.getElementById('nav');

if (header && burger && nav) {
  // En-tête qui devient blanc au défilement
  const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 40 || nav.classList.contains('open'));
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menu mobile
  burger.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', open);
    onScroll();
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open'); burger.classList.remove('open'); burger.setAttribute('aria-expanded', false); onScroll();
  }));
}

// Apparition des éléments au défilement
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 0.08 + 's';
  io.observe(el);
});

const year = document.getElementById('year');
if (year) year.textContent = new Date().getFullYear();

// ---------- Texte qui s'écrit dans le titre ----------
document.querySelectorAll('.typed').forEach(el => {
  const words = el.dataset.words.split('|');
  const out = el.querySelector('.typed__text');
  let w = 0, c = words[0].length, del = true;
  const tick = () => {
    const word = words[w];
    c += del ? -1 : 1;
    out.textContent = word.slice(0, c);
    let wait = del ? 45 : 85;
    if (!del && c === word.length) { del = true; wait = 2200; }
    else if (del && c === 0) { del = false; w = (w + 1) % words.length; wait = 300; }
    setTimeout(tick, wait);
  };
  setTimeout(tick, 2500);
});

// ---------- Particules reliées dans le hero ----------
const cvs = document.getElementById('particles');
if (cvs && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const ctx = cvs.getContext('2d');
  let W, H, pts = [];
  const resize = () => {
    const r = window.devicePixelRatio || 1;
    W = cvs.offsetWidth; H = cvs.offsetHeight;
    cvs.width = W * r; cvs.height = H * r; ctx.setTransform(r, 0, 0, r, 0, 0);
    const n = Math.min(70, Math.floor(W * H / 16000));
    pts = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .4, vy: (Math.random() - .5) * .4, r: Math.random() * 2 + 1 }));
  };
  const draw = () => {
    ctx.clearRect(0, 0, W, H);
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i];
      p.x += p.vx; p.y += p.vy;
      if (p.x < 0 || p.x > W) p.vx *= -1;
      if (p.y < 0 || p.y > H) p.vy *= -1;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fill();
      for (let j = i + 1; j < pts.length; j++) {
        const q = pts[j], d = Math.hypot(p.x - q.x, p.y - q.y);
        if (d < 130) { ctx.strokeStyle = `rgba(255,255,255,${.18 * (1 - d / 130)})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke(); }
      }
    }
    requestAnimationFrame(draw);
  };
  resize(); draw();
  window.addEventListener('resize', resize);
}

// ---------- Parallaxe des formes au mouvement de la souris ----------
const hero = document.querySelector('.hero');
if (hero) hero.addEventListener('mousemove', e => {
  const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
  hero.querySelectorAll('[data-depth]').forEach(s => {
    const d = parseFloat(s.dataset.depth) * 60;
    s.style.transform = `translate(${x * d}px, ${y * d}px)`;
  });
});

// ---------- Effet 3D sur les cartes ----------
if (matchMedia('(hover: hover)').matches) {
  document.querySelectorAll('.module, .plan').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      card.style.transform = `perspective(900px) rotateY(${x * 10}deg) rotateX(${-y * 10}deg) translateY(-8px)`;
    });
    card.addEventListener('mouseleave', () => { card.style.transform = ''; });
  });
}

// ---------- Compteurs animés ----------
const counters = new IntersectionObserver(entries => entries.forEach(e => {
  if (!e.isIntersecting) return;
  const el = e.target, end = +el.dataset.count, suf = el.dataset.suffix || '';
  const t0 = performance.now(), dur = 1600;
  const step = t => {
    const k = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
    el.textContent = v + suf;
    if (k < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
  counters.unobserve(el);
}), { threshold: .6 });
document.querySelectorAll('[data-count]').forEach(el => counters.observe(el));

// ---------- Bouton retour en haut ----------
const toTop = document.getElementById('toTop');
if (toTop) {
  window.addEventListener('scroll', () => toTop.classList.toggle('show', scrollY > 600), { passive: true });
  toTop.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' }); });
}
