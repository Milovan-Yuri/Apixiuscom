// Apixius – page Tarifs : bascule mensuel / annuel et simulateur hôtel
let period = 'month';
const fmt = n => n.toLocaleString('fr-FR').replace(/\u202f|\u00a0/g, ' ') + ' DH';

document.querySelectorAll('.billing__btn').forEach(btn => btn.addEventListener('click', () => {
  period = btn.dataset.period;
  document.querySelectorAll('.billing__btn').forEach(b => b.classList.toggle('is-active', b === btn));
  document.querySelectorAll('[data-month][data-year]').forEach(el => {
    el.textContent = el.dataset[period];
    el.classList.remove('flip'); void el.offsetWidth; el.classList.add('flip');
  });
  updateCalc();
}));

// Tarifs du pack Hôtel (à ajuster ici si les prix changent)
const HOTEL = { base: 399, included: 10, perRoom: 35, resto: 249 };
const rooms = document.getElementById('rooms');
const resto = document.getElementById('resto');
function updateCalc() {
  if (!rooms) return;
  const n = +rooms.value, k = period === 'year' ? 10 : 1;
  const extra = Math.max(0, n - HOTEL.included);
  const lines = [[`Pack Hôtel (jusqu'à ${HOTEL.included} chambres)`, HOTEL.base * k]];
  if (extra) lines.push([`${extra} chambre${extra > 1 ? 's' : ''} supplémentaire${extra > 1 ? 's' : ''} × ${HOTEL.perRoom * k} DH`, extra * HOTEL.perRoom * k]);
  if (resto.checked) lines.push(['Caisse Pro restaurant', HOTEL.resto * k]);
  document.getElementById('roomsOut').textContent = n;
  document.getElementById('calcLines').innerHTML = lines.map(([l, v]) => `<div><span>${l}</span><b>${fmt(v)}</b></div>`).join('');
  document.getElementById('calcTotal').textContent = fmt(lines.reduce((s, [, v]) => s + v, 0));
  document.getElementById('calcPer').textContent = period === 'year' ? 'HT / an' : 'HT / mois';
  rooms.style.setProperty('--p', ((n - rooms.min) / (rooms.max - rooms.min) * 100) + '%');
}
if (rooms) { rooms.addEventListener('input', updateCalc); resto.addEventListener('change', updateCalc); updateCalc(); }
