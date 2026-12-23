<?php
// Apixius – formulaire de la page Contact.
require __DIR__ . '/inc/fonctions.php';
verifier_requete();

$ligne = [
    'date'          => date('Y-m-d H:i'),
    'demande'       => champ('demande', 40),
    'nom'           => champ('nom'),
    'etablissement' => champ('etablissement'),
    'email'         => champ('email'),
    'telephone'     => champ('telephone', 40),
    'activite'      => champ('activite'),
    'pack'          => champ('pack', 40),
    'message'       => champ('message', 5000, true),
];

if ($ligne['nom'] === '' || $ligne['etablissement'] === '' || $ligne['telephone'] === ''
    || !filter_var($ligne['email'], FILTER_VALIDATE_EMAIL) || empty($_POST['consentement'])) {
    reponse(false, 'Champs obligatoires manquants ou e-mail invalide', 422);
}

$enregistre = enregistrer('contacts', $ligne);
$envoye = envoyer_mail("Contact ({$ligne['demande']}) – {$ligne['etablissement']}", $ligne, $ligne['email']);
if (!$enregistre && !$envoye) reponse(false, 'Erreur serveur', 500);

$prenom = explode(' ', $ligne['nom'])[0];
envoyer_confirmation($ligne['email'], $prenom, 'demande', 'Notre équipe vous répond très vite.');
reponse(true);
