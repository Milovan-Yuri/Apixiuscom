# Apixius.com

Site vitrine d'Apixius, l'ERP SaaS tout-en-un. Site statique (HTML, CSS, JavaScript), sans CMS.
Aperçu : https://milovan-yuri.github.io/Apixiuscom/

## Pages
- `index.html` accueil · `solutions.html` · `tarifs.html` · `services.html` · `contact.html`
- `mentions-legales.html` · `confidentialite.html` · `cgv.html` (modèles à compléter)
- `coming-soon.html` : page d'attente avec compte à rebours

## Modifier une page
Les pages sont générées à partir de `_src/` : l'en-tête et le pied de page sont communs à toutes les pages.
1. Modifier `_src/pages/<page>.html` (contenu) ou `_src/partials/` (en-tête, pied de page).
2. Lancer `python3 _src/build.py` pour régénérer les fichiers HTML à la racine.

## Formulaire de contact
`contact.php` envoie les demandes par e-mail (fonctionne sur l'hébergement OVH, pas sur l'aperçu GitHub).
Adresse de réception à régler en haut du fichier.

## Mise en ligne sur OVH
1. `python3 _src/package.py coming-soon` (page d'attente) ou `python3 _src/package.py site` (site complet).
2. Décompresser le zip créé dans `dist/` et envoyer son contenu par FTP dans le dossier `www`.

Les inscriptions « Me prévenir » sont enregistrées dans `www/data/inscrits.csv` (à récupérer par FTP).
