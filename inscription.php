<?php
// Apixius – demandes d'accès (création de compte), de devis et clients pilotes.
require __DIR__ . '/inc/fonctions.php';
verifier_requete();

$types = ['acces' => "Demande d'accès", 'devis' => 'Demande de devis', 'pilote' => 'Client pilote'];
$ligne = [
    'date'            => date('Y-m-d H:i'),
    'type'            => $types[champ('type', 20)] ?? "Demande d'accès",
    'prenom'          => champ('prenom'),
    'nom'             => champ('nom'),
    'email'           => champ('email'),
    'telephone'       => champ('telephone', 40),
    'etablissement'   => champ('etablissement'),
    'ville'           => champ('ville'),
    'activite'        => champ('activite'),
    'etablissements'  => champ('nb_etablissements', 20),
    'pack'            => champ('pack', 40),
    'facturation'     => champ('facturation', 40),
    'chambres'        => champ('chambres', 10),
    'restaurant'      => champ('restaurant', 10),
    'options'         => champ('modules', 500),
    'message'         => champ('message', 5000, true),
];

foreach (['prenom', 'nom', 'telephone', 'etablissement', 'ville'] as $obligatoire) {
    if ($ligne[$obligatoire] === '') reponse(false, 'Champs obligatoires manquants', 422);
}
if (!filter_var($ligne['email'], FILTER_VALIDATE_EMAIL) || empty($_POST['consentement'])) {
    reponse(false, 'E-mail invalide ou conditions non acceptées', 422);
}

$enregistre = enregistrer('demandes', $ligne);
$envoye = envoyer_mail("{$ligne['type']} – {$ligne['etablissement']} ({$ligne['ville']})", $ligne, $ligne['email']);
if (!$enregistre && !$envoye) reponse(false, 'Erreur serveur', 500);

$objets = ["Demande d'accès" => "demande d'accès", 'Demande de devis' => 'demande de devis', 'Client pilote' => 'candidature au programme clients pilotes'];
$suites = [
    "Demande d'accès" => "Nous préparons votre compte et vous envoyons vos identifiants très vite.",
    'Demande de devis' => "Nous étudions vos besoins et vous envoyons votre devis rapidement.",
    'Client pilote'    => "Nous revenons vers vous rapidement pour vous présenter le programme.",
];
envoyer_confirmation($ligne['email'], $ligne['prenom'], $objets[$ligne['type']], $suites[$ligne['type']]);
reponse(true);
