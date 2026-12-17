// Apixius – interactions
const header = document.getElementById('header');
const burger = document.getElementById('burger');
const nav = document.getElementById('nav');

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

// Apparition des éléments au défilement
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 0.08 + 's';
  io.observe(el);
});

document.getElementById('year').textContent = new Date().getFullYear();
