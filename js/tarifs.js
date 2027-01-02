// Apixius – page Tarifs : bascule mensuel / annuel et simulateur hôtel
let period = 'month';
const fmt = n => n.toLocaleString('fr-FR').replace(/\u202f|\u00a0/g, APIX_LANG === 'ar' ? '\u202f' : ' ') + T(' DH');

document.querySelectorAll('.billing__btn').forEach(btn => btn.addEventListener('click', () => {
  period = btn.dataset.period;
  document.querySelectorAll('.billing__btn').forEach(b => b.classList.toggle('is-active', b === btn));
  document.querySelectorAll('[data-month][data-year]').forEach(el => {
    el.textContent = el.dataset[period];
    el.classList.remove('flip'); void el.offsetWidth; el.classList.add('flip');
  });
  updateCalc();
}));

// Tarifs ApixStay : définis dans _src/gen/tarifs.py (window.APIX_HOTEL)
const HOTEL = window.APIX_HOTEL || { tiers: [[15, 490], [40, 990], [80, 1690]], resto: 419 };
const rooms = document.getElementById('rooms');
const resto = document.getElementById('resto');
function updateCalc() {
  if (!rooms) return;
  const n = +rooms.value, k = period === 'year' ? 10 : 1;
  const tier = HOTEL.tiers.find(([max]) => n <= max);
  const lines = [];
  if (tier) {
    const i = HOTEL.tiers.indexOf(tier);
    const from = i ? HOTEL.tiers[i - 1][0] + 1 : 1;
    lines.push([`ApixStay, ${from === 1 ? T('jusqu’à') : T('de') + ' ' + from + ' ' + T('à')} ${tier[0]} ${T('chambres')}`, tier[1] * k]);
  }
  if (resto.checked) lines.push([T('Pack Restaurant (−30 %)'), HOTEL.resto * k]);
  document.getElementById('roomsOut').textContent = n + (tier ? '' : '+');
  document.getElementById('calcLines').innerHTML = (tier ? '' : `<div><span>${T('Plus de')} ${HOTEL.tiers.at(-1)[0]} ${T('chambres')}</span><b>${T('Sur devis')}</b></div>`) +
    lines.map(([l, v]) => `<div><span>${l}</span><b>${fmt(v)}</b></div>`).join('');
  document.getElementById('calcTotal').textContent = tier ? fmt(lines.reduce((s, [, v]) => s + v, 0)) : T('Sur devis');
  document.getElementById('calcPer').textContent = !tier ? '' : period === 'year' ? T('HT / an') : T('HT / mois');
  rooms.style.setProperty('--p', ((n - rooms.min) / (rooms.max - rooms.min) * 100) + '%');
}
if (rooms) { rooms.addEventListener('input', updateCalc); resto.addEventListener('change', updateCalc); updateCalc(); }
