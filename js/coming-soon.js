// Apixius – compte à rebours et formulaire « Me prévenir »
const cd = document.getElementById('countdown');
if (cd) {
  const target = new Date(cd.dataset.date).getTime();
  const els = {}; cd.querySelectorAll('[data-unit]').forEach(e => els[e.dataset.unit] = e);
  const set = (u, v) => {
    const s = String(v).padStart(2, '0');
    if (els[u].textContent !== s) { els[u].textContent = s; els[u].classList.remove('tick'); void els[u].offsetWidth; els[u].classList.add('tick'); }
  };
  const update = () => {
    const diff = Math.max(0, target - Date.now());
    set('d', Math.floor(diff / 864e5)); set('h', Math.floor(diff / 36e5) % 24);
    set('m', Math.floor(diff / 6e4) % 60); set('s', Math.floor(diff / 1e3) % 60);
  };
  update(); setInterval(update, 1000);
}

// À brancher plus tard sur un vrai service d'e-mailing (Brevo, Mailchimp…)
const form = document.getElementById('notify');
if (form) form.addEventListener('submit', e => {
  e.preventDefault();
  document.getElementById('notifyMsg').textContent = 'Merci ! Nous vous préviendrons dès le lancement.';
  form.reset();
});
