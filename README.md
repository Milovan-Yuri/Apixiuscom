# Apixius.com

Site vitrine d'Apixius, l'ERP SaaS tout-en-un. Site statique (HTML, CSS, JavaScript), sans CMS.
Aperçu : https://milovan-yuri.github.io/Apixiuscom/

## Pages
- `index.html` accueil · `solutions.html` · `tarifs.html` · `services.html` · `contact.html`
- `inscription.html` : demande d'accès (création de compte), de devis et client pilote
- `mentions-legales.html` · `confidentialite.html` · `cgv.html` (modèles à compléter)
- `coming-soon.html` : page d'attente avec compte à rebours

## Modifier une page
Les pages sont générées à partir de `_src/` : l'en-tête et le pied de page sont communs à toutes les pages.
1. Modifier `_src/pages/<page>.html` (contenu) ou `_src/partials/` (en-tête, pied de page).
2. Lancer `python3 _src/build.py` pour régénérer les fichiers HTML à la racine.

## Mise en ligne sur OVH
1. `python3 _src/package.py complet` : tout le site, avec la page Coming soon comme page d'accueil ; le site s'ouvre sur `accueil.html` (non référencé par Google).
   Autres modes : `coming-soon` (page d'attente seule) et `site` (site final, sans page d'attente).
2. Décompresser le zip créé dans `dist/` et envoyer son contenu par FTP dans le dossier `www`.

## Formulaires (PHP)
Chaque envoi est enregistré dans `www/data/` (à récupérer par FTP) et envoyé par e-mail (contact@ + copie admin@, réglages en haut de `inc/fonctions.php`), avec un accusé de réception au visiteur :
- `inscrits.csv` : « Me prévenir » de la page Coming soon
- `demandes.csv` : demandes d'accès, de devis et clients pilotes (`inscription.html`)
- `contacts.csv` : formulaire de la page Contact
