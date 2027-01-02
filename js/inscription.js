// Apixius – page Demande d'accès / devis
const form = document.getElementById('signupForm');
const msg = document.getElementById('formMsg');
const btn = document.getElementById('signupBtn');
const packSelect = document.getElementById('packSelect');
const hotelRow = document.getElementById('hotelRow');
const LABELS = { acces: "Envoyer ma demande d'accès", devis: 'Demander mon devis', pilote: 'Devenir client pilote' };

// Pré-remplissage depuis l'adresse : inscription.html?type=devis&pack=hotel
const params = new URLSearchParams(location.search);
const type = params.get('type');
if (type && form.querySelector(`input[name=type][value="${type}"]`)) form.querySelector(`input[name=type][value="${type}"]`).checked = true;
if (params.get('pack')) packSelect.value = params.get('pack');
// Module pré-coché : inscription.html?module=ApixBowl
if (params.get('module')) {
  const box = [...form.querySelectorAll('input[name="modules[]"]')].find(i => i.value === params.get('module'));
  if (box) box.checked = true;
}

const sync = () => {
  const t = form.querySelector('input[name=type]:checked').value;
  btn.textContent = T(LABELS[t]);
  hotelRow.hidden = !(packSelect.value === 'hotel' || form.activite.value.startsWith('Hôtel'));
};
form.addEventListener('change', sync);
sync();

form.addEventListener('submit', async e => {
  e.preventDefault();
  msg.className = 'form__msg';
  if (!form.checkValidity()) {
    form.classList.add('was-validated');
    msg.textContent = T('Merci de remplir les champs obligatoires (*) et d\'accepter les conditions.');
    msg.classList.add('is-error');
    form.querySelector(':invalid')?.focus();
    return;
  }
  btn.disabled = true; btn.textContent = T('Envoi en cours…');
  try {
    const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error(data.error);
    form.reset(); form.classList.remove('was-validated');
    msg.textContent = T('Merci ! Votre demande est bien enregistrée. Nous vous recontactons très vite pour activer votre compte.');
    msg.classList.add('is-ok');
  } catch (err) {
    msg.innerHTML = T("L'envoi n'a pas fonctionné. Écrivez-nous directement à") + ' <a href="mailto:contact@apixius.com">contact@apixius.com</a>.';
    msg.classList.add('is-error');
  } finally {
    btn.disabled = false; sync();
  }
});
