// Apixius – formulaire de contact (envoi via contact.php sur l'hébergement OVH)
const form = document.getElementById('contactForm');
const msg = document.getElementById('formMsg');
const pack = new URLSearchParams(location.search).get('pack');
if (pack && document.getElementById('packSelect')) document.getElementById('packSelect').value = pack;

if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  msg.className = 'form__msg';
  if (!form.checkValidity()) {
    form.classList.add('was-validated');
    msg.textContent = T('Merci de remplir les champs obligatoires (*) et d\'accepter la politique de confidentialité.');
    msg.classList.add('is-error');
    return;
  }
  const btn = form.querySelector('button[type=submit]');
  btn.disabled = true; btn.textContent = T('Envoi en cours…');
  try {
    const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error(data.error || 'Erreur');
    form.reset();
    form.classList.remove('was-validated');
    msg.textContent = T('Merci ! Votre demande a bien été envoyée. Nous vous recontactons très vite.');
    msg.classList.add('is-ok');
  } catch (err) {
    msg.innerHTML = T("L'envoi n'a pas fonctionné. Écrivez-nous directement à") + ' <a href="mailto:contact@apixius.com">contact@apixius.com</a>.';
    msg.classList.add('is-error');
  } finally {
    btn.disabled = false; btn.textContent = T('Envoyer ma demande');
  }
});
